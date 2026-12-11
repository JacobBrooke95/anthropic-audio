"""CLI entry point.

  uv run python -m pipeline run [--max N] [--dry-run] [--since YYYY-MM-DD]
  uv run python -m pipeline add URL [URL...]         # force-process specific posts
  uv run python -m pipeline rebuild                    # regenerate site + feed from stored posts
  uv run python -m pipeline art                        # re-render episode artwork (no TTS) + rebuild
  uv run python -m pipeline rerender [--force]         # re-synthesize audio for existing episodes (full TTS)
  uv run python -m pipeline list                       # show episodes
"""
from __future__ import annotations
import argparse, logging, sys, time, traceback
from datetime import datetime, timezone, timedelta
from pathlib import Path
from .config import DOCS, SOURCES, MAX_PER_RUN, MAX_RETRIES, PODCAST, TTS, BASELINES, MAX_WORDS_PER_RUN
from .util import log, parse_iso, iso_now
from .state import State
from .discover import discover, aliases
from .extract import extract, Post
from .speech import build_script, transcript_text, slate_line
from .tts import synthesize, tag_mp3, write_vtt
from .artwork import episode_art, show_cover, site_icons
from .site import write_episode_assets, write_index, localize_images
from .feed import build_feed, build_text_feed, TEXT_FEED_FILE

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s", datefmt="%H:%M:%S")
logging.getLogger("phonemizer").setLevel(logging.ERROR)


def source_for(url: str) -> str | None:
    for k, s in SOURCES.items():
        if any(url.startswith(p) for p in (s["prefix"], *s.get("legacy_prefixes", []))):
            return k
    for k, s in SOURCES.items():   # root-level launch posts, e.g. anthropic.com/<slug>
        root = s.get("root_posts")
        if root and url.startswith(root) and url[len(root):] and "/" not in url[len(root):]:
            return k
    return None


def baseline_for(url: str, default: str) -> str:
    """Earliest publish date to include for this URL: its source's own start date if it has
    one (config.BASELINES), else the feed-wide baseline."""
    for prefix, date in BASELINES.items():
        if url.startswith(prefix):
            return date
    return default


def upgrade_abstracts(st: "State", budget: int) -> int:
    """A working paper whose episode reads only the abstract gets a full reading once Anthropic
    posts a text edition of it. Returns the number of episodes re-rendered (same GUID and slug)."""
    from .extract import PAPER_ABSTRACT, PAPER_FULL
    from .util import http_get
    done = 0
    recent = (datetime.now(timezone.utc) - timedelta(days=180)).isoformat()
    for ep in [e for e in st.episodes if e.get("category") == PAPER_ABSTRACT and e["date"] >= recent]:
        try:
            html = http_get(ep["url"])
            if ".md\"" not in html and ".md'" not in html:
                continue
            post = extract(ep["url"], ep["source"], html)
            if post.category != PAPER_FULL or post.word_count > budget:
                continue
            log.info("text edition found for %s; replacing the abstract with a full reading", ep["url"])
            process(ep["url"], ep["source"], st)
            done += 1
            budget -= post.word_count
        except Exception as e:
            log.warning("abstract upgrade check failed for %s: %s", ep["url"], e)
    return done


def seen_status(st: "State", url: str) -> str | None:
    """Status of a post under its current URL or any legacy URL for it."""
    for u in aliases(url):
        if st.status(u):
            return st.status(u)
    return None


def chapter_list(marks: list[tuple[float, str, str]], duration: float) -> list[tuple[float, str]]:
    """Chapters from synthesize()'s marks: an Introduction covering the cold open
    through the article's front matter, one chapter per heading, and the Outro."""
    ch: list[tuple[float, str]] = [(0.0, "Introduction")]
    for t0, kind, text in marks:
        if kind == "heading":
            ch.append((round(t0, 2), text.rstrip(".")))
        elif kind == "outro":
            ch.append((round(t0, 2), "Outro"))
    return [c for i, c in enumerate(ch) if c[0] < duration and (i == 0 or c[0] > ch[i - 1][0])]


def write_chapters(chapters: list[tuple[float, str]], slug: str) -> None:
    """Podcast-namespace chapters JSON (podcast:chapters) for docs/chapters/<slug>.json."""
    import json
    p = DOCS / "chapters" / f"{slug}.json"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps({"version": "1.2.0",
                             "chapters": [{"startTime": t, "title": title} for t, title in chapters]},
                            indent=1, ensure_ascii=False))


