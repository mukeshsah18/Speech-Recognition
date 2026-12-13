import os
import yt_dlp


def get_videos_info(url):
    options = {
        "quiet": True,
        "no_warnings": False,
        "noplaylist": True,
    }

    with yt_dlp.YoutubeDL(options) as ydl:
        return ydl.extract_info(url, download=False)


def download_audio(url, output_folder="data"):
    os.makedirs(output_folder, exist_ok=True)

    options = {
        "format": "bestaudio[ext=m4a]/bestaudio/best",
        "outtmpl": os.path.join(output_folder, "audio.%(ext)s"),
        "noplaylist": True,
        "quiet": False,
    }

    with yt_dlp.YoutubeDL(options) as ydl:
        video_info = ydl.extract_info(url, download=True)
        audio_filename = ydl.prepare_filename(video_info)

    return audio_filename


if __name__ == "__main__":
    video_url = "https://youtu.be/e-kSGNzu0hM"
    audio_filename = download_audio(video_url)
    print("Audio saved to:", audio_filename)
