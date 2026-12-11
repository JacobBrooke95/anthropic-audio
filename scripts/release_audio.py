"""Move episode MP3s out of docs/audio and into GitHub Releases.

GitHub Pages will not reliably deploy a site over 1 GB, and the audio alone passed that in
December 2026. So the MP3s live as release assets (one release per month of publication,
audio-YYYY-MM) and docs/ keeps everything else. This script is the only thing that moves them:

  uv run python scripts/release_audio.py            # upload, verify, record, delete local copies
  uv run python scripts/release_audio.py --keep     # same, but keep the local MP3s
  uv run python scripts/release_audio.py --dry-run  # only say what it would do

For every docs/audio/<slug>.mp3 that belongs to an episode in state/episodes.json it
  1. makes sure the release for that episode's month exists,
  2. uploads the file (replacing an asset of the same name whose size differs),
  3. reads the release back and checks the asset is there with the same size,
  4. records "audio_release" on the episode in state (the feed and site then link the release),
  5. deletes the local copy, so that `git add -A docs` drops it from the site.
A file that fails any step is left where it is and keeps being served from the site.

Run `uv run python -m pipeline rebuild` afterwards so the feed and pages pick up the new links.
It needs the GitHub CLI (`gh`) signed in with write access to the repository; in Actions that is
GH_TOKEN=${{ github.token }} with `contents: write`.
"""
from __future__ import annotations
import json, subprocess, sys, time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from pipeline.config import DOCS, GITHUB_USER, REPO_NAME, audio_release_tag  # noqa: E402
from pipeline.state import State  # noqa: E402

REPO = f"{GITHUB_USER}/{REPO_NAME}"
BATCH = 10
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September",
          "October", "November", "December"]


def gh(*args: str, check: bool = True) -> subprocess.CompletedProcess:
    r = subprocess.run(["gh", *args], capture_output=True, text=True)
    if check and r.returncode != 0:
        raise RuntimeError(f"gh {' '.join(args[:4])} failed: {(r.stderr or r.stdout).strip()[:400]}")
    return r


def release_assets(tag: str) -> dict[str, int] | None:
    """{asset name: size} for the release with this tag, or None if there is no such release."""
    r = gh("api", f"repos/{REPO}/releases/tags/{tag}", check=False)
    if r.returncode != 0:
        if "404" in (r.stderr + r.stdout):
            return None
        raise RuntimeError(f"could not read release {tag}: {(r.stderr or r.stdout).strip()[:400]}")
    rid = json.loads(r.stdout)["id"]
    assets: dict[str, int] = {}
    page = 1
    while True:
        items = json.loads(gh("api", f"repos/{REPO}/releases/{rid}/assets?per_page=100&page={page}").stdout)
        for a in items:
            if a.get("state") == "uploaded":
                assets[a["name"]] = a["size"]
        if len(items) < 100:
            return assets
        page += 1


def create_release(tag: str) -> None:
    year, month = tag.rsplit("-", 2)[-2:]
    title = f"Audio: {MONTHS[int(month) - 1]} {year}"
    notes = (f"Episode audio for Anthropic, Read Aloud: posts published in {MONTHS[int(month) - 1]} {year}. "
             f"The podcast feed links to these files. Site and feed: "
             f"https://{GITHUB_USER.lower()}.github.io/{REPO_NAME}/")
    gh("release", "create", tag, "--repo", REPO, "--title", title, "--notes", notes,
       "--target", "main", "--latest=false")


def _send(tag: str, files: list[str], tries: int) -> bool:
    for attempt in range(1, tries + 1):
        r = gh("release", "upload", tag, *files, "--clobber", "--repo", REPO, check=False)
        if r.returncode == 0:
            return True
        print(f"  upload attempt {attempt} failed for {tag}: {(r.stderr or r.stdout).strip()[:300]}", flush=True)
        if attempt < tries:
            time.sleep(10 * attempt)
    return False


def upload(tag: str, paths: list[Path]) -> None:
    """Upload in small batches; a batch that keeps failing is retried one file at a time, so one
    bad file does not hold back the rest. Nothing here decides success: main() reads the release back."""
    for i in range(0, len(paths), BATCH):
        batch = [str(p) for p in paths[i:i + BATCH]]
        if _send(tag, batch, 3):
            print(f"  {tag}: sent {min(i + BATCH, len(paths))}/{len(paths)}", flush=True)
        elif len(batch) > 1:
            print(f"  {tag}: batch failed, sending its {len(batch)} files one at a time", flush=True)
            for f in batch:
                _send(tag, [f], 2)


def main() -> int:
    keep = "--keep" in sys.argv
    dry = "--dry-run" in sys.argv
    st = State()
    by_slug = {e["slug"]: e for e in st.episodes}
    files = sorted((DOCS / "audio").glob("*.mp3"))
    groups: dict[str, list[Path]] = {}
    orphans = []
    for p in files:
        ep = by_slug.get(p.stem)
        if ep is None:
            orphans.append(p.name)
            continue
        groups.setdefault(audio_release_tag(ep), []).append(p)
    for name in orphans:
        print(f"  skipping {name}: no episode in state with that slug")
    total = sum(len(v) for v in groups.values())
    print(f"{total} MP3(s) in docs/audio to move, across {len(groups)} release(s)", flush=True)
    moved, failed = [], []
    for tag in sorted(groups):
        paths = groups[tag]
        if dry:
            print(f"  would move {len(paths)} file(s) to {tag}")
            continue
        assets = release_assets(tag)
        if assets is None:
            print(f"  creating release {tag}", flush=True)
            create_release(tag)
            assets = {}
        todo = [p for p in paths if assets.get(p.name) != p.stat().st_size]
        if todo:
            upload(tag, todo)
            assets = release_assets(tag) or {}
        for p in paths:
            size = p.stat().st_size
            if assets.get(p.name) == size:
                ep = by_slug[p.stem]
                ep["audio_release"] = tag
                ep["bytes"] = size
                moved.append(p.name)
                if not keep:
                    p.unlink()
            else:
                failed.append(p.name)
        st.save()   # after every release, so a later failure keeps what is already done
    if dry:
        return 0
    print(f"moved {len(moved)} file(s) to Releases; {len(failed)} not confirmed", flush=True)
    for name in failed:
        print(f"  NOT MOVED: {name} (left in docs/audio)")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