def process(url: str, source: str, st: State, *, episode_no: int | None = None) -> dict:
    t0 = time.time()
    log.info("▶ %s", url)
    post = extract(url, source)
    log.info("  extracted: %r (%s) %d words, %d blocks, %d links", post.title, post.date[:10], post.word_count, len(post.blocks), len(post.links))
    segs = build_script(post)
    slug = post.slug
    mp3 = DOCS / "audio" / f"{slug}.mp3"
    art_path = DOCS / "art" / f"{slug}.jpg"
    existing = next((e for e in st.episodes if e["url"] == url), None)
    ep_no = episode_no or (existing["episode"] if existing else st.next_episode)
    art = episode_art(post, art_path, episode=ep_no)
    log.info("  artwork: %d bytes", len(art))
    res = synthesize(segs, mp3, slate=slate_line(post))
    log.info("  audio: %s, %.1f MB, %d chunks (%.0fs)", f"{res['duration']:.0f}s", res["bytes"] / 1e6, len(res["cues"]), time.time() - t0)
    chapters = chapter_list(res["marks"], res["duration"])
    tag_mp3(mp3, title=post.title, artist=", ".join(post.authors) or "Anthropic", album=PODCAST["title"], date=post.date,
            comment=post.url, art_jpeg=art, track=ep_no, chapters=chapters, duration=res["duration"])
    res["bytes"] = mp3.stat().st_size
    write_vtt(res["cues"], DOCS / "transcripts" / f"{slug}.vtt")
    write_chapters(chapters, slug)
    localize_images(post, DOCS / "posts" / slug)
    ep = {"slug": slug, "url": url, "source": source, "title": post.title, "subtitle": post.subtitle, "date": post.date,
          "authors": post.authors, "category": post.category, "links": post.links, "word_count": post.word_count,
          "duration": res["duration"], "bytes": res["bytes"], "episode": ep_no, "created": iso_now(), "hero": post.hero}
    write_episode_assets(post, ep, transcript_text(segs))
    st.add_episode(ep)
    if episode_no is None and not existing:
        st.next_episode = ep_no + 1
    st.mark(url, "published", slug=slug, episode=ep_no)
    st.save()
    log.info("✔ episode %d: %s (%.0fs total)", ep_no, slug, time.time() - t0)
    return ep


def rebuild(st: State):
    show_cover(DOCS / PODCAST["cover_file"])
    site_icons(DOCS / PODCAST["cover_file"], DOCS)
    for ep in st.episodes:
        pj = DOCS / "posts" / ep["slug"] / "post.json"
        if pj.exists():
            import json
            post = Post.from_dict(json.loads(pj.read_text()))
            txt_path = DOCS / "transcripts" / f"{ep['slug']}.txt"
            write_episode_assets(post, ep, txt_path.read_text() if txt_path.exists() else "")
    write_index(st.episodes)
    (DOCS / "feed.xml").write_text(build_feed(st.episodes))

    def load_post(ep):
        pj = DOCS / "posts" / ep["slug"] / "post.json"
        if pj.exists():
            import json
            return Post.from_dict(json.loads(pj.read_text()))
        return None
    (DOCS / TEXT_FEED_FILE).write_text(build_text_feed(st.episodes, load_post))
    log.info("site + feeds rebuilt: %d episodes", len(st.episodes))


def cmd_run(args):
    st = State()
    found = discover()
    if st.baseline_date is None:
        # first run: only posts published on/after this date become episodes; everything older is marked skipped
        st.baseline_date = args.since or (datetime.now(timezone.utc) - timedelta(days=args.backfill_days)).date().isoformat()
        log.info("first run — baseline date set to %s", st.baseline_date)
    baseline = args.since or st.baseline_date
    new = [(u, m) for u, m in found.items() if seen_status(st, u) not in ("published", "skipped")
           and (st.seen.get(u) or {}).get("attempts", 0) < MAX_RETRIES]
    # newest first by sitemap lastmod, unknown last
    new.sort(key=lambda x: x[1].get("lastmod") or "", reverse=True)
    log.info("%d unseen candidate(s)", len(new))
    done = 0
    words = 0            # words voiced so far this run (see MAX_WORDS_PER_RUN)
    default_baseline = baseline
    for url, meta in new:
        if done >= args.max:
            log.info("max per run (%d) reached; remaining candidates wait for the next run", args.max)
            break
        baseline = args.since or baseline_for(url, default_baseline)
        # cheap pre-filter: sitemap lastmod older than baseline → certainly old; skip without fetching
        lm = meta.get("lastmod")
        if lm and lm[:10] < baseline:
            st.mark(url, "skipped", reason=f"lastmod {lm[:10]} < baseline {baseline}")
            continue
        if args.dry_run:
            log.info("would process %s (%s)", url, meta)
            continue
        try:
            post_date = None
            # fetch once to learn the true publish date before committing to TTS
            from .util import http_get
            html = http_get(url)
            post = extract(url, meta["source"], html)
            post_date = post.date[:10]
            if post_date < baseline:
                st.mark(url, "skipped", reason=f"published {post_date} < baseline {baseline}")
                st.save()
                continue
            if done and words + post.word_count > MAX_WORDS_PER_RUN:
                log.info("%s (%d words) waits for the next run: this run has voiced %d words", url, post.word_count, words)
                continue
            process(url, meta["source"], st)
            done += 1
            words += post.word_count
        except Exception as e:
            log.error("✖ %s: %s", url, e)
            log.debug(traceback.format_exc())
            st.mark(url, "failed", error=str(e)[:300])
            st.save()
    if not args.dry_run and done < args.max:
        done += upgrade_abstracts(st, MAX_WORDS_PER_RUN - words)
    if not args.dry_run and done:
        rebuild(st)          # only touch the site/feeds when something new was published
    st.save()
    log.info("run complete: %d new episode(s)", done)


