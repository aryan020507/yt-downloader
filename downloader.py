import os
import yt_dlp


def download_media():
    url = input("Enter YouTube Video or Playlist URL: ").strip()

    # Automatically point to Fedora's system Downloads folder (/home/aryanpandey/Downloads)
    base_downloads_dir = os.path.expanduser("~/Downloads")
    os.makedirs(base_downloads_dir, exist_ok=True)

    # Check if the URL is a playlist and ask for a custom folder name
    if "list=" in url:
        folder_name = input(
            "Playlist detected! Enter a folder name for this playlist (or press"
            " Enter to use YouTube's playlist title): "
        ).strip()
        if folder_name:
            # Saves to ~/Downloads/YourCustomName/01 - VideoTitle.ext
            output_template = os.path.join(
                base_downloads_dir,
                folder_name,
                "%(playlist_index)02d - %(title)s.%(ext)s",
            )
        else:
            # Fallback to the official YouTube playlist title if left blank
            output_template = os.path.join(
                base_downloads_dir,
                "%(playlist_title)s",
                "%(playlist_index)02d - %(title)s.%(ext)s",
            )
    else:
        # Single video saves directly to ~/Downloads/VideoTitle.ext
        output_template = os.path.join(
            base_downloads_dir, "%(title)s.%(ext)s"
        )

    print("\nSelect Format:")
    print("1. Best Quality (Up to 4K Video + Audio + Subtitles)")
    print("2. 1080p Video + Audio + Subtitles")
    print("3. Audio Only (MP3)")
    print("4. Subtitles Only (.srt)")
    choice = input("Enter choice (1/2/3/4): ").strip()

    # Base configuration with network resilience
    ydl_opts = {
        "outtmpl": output_template,
        "ignoreerrors": True,
        "retries": 10,
        "fragment_retries": 10,
        "abort_on_unavailable_fragments": True,
        "concurrent_fragments": 4,
    }

    subtitle_opts = {
        "writesubtitles": True,
        "writeautomaticsub": True,
        "subtitleslangs": ["en"],
        "subtitlesformat": "srt",
        "postprocessors": [{
            "key": "FFmpegSubtitlesConvertor",
            "format": "srt",
        }],
    }

    if choice == "1":
        ydl_opts.update(subtitle_opts)
        ydl_opts["format"] = "bestvideo+bestaudio/best"
        ydl_opts["merge_output_format"] = "mp4"

    elif choice == "2":
        ydl_opts.update(subtitle_opts)
        ydl_opts["format"] = "bestvideo[height<=1080]+bestaudio/best[height<=1080]"
        ydl_opts["merge_output_format"] = "mp4"

    elif choice == "3":
        ydl_opts["format"] = "bestaudio/best"
        ydl_opts["postprocessors"] = [{
            "key": "FFmpegExtractAudio",
            "preferredcodec": "mp3",
            "preferredquality": "192",
        }]

    elif choice == "4":
        ydl_opts.update(subtitle_opts)
        ydl_opts["skip_download"] = True

    else:
        print("Invalid choice. Exiting.")
        return

    print("\nStarting process...")
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
        print(f"\nProcess finished! Check your '{base_downloads_dir}' folder.")
    except Exception as e:
        print(f"\nAn error occurred: {e}")


if __name__ == "__main__":
    download_media()