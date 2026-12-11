"""Central configuration. Edit this file to rebrand / repoint the feed."""
from __future__ import annotations
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"            # GitHub Pages publishes this directory
STATE_FILE = ROOT / "state" / "episodes.json"
MODELS = ROOT / "models"
FONTS = ROOT / "assets" / "fonts"

# ---- Where the site lives -------------------------------------------------
GITHUB_USER = "JacobBrooke95"
REPO_NAME = "anthropic-audio"
SITE_URL = f"https://{GITHUB_USER.lower()}.github.io/{REPO_NAME}"
FEED_URL = f"{SITE_URL}/feed.xml"

# ---- Where the audio lives ------------------------------------------------
# MP3s are stored as GitHub Release assets, one release per month of publication
# (audio-YYYY-MM), because GitHub Pages will not reliably deploy a site over 1 GB. An episode
# whose state entry has "audio_release" is served from that release. One without it still has
# its MP3 in docs/audio (just voiced, not uploaded yet) and is served from the site until
# scripts/release_audio.py moves it.
AUDIO_RELEASE_PREFIX = "audio-"
RELEASES_URL = f"https://github.com/{GITHUB_USER}/{REPO_NAME}/releases/download"


def audio_release_tag(ep: dict) -> str:
    """Release that holds (or will hold) this episode's MP3: audio-<year>-<month> of its date."""
    return f"{AUDIO_RELEASE_PREFIX}{ep['date'][:7]}"


def audio_url(ep: dict, local_prefix: str | None = None) -> str:
    """Public address of an episode's MP3. local_prefix is the relative path to docs/ for links
    written into site pages (ignored once the MP3 is in a release)."""
    tag = ep.get("audio_release")
    if tag:
        return f"{RELEASES_URL}/{tag}/{ep['slug']}.mp3"
    return f"{SITE_URL + '/' if local_prefix is None else local_prefix}audio/{ep['slug']}.mp3"

# ---- Podcast metadata -----------------------------------------------------
PODCAST = {
    "title": "Anthropic, Read Aloud",
    "subtitle": "Unofficial audio editions of Anthropic's research, news, Institute and Claude blog posts",
    "description": (
        "Unofficial, automatically generated audio versions of posts from Anthropic's "
        "research blog (anthropic.com/research), newsroom (anthropic.com/news), the Anthropic "
        "Institute (anthropic.com/institute) and its working papers, and the Claude blog "
        "(claude.com/blog). Each episode is a complete, faithful reading of one post, published "
        "soon after the original during Pacific business hours. A working paper is read in full "
        "when Anthropic posts a text edition of it; otherwise the episode reads its abstract. "
        "Show notes carry the source link and every link referenced in the post. "
        "Not affiliated with or endorsed by Anthropic; all post content is the property of Anthropic, PBC."
    ),
    "author": "Jacob Brooke",
    "owner_name": "Jacob Brooke",
    "owner_email": "jacob.brooke95@gmail.com",
    "language": "en-us",
    "copyright": "Post content © Anthropic, PBC. Audio edition assembled by Jacob Brooke.",
    "categories": [("Technology", None), ("Science", None), ("News", "Tech News")],
    "explicit": False,
    # stable UUID for podcast:guid (generated once; do not change)
    "guid": "5c0c0a9e-3c0e-5b51-9c4a-4f2c3c7c6b7a",
    "cover_file": "cover.jpg",
}

# ---- Sources ----------------------------------------------------------------
WORKING_PAPERS = "https://www.anthropic.com/research/working-papers/"