def cmd_add(args):
    st = State()
    for url in args.urls:
        src = source_for(url)
        if not src:
            log.error("unknown source for %s", url); continue
        try:
            process(url, src, st)
        except Exception as e:
            log.error("✖ %s: %s", url, e); log.debug(traceback.format_exc())
            st.mark(url, "failed", error=str(e)[:300]); st.save()
    rebuild(st)


def cmd_rebuild(args):
    rebuild(State())


def cmd_art(args):
    """Re-render artwork for every published episode from its stored post.json and
    re-embed it in the MP3's ID3 tags — no TTS involved."""
    import json
    st = State()
    for ep in st.episodes:
        pj = DOCS / "posts" / ep["slug"] / "post.json"
        if not pj.exists():
            log.warning("no post.json for %s — skipping", ep["slug"])
            continue
        post = Post.from_dict(json.loads(pj.read_text()))
        art = episode_art(post, DOCS / "art" / f"{ep['slug']}.jpg", episode=ep["episode"])
        mp3 = DOCS / "audio" / f"{ep['slug']}.mp3"
        if mp3.exists():
            tag_mp3(mp3, title=ep["title"], artist=", ".join(ep.get("authors") or []) or "Anthropic",
                    album=PODCAST["title"], date=ep["date"], comment=ep["url"], art_jpeg=art, track=ep["episode"])
            ep["bytes"] = mp3.stat().st_size
        log.info("✔ art %s (%d bytes)", ep["slug"], len(art))
    st.save()
    rebuild(st)


def cmd_rerender(args):
    """Re-synthesize audio for every published episode from its stored post.json —
    fresh TTS with the current cold open / outro / chapter pipeline. Re-uses the
    existing artwork; updates MP3, VTT, chapters, and state. Idempotent via the
    per-episode audio_v marker (use --force to redo everything)."""
    import json
    st = State()
    todo = [ep for ep in sorted(st.episodes, key=lambda e: e["duration"])
            if args.force or ep.get("audio_v") != 2]
    log.info("rerender: %d episode(s) to do", len(todo))
    for ep in todo:
        pj = DOCS / "posts" / ep["slug"] / "post.json"
        if not pj.exists():
            log.warning("no post.json for %s — skipping", ep["slug"])
            continue
        t0 = time.time()
        post = Post.from_dict(json.loads(pj.read_text()))
        segs = build_script(post)
        mp3 = DOCS / "audio" / f"{ep['slug']}.mp3"
        res = synthesize(segs, mp3, slate=slate_line(post))
        chapters = chapter_list(res["marks"], res["duration"])
        art_path = DOCS / "art" / f"{ep['slug']}.jpg"
        tag_mp3(mp3, title=ep["title"], artist=", ".join(ep.get("authors") or []) or "Anthropic",
                album=PODCAST["title"], date=ep["date"], comment=ep["url"],
                art_jpeg=art_path.read_bytes() if art_path.exists() else None, track=ep["episode"],
                chapters=chapters, duration=res["duration"])
        write_vtt(res["cues"], DOCS / "transcripts" / f"{ep['slug']}.vtt")
        write_chapters(chapters, ep["slug"])
        ep["duration"] = res["duration"]
        ep["bytes"] = mp3.stat().st_size
        ep["audio_v"] = 2
        ep["intro_bed"] = 1
        st.save()
        log.info("✔ rerender %s: %.0fs audio, %d chapters (%.0fs wall)", ep["slug"], ep["duration"],
                 len(chapters), time.time() - t0)
    rebuild(st)


def cmd_list(args):
    st = State()
    for ep in sorted(st.episodes, key=lambda e: e["date"]):
        print(f"{ep['episode']:3d}  {ep['date'][:10]}  {ep['source']:12s} {ep['duration']/60:5.1f}m  {ep['title']}")
    print(f"{len(st.episodes)} episodes; {sum(1 for v in st.seen.values() if v['status']=='skipped')} skipped; "
          f"{sum(1 for v in st.seen.values() if v['status']=='failed')} failed; baseline {st.baseline_date}")


def main(argv=None):
    ap = argparse.ArgumentParser(prog="pipeline")
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run"); r.add_argument("--max", type=int, default=MAX_PER_RUN); r.add_argument("--dry-run", action="store_true")
    r.add_argument("--since", help="override baseline date YYYY-MM-DD"); r.add_argument("--backfill-days", type=int, default=14)
    r.set_defaults(fn=cmd_run)
    a = sub.add_parser("add"); a.add_argument("urls", nargs="+"); a.set_defaults(fn=cmd_add)
    sub.add_parser("rebuild").set_defaults(fn=cmd_rebuild)
    sub.add_parser("art").set_defaults(fn=cmd_art)
    rr = sub.add_parser("rerender"); rr.add_argument("--force", action="store_true"); rr.set_defaults(fn=cmd_rerender)
    sub.add_parser("list").set_defaults(fn=cmd_list)
    args = ap.parse_args(argv)
    args.fn(args)


if __name__ == "__main__":
    main()
