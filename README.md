# Anthropic, Read Aloud — unofficial audio editions of Anthropic's posts

An automated pipeline that watches **anthropic.com/research**, **anthropic.com/news**, and
**claude.com/blog** once an hour during Pacific business hours, turns each new post into a
complete spoken-word MP3 (Kokoro TTS), builds square episode artwork from the post's hero
image, writes show notes with the source link and every link referenced in the post, and
publishes everything — audio, artwork, transcripts, a full-text copy of each post, and an
Apple-Podcasts-ready RSS feed — to GitHub Pages.

* **Site:** https://jacobbrooke95.github.io/anthropic-audio/
* **Podcast feed:** https://jacobbrooke95.github.io/anthropic-audio/feed.xml
* **Text feed (full posts, for feed readers):** https://jacobbrooke95.github.io/anthropic-audio/posts.xml

Not affiliated with or endorsed by Anthropic. Post content © Anthropic, PBC.

## How it works

```
GitHub Actions (hourly cron, PT business-hours guard)
 └─ uv run python -m pipeline run
     ├─ discover.py   sitemaps (anthropic.com, claude.com) + listing pages → candidate URLs
     ├─ extract.py    fetch post → title / date / authors / hero / structured blocks / links
     │                (anthropic.com: Next.js+Sanity markup, publishedOn from RSC payload;
     │                 claude.com: Webflow rich text + JSON-LD BlogPosting)
     ├─ speech.py     blocks → speech script (figures read by caption/alt, tables linearised,
     │                long code blocks summarised, footnotes at the end, TTS normalisation)
     ├─ music.py      deterministic synth beds: intro (pad + pluck motif under the announcer
     │                slate) and outro pad — pure numpy, no audio assets
     ├─ tts.py        Kokoro-82M ONNX (CPU, multi-process) → produced episode: cold open
     │                (music bed + slate in a second voice), loudness-normalised read,
     │                outro pad; 64 kbps MP3 with ID3 tags, embedded art, and ID3 chapters
     │                (CHAP/CTOC from headings); WebVTT transcript from per-chunk timings
     ├─ artwork.py    3000×3000 JPEG episode art: keys the post's og:image illustration out of
     │                its flat background, floats it on a gradient of the same colour + show cover
     ├─ site.py       docs/: index, episode pages (player + show notes + full text), post.md/.json
     ├─ feed.py       docs/feed.xml (RSS 2.0 + itunes + podcast namespaces, incl.
     │                podcast:transcript → WebVTT and podcast:chapters → docs/chapters/*.json)
     └─ state.py      state/episodes.json (seen URLs, episode catalogue, baseline date)
 └─ scripts/validate_feed.py  → commit docs/ + state/ back to main → Pages redeploys
```

Only posts published on/after the **baseline date** (set on the first run; see `state/episodes.json`)
become episodes; older URLs are marked `skipped` once and never fetched again.
claude.com bulk-touches sitemap `lastmod`, so every candidate is fetched and its real publish date
checked before any TTS is spent.

In October 2026 the Claude blog moved from `claude.com/blog/<slug>` to
`claude.com/resources/articles/<slug>` (old URLs redirect). Discovery now watches the new path;
episodes made before the move keep their `/blog/` URL as GUID, and a post seen under either path
counts as seen under both (`legacy_prefixes` in `pipeline/config.py`). Big launches on anthropic.com
sometimes live at the site root (e.g. `anthropic.com/claude-fable-and-mythos-5-2`) rather than under
`/news/`; those are picked up from the news listing page (`root_posts`).

## Run locally

```bash
uv sync
bash scripts/fetch-models.sh                 # Kokoro ONNX model + voices (~120 MB, not committed)
brew install ffmpeg                          # (ubuntu: apt-get install ffmpeg espeak-ng)

uv run python -m pipeline run --dry-run      # what would be processed
uv run python -m pipeline run --max 3        # discover + generate up to 3 episodes
uv run python -m pipeline add <post-url>     # force a specific post
uv run python -m pipeline rebuild            # regenerate site + feed from stored posts
uv run python -m pipeline art                # re-render all episode artwork (no TTS) + rebuild
uv run python -m pipeline rerender           # re-synthesize audio for existing episodes (full TTS)
uv run python -m pipeline list
uv run python scripts/validate_feed.py docs/feed.xml
python3 -m http.server -d docs 8000          # preview the site
```

`TTS_WORKERS` (default: half the cores, max 4) controls parallel synthesis.
Voice, speed, pauses, bitrate: `pipeline/config.py` (`TTS`). Cold open / outro music and the
announcer voice: `MUSIC` in the same file. Feed metadata: `PODCAST` in the same file.

## Manual run on GitHub

Actions → **podcast** → *Run workflow*. Leave `urls` blank for normal discovery, or paste one or
more post URLs to force-process them (re-rendering an existing episode replaces it in place).

## Layout of `docs/` (the published site)

```
docs/
  index.html  feed.xml  posts.xml  cover.jpg  style.css  .nojekyll
  audio/<slug>.mp3          art/<slug>.jpg          transcripts/<slug>.{vtt,txt}
  episodes/<slug>/index.html                      # player + show notes + full post text
  posts/<slug>/{post.json,post.md,img/*}          # structured + markdown copy of the post
```

Slug = `<source>-<YYYY-MM-DD>-<post-path>`; episode GUID = the original post URL.

## Moving to a new Mac

The voice models are not in git. `models/kokoro-v1.0.int8.onnx` and `models/voices-v1.0.bin` (about 120 MB together) must be downloaded again on the new machine, and the virtual environment rebuilt:

```bash
uv sync
bash scripts/fetch-models.sh
```

The hosted pipeline (GitHub Actions) fetches its own copy and is not affected. Anything that borrows this checkout for local speech, such as Loophouse Radio, which uses this folder’s `.venv` and `models/`, will not synthesize until both steps are done. Added 2026-11-14 ahead of the M1 to M6 iMac move.
