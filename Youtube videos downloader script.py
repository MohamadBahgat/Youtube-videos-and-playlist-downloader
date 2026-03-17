from yt_dlp import YoutubeDL
import pandas as pd

#     print("Playlist Videos (in order):")
#     for i, video in enumerate(playlist_info['entries'], 1):
#         title = video.get('title', 'Unknown')
#         print(f"{i}. {title}")

# from pathlib import Path

# path_with_space = Path('testing123.txt')
# if path_with_space.exists():
#     print(f"'{path_with_space}' exists.")
# else: print('Not Exsits')

def playlist_title_info(playlist_url):
#    playlist_url = "https://www.youtube.com/playlist?list=PLX8aMl9wthorUbXZnINCMrDBEECbWeii9"
    ydl_opts = {
        'extract_flat': True,  # Just metadata, no download
        'playlist_items': None  # All videos
    }

    with YoutubeDL(ydl_opts) as ydl:
        playlist_info = ydl.extract_info(playlist_url, download=False)
    # Extract titles from the playlist_info
    titles = [video.get('title', 'Unknown') for video in playlist_info['entries']]
    # Create a DataFrame
    df_titles = pd.DataFrame(titles, columns=['Title'])
    return df_titles

# Function to download a single video or playlist given its URL and output path
def download_video(video_url, output_path):
    ydl_opts = {
        'format': 'bestvideo+bestaudio/best',  # Download best video and audio quality
        'outtmpl': output_path,  # Output file name template
        'merge_output_format': 'mp4',   # Force merge into MP4
        # 'ffmpeg_location': r'C:\ffmpeg\bin',  # Uncomment if ffmpeg not in PATH
        'ignoreerrors': True,    # Continue downloading even if some videos fail
        'verbose': True,         # Show detailed download information
        'quiet': False           # Show progress
    }
    try:
        with YoutubeDL(ydl_opts) as ydl:
            ydl.download([video_url])  # Pass the video/playlist URL directly to download it
    except Exception as e:
        print(f"Download error: {e}. Ensure ffmpeg is at C:\\ffmpeg\\bin.")

# Function to download the first `n` videos from a playlist.
def download_playlist_first_n(playlist_url, n, output_path):
    ydl_opts = {
        'format': 'bestvideo+bestaudio/best',  # Download best video and audio quality
        'outtmpl': output_path,  # Output file name template
        'merge_output_format': 'mp4',   # Force merge into MP4
        'ffmpeg_location': r'C:\ffmpeg\bin',  # Uncomment if ffmpeg not in PATH
        'playlist_items': f"1-{n}",  # Download only the first n items
        'ignoreerrors': True,
        'verbose': True,
        'quiet': False           # Show progress
    }
    try:
        with YoutubeDL(ydl_opts) as ydl:
            ydl.download([playlist_url])
    except Exception as e:
        print(f"Download error: {e}. Ensure ffmpeg is at C:\\ffmpeg\\bin.")

# Function to download specific videos from a playlist by index.
def download_playlist_items(playlist_url, items, output_path):
    """Download specific videos from a playlist by their index numbers.

    Args:
        playlist_url (str): URL of the YouTube playlist
        items (str): Comma-separated list of indices or ranges, e.g., "1,3,5" or "1-5,7,10-12"
        output_path (str): Output template for downloaded files
    """
    ydl_opts = {
        'format': 'bestvideo+bestaudio/best',  # Download best video and audio quality
        'outtmpl': output_path,  # Output file name template
        'merge_output_format': 'mp4',   # Force merge into MP4
        'ffmpeg_location': r'C:\ffmpeg\bin',  # Uncomment if ffmpeg not in PATH
        'playlist_items': items,  # Download only specified items
        'ignoreerrors': True,
        'verbose': True,
        'quiet': False           # Show progress
    }
    try:
        with YoutubeDL(ydl_opts) as ydl:
            ydl.download([playlist_url])
    except Exception as e:
        print(f"Download error: {e}. Ensure ffmpeg is at C:\\ffmpeg\\bin.")

# # Options for downloading the playlist
# ydl_download_opts = {
#     'format': 'bestvideo+bestaudio/best',  # Download best video and audio quality
#     'outtmpl': 'Datashpere Data/%(playlist)s/%(playlist_index)s - %(title)s.%(ext)s', # Output file name template
#     'noplaylist': False,  # Make sure to process the playlist
#     'ignoreerrors': True, # Continue downloading even if some videos fail
#     'verbose': True       # Show detailed download information
# }

# print(f"Starting download of videos from: {playlist_url}")

# with YoutubeDL(ydl_download_opts) as ydl:
#     # Pass the playlist URL directly to download all videos in it
#     ydl.download([playlist_url])

print("Download process finished. The videos are saved in a folder named after the playlist title.")

if __name__ == '__main__':
    output_path  = 'Datashpere Data/%(playlist)s/%(playlist_index)s - %(title)s.%(ext)s'
    playlist_url = "https://www.youtube.com/playlist?list=PLX8aMl9wthorUbXZnINCMrDBEECbWeii9"
    df_titles = playlist_title_info(playlist_url)

    # Print the DataFrame to show the data
#    print(df_titles.index.tolist())

    # Save the DataFrame to a CSV file
 #   df_titles.to_csv('playlist_titles.csv', index=False)
 #   print("playlist_titles.csv has been successfully created.")

    # Save the DataFrame to an Excel file
 #   df_titles.to_excel('playlist_titles.xlsx', index=False)
 #   print("playlist_titles.xlsx has been successfully created.")

    download_playlist_items(playlist_url, "1-61", output_path)
