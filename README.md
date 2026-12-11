# Anthropic, Read Aloud — unofficial audio editions of Anthropic's posts

An automated pipeline that watches **anthropic.com/research**, **anthropic.com/news**,
**anthropic.com/institute** (with the Institute's working papers) and **claude.com/blog** once an hour during Pacific business hours, turns each new post into a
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

The Anthropic Institute is covered in two ways (added December 2026):

- **Institute pages** (`anthropic.com/institute/<slug>`) are their own source, `institute`. They are
  one-off designed pages rather than posts from a template, so the adapter reads `<main>` after
  clearing charts, chart keys and buttons, and takes each page's date from the Institute landing
  page, which is the only place it is shown.
- **Working papers** (`anthropic.com/research/working-papers/<year>-<nn>`) come in under `research`
  (`extra_prefixes`). The paper itself is a PDF, which the pipeline does not read. When the landing
  page links a Markdown edition, `pipeline/paper.py` turns that into a full reading: prose as
  written, inline math put into spoken words, short display equations read and long ones
  announced, footnotes gathered at the end, and the reference list, appendices and supplementary
  material left out with a spoken note. With no Markdown edition (or a paper past
  `MAX_PAPER_WORDS`), the episode reads the abstract, is titled "(abstract)" and says so; each run
  rechecks recent abstract-only papers and re-renders one in place when a Markdown edition appears.
  A paper prepared by hand (2026-04, voiced from its PDF before these adapters existed) is left alone.

Both start from their own date in `BASELINES` instead of the feed-wide baseline, and
`MAX_WORDS_PER_RUN` keeps one run from taking on more reading than the job timeout allows.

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
  art/<slug>.jpg            transcripts/<slug>.{vtt,txt}          chapters/<slug>.json
  episodes/<slug>/index.html                      # player + show notes + full post text
  posts/<slug>/{post.json,post.md,img/*}          # structured + markdown copy of the post
  audio/<slug>.mp3                                # only until the MP3 is moved to Releases (below)
```

Slug = `<source>-<YYYY-MM-DD>-<post-path>`; episode GUID = the original post URL.

## Where the audio lives

GitHub Pages will not reliably publish a site over 1 GB, and the MP3s alone passed that in
December 2026 (the deploy timed out). So the audio is stored as **GitHub Release assets**, one
release per month of publication (`audio-YYYY-MM`), and `docs/` holds everything else.

* A new MP3 is still written to `docs/audio/<slug>.mp3`. `scripts/release_audio.py` then uploads it
  to its month's release, checks the uploaded size, records `audio_release` on the episode in
  `state/episodes.json` and deletes the local copy. The feed and site link the release for
  episodes that carry that flag and `docs/audio/` for those that do not, so a failed upload never
  breaks an episode: it stays on the site until the next run moves it.
* The hourly **podcast** workflow runs the script right after it makes episodes. The
  **audio-release** workflow runs it whenever an MP3 is pushed to `docs/audio/` on `main` (an
  episode made locally, a re-render), then rebuilds and commits.
* Locally: `uv run python scripts/release_audio.py` (needs `gh` signed in with write access;
  `--keep` leaves the local MP3s, `--dry-run` only reports), then `uv run python -m pipeline rebuild`.
* `pipeline rerender` writes fresh MP3s to `docs/audio/`; the script replaces the release assets.
  `pipeline art` redraws covers and re-tags only MP3s that are present locally, so cover art embedded
  in audio that already moved stays as it was.
* Enclosure links changed once, in December 2026, from the Pages site to
  `github.com/.../releases/download/audio-YYYY-MM/<slug>.mp3`. GUIDs did not change.

## Moving to a new Mac

The voice models are not in git. `models/kokoro-v1.0.int8.onnx` and `models/voices-v1.0.bin` (about 120 MB together) must be downloaded again on the new machine, and the virtual environment rebuilt:

```bash
uv sync
bash scripts/fetch-models.sh
```

The hosted pipeline (GitHub Actions) fetches its own copy and is not affected. Anything that borrows this checkout for local speech, such as Loophouse Radio, which uses this folder’s `.venv` and `models/`, will not synthesize until both steps are done. Added 2026-11-14 ahead of the M1 to M6 iMac move.
