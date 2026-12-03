# YT-Downloader CLI

# YouTube Video & Playlist Downloader

An interactive Python CLI tool powered by `yt-dlp` and `FFmpeg` for downloading high-quality YouTube videos, entire playlists, MP3 audio, and `.srt` subtitles directly into your system `Downloads` folder.

## Features

- **4K / Best Quality Video:** Downloads and merges the highest available video and audio streams into `.mp4` with English `.srt` subtitles.
- **1080p Cap:** Downloads Full HD (`<=1080p`) `.mp4` video with English `.srt` subtitles.
- **MP3 Audio Extraction:** Extracts the best available audio stream and converts it to 192 kbps `.mp3`.
- **Subtitles Only:** Downloads and converts English subtitles (manual or auto-generated) to `.srt` without downloading video.
- **Smart Playlist Handling:** Automatically detects playlists, prompts for a custom folder name (or defaults to the YouTube playlist title), and numbers files sequentially (`01 - Title.ext`).
- **Network Resilience:** Configured with 10 retries, 4 concurrent fragment downloads, and error-skipping so a single unavailable video will not abort a playlist.

---

## Prerequisites

1. **Python 3.11 or newer** (`yt-dlp` requires Python 3.11+).
2. **FFmpeg** (required for merging HD/4K video + audio, converting subtitles to `.srt`, and extracting `.mp3` audio).
3. **A JavaScript runtime** (such as [Deno](https://deno.com/) or Node.js v22+) is strongly recommended by `yt-dlp` for full YouTube extraction support.

### Installing FFmpeg

- **Fedora:**
  ```bash
  sudo dnf install [https://download1.rpmfusion.org/free/fedora/rpmfusion-free-release-$(rpm](https://download1.rpmfusion.org/free/fedora/rpmfusion-free-release-$(rpm) -E %fedora).noarch.rpm
  sudo dnf install ffmpeg
  ```
- **Ubuntu / Debian:**
  ```bash
  sudo apt update && sudo apt install ffmpeg
  ```
- **macOS (Homebrew):**
  ```bash
  brew install ffmpeg
  ```
- **Windows (Winget):**
  ```powershell
  winget install Gyan.FFmpeg
  ```

Verify FFmpeg is installed:
```bash
ffmpeg -version
```

---

## Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/](https://github.com/)<your-username>/<repo-name>.git
   cd <repo-name>
   ```

2. **Create and activate a virtual environment (recommended):**
   - **Linux / macOS:**
     ```bash
     python3 -m venv .venv
     source .venv/bin/activate
     ```
   - **Windows (PowerShell):**
     ```powershell
     python -m venv .venv
     .venv\Scripts\Activate.ps1
     ```

3. **Install dependencies:**
   ```bash
   pip install -U -r requirements.txt
   ```

---

## Usage

Run the script from your terminal:

```bash
python3 downloader.py
```

Follow the interactive prompts:

1. **Paste a YouTube video or playlist URL.**
2. **If a playlist is detected**, enter a custom folder name or press **Enter** to use the official YouTube playlist title.
3. **Select a format:**
   - `1` — Best Quality (Up to 4K Video + Audio + `.srt` Subtitles)
   - `2` — 1080p Video + Audio + `.srt` Subtitles
   - `3` — Audio Only (`.mp3`)
   - `4` — Subtitles Only (`.srt`)

### Output Location

All downloads are saved to your system's `~/Downloads` directory:
- **Single video:** `~/Downloads/<Video Title>.<ext>`
- **Playlist:** `~/Downloads/<Folder Name>/01 - <Video Title>.<ext>`

---

## Keeping It Working

YouTube frequently changes its backend. If downloads fail or return HTTP errors, update `yt-dlp` first:

```bash
pip install -U "yt-dlp[default]"
```

## Disclaimer

This tool is intended for downloading content you have the right to access and save (such as Creative Commons videos, public domain material, or your own uploads). Respect YouTube's Terms of Service and applicable copyright laws.
