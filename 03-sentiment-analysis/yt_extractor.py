
import yt_dlp

ydl = yt_dlp.YoutubeDL()


def get_videos_info(url):
    with ydl:
        result = ydl.extract_info(
            url,
            download=False
        )

    if "entries" in result:
        return result["entries"][0]

    return result


def get_audio_url(video_info):
    for f in video_info['formats']:
        if f['ext'] == "m4a":
            return f['url']


if __name__ == "__main__":
    video_info = get_videos_info(
        "https://www.youtube.com/watch?v=e-kSGNzu0hM"
    )

    audio_url = get_audio_url(video_info)
    print(audio_url)