SOURCES = {
    "research": {
        "label": "Research",
        "name": "Anthropic Research",
        "home": "https://www.anthropic.com/research",
        "sitemap": "https://www.anthropic.com/sitemap.xml",
        "prefix": "https://www.anthropic.com/research/",
        "listing": "https://www.anthropic.com/research",
        "site": "anthropic",
        # The Anthropic Institute's working papers sit one level down, at
        # /research/working-papers/<year>-<nn>: a landing page with the abstract and a PDF,
        # sometimes a Markdown edition too (see pipeline/paper.py).
        "extra_prefixes": [WORKING_PAPERS],
        "extra_listings": ["https://www.anthropic.com/research/working-papers"],
    },
    "institute": {
        # Reports the Institute publishes as custom pages at /institute/<slug>. Its ordinary
        # research posts live under /research/ and arrive through the source above.
        "label": "Institute",
        "name": "The Anthropic Institute",
        "home": "https://www.anthropic.com/institute",
        "sitemap": "https://www.anthropic.com/sitemap.xml",
        "prefix": "https://www.anthropic.com/institute/",
        "listing": "https://www.anthropic.com/institute",
        "site": "institute",
    },
    "news": {
        "label": "News",
        "name": "Anthropic Newsroom",
        "home": "https://www.anthropic.com/news",
        "sitemap": "https://www.anthropic.com/sitemap.xml",
        "prefix": "https://www.anthropic.com/news/",
        "listing": "https://www.anthropic.com/news",
        "site": "anthropic",
        # Big launches (e.g. anthropic.com/claude-fable-and-mythos-5-2) live at the site root,
        # not under /news/; they are found as article links on the news listing page.
        "root_posts": "https://www.anthropic.com/",
    },
    "claude-blog": {
        "label": "Claude Blog",
        "name": "Claude Blog",
        "home": "https://claude.com/blog",
        "sitemap": "https://claude.com/sitemap.xml",
        # claude.com/blog moved to /resources/articles in Oct 2026 (old post URLs 308-redirect).
        "prefix": "https://claude.com/resources/articles/",
        "listing": "https://claude.com/resources/articles",
        # Episodes published before the move keep their /blog/ URL as GUID; a post seen under
        # either prefix counts as seen under both.
        "legacy_prefixes": ["https://claude.com/blog/"],
        "site": "claude",
    },
}

USER_AGENT = (
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/126 Safari/537.36 anthropic-audio/1.0 (+%s)" % SITE_URL
)

# ---- TTS --------------------------------------------------------------------
TTS = {
    "model": MODELS / "kokoro-v1.0.int8.onnx",
    "voices": MODELS / "voices-v1.0.bin",
    "voice": "af_heart",
    "speed": 1.0,
    "lang": "en-us",
    "max_chunk_chars": 380,       # sentence-grouped chunk size fed to Kokoro
    "mp3_bitrate": "64k",         # mono speech; ~0.5 MB/min
    "mp3_rate": 44100,
    "pause": {"sentence": 0.12, "paragraph": 0.45, "heading_before": 0.8, "heading_after": 0.45, "section": 1.0},
    # read code blocks verbatim only if they are this short (lines); else summarize
    "max_code_lines_read": 3,
}

# ---- Cold open / outro music (pipeline/music.py) ------------------------------
MUSIC = {
    "enabled": True,        # produce the cold open (bed + spoken slate) and outro pad
    "slate_voice": "am_michael",  # announcer voice for the slate/cold open (contrasts the body voice)
    "pre": 1.3,             # seconds of music alone before the slate voice enters
    "gap": 0.8,             # pause between the slate and the article read
    "tail": 3.2,            # music fade-out length after the outro voice ends
    "limit": 0.89,          # post-mix peak ceiling (~ -1 dBFS) so the encoded MP3 cannot clip
}

# ---- Run policy ---------------------------------------------------------------
MAX_PER_RUN = 3          # safety valve: episodes generated per invocation
MAX_RETRIES = 3          # failed posts are retried on later runs up to this many times
# One run voices at roughly real time on a GitHub runner and commits only at the end, so a run
# that takes on too much loses everything to the job timeout. Once a run has made an episode,
# a candidate that would push its total past this many words waits for the next run.
MAX_WORDS_PER_RUN = 30000
# A working paper longer than this is not read in full (GitHub rejects files over 100 MB,
# about 3.4 hours at 64 kbit/s); its episode reads the abstract instead.
MAX_PAPER_WORDS = 26000
# The state file's baseline_date keeps a first run from voicing years of archive. Sources added
# later start from their own date instead: URL prefix -> earliest publish date to include.
BASELINES = {
    "https://www.anthropic.com/institute/": "2026-01-01",
    WORKING_PAPERS: "2026-01-01",
}
