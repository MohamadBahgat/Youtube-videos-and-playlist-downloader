# YouTube Playlist Downloader and Analyzer

This Python script allows you to extract metadata from YouTube playlists, save video titles to CSV or Excel files, and download videos with high quality audio and video merged into MP4 format.

## Features

- **Extract Playlist Info**: Fetch video titles from any YouTube playlist without downloading videos.
- **Save Titles**: Export playlist titles to CSV or Excel files for easy analysis or archiving.
- **Download Videos**: Download individual videos or specific videos from playlists.
- **Flexible Selection**: Choose to download the first N videos or specific videos by index (e.g., videos 1, 3, 5).
- **High Quality**: Downloads best available video and audio, merged into MP4 using ffmpeg.
- **Error Handling**: Continues downloading even if some videos fail.

## Requirements

- Python 3.8+
- yt-dlp
- pandas
- openpyxl (for Excel export)
- ffmpeg (for video merging)

## Installation

1. Clone this repository:
   ```bash
   git clone https://github.com/yourusername/youtube-playlist-downloader.git
   cd youtube-playlist-downloader
   ```

2. Install dependencies:
   ```bash
   pip install yt-dlp pandas openpyxl
   ```

3. Install ffmpeg:
   - **Windows**: Download from https://ffmpeg.org/download.html and add to PATH, or use winget: `winget install ffmpeg`
   - **macOS**: `brew install ffmpeg`
   - **Linux**: `sudo apt install ffmpeg`

## Usage

### Basic Usage

Run the script:
```bash
python Testing1.py
```

This will:
- Extract titles from the hardcoded playlist URL
- Print the titles
- Download the 2nd video from the playlist

### Functions Available

- `playlist_title_info(playlist_url)`: Returns a DataFrame with video titles
- `download_video(video_url, output_path)`: Download a single video
- `download_playlist_first_n(playlist_url, n, output_path)`: Download first N videos
- `download_playlist_items(playlist_url, items, output_path)`: Download specific videos by index

### Examples

```python
from Testing1 import download_playlist_items, playlist_title_info

# Get titles
df = playlist_title_info("https://www.youtube.com/playlist?list=...")
print(df)

# Download videos 1, 3, and 5
download_playlist_items(
    "https://www.youtube.com/playlist?list=...",
    "1,3,5",
    "downloads/%(title)s.%(ext)s"
)
```

## Configuration

- **Output Path Template**: Customize file naming with variables like `%(title)s`, `%(playlist)s`, etc.
- **Video Quality**: Uses `'bestvideo+bestaudio/best'` for highest quality.
- **Merge Format**: Forces MP4 output for compatibility.

## Use Cases

- **Content Creators**: Archive playlist metadata for analysis
- **Educators**: Download educational videos for offline viewing
- **Researchers**: Collect data on video titles and availability
- **Archivists**: Preserve YouTube content before it gets removed

## License

MIT License - feel free to use and modify.

## Contributing

Pull requests welcome! Please test on multiple platforms.

## Disclaimer

Respect YouTube's Terms of Service. This tool is for personal use only. Do not use for copyright infringement.