import youtube_dl

ydl = youtube_dl.YoutubeDL()


def get_videos_info(url):
    with ydl:
        result = ydl.extract_info(
            url,
            download = False
        )
    if "entries" in result:
        return result["entries"][0]
    return result

def get_audio_url(video_info):
    print(video_info)
    
    
if __name__ == "__main__":
    video_info = get_videos_info()
    audio_url = get_audio_url()
    print(audio_url)