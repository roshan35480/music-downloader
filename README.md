# YouTube Music MP3 Downloader

A modern, card-based GUI application for downloading high-quality MP3 audio from YouTube videos.

## Owner Information
- **Name:** Roshan
- **Email:** roshanofficial038@gmail.com

## Features
- 🎵 Download MP3 audio from any YouTube video
- 🖥️ Modern, Figma-inspired dark UI with card layout
- 📁 Custom download directory selection
- 🔊 Audio quality presets (Best, High, Medium, Low)
- ⚡ Fast, multi-threaded downloads powered by `yt-dlp`
- ✅ Real-time progress feedback and status messages

## Requirements
- Python 3.8 or higher
- FFmpeg (for audio conversion)

## Installation

1. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Install FFmpeg:
   - **Windows:** Download from the [FFmpeg website](https://ffmpeg.org/download.html) and add it to your PATH
   - **macOS:** `brew install ffmpeg`
   - **Linux:** `sudo apt-get install ffmpeg` or `sudo yum install ffmpeg`

## Usage

1. Run the application:
   ```bash
   python music.py
   ```
2. Paste the YouTube video URL
3. Select the desired audio quality
4. (Optional) Choose a download folder
5. Click **Download MP3**
6. Wait for the download and conversion to complete

## Notes
- Ensure you have a stable internet connection
- Downloads default to `~/Downloads/YouTube Music` unless changed
- Use responsibly and respect YouTube's Terms of Service

## Troubleshooting

**Error: FFmpeg not found**
- Ensure FFmpeg is installed and available in your system PATH

**Error: yt-dlp not found**
- Run `pip install yt-dlp`

**Download fails**
- Double-check the YouTube URL
- Some videos (private, age-restricted) cannot be downloaded
- Verify your network connection

## License
This project is intended for personal use only.
