
import os
import json

from yt_extractor import get_videos_info, download_audio
from api import upload, save_transcript


def save_video_sentiments(url):

    # Get YouTube video information
    video_info = get_videos_info(url)

    title = video_info["title"].strip().replace(" ", "_")
    title = "data/" + title

    # Download audio
    audio_filename = download_audio(url)
    print("Audio downloaded:", audio_filename)

    # Upload audio to AssemblyAI
    audio_url = upload(audio_filename)

    if not audio_url:
        print("Audio upload failed!")
        return

    # Transcription and sentiment analysis
    success = save_transcript(
        audio_url,
        title,
        sentiment_analysis=True
    )

    # Remove temporary audio
    if os.path.exists(audio_filename):
        os.remove(audio_filename)
        print("Temporary audio file removed.")

    if not success:
        print("Transcription failed!")
        return

    # Read sentiment results
    sentiment_file = title + "_sentiments.json"

    with open(sentiment_file, "r") as f:
        data = json.load(f)

    positives = []
    negatives = []
    neutrals = []

    for result in data:
        text = result["text"]

        if result["sentiment"] == "POSITIVE":
            positives.append(text)

        elif result["sentiment"] == "NEGATIVE":
            negatives.append(text)

        else:
            neutrals.append(text)

    n_pos = len(positives)
    n_neg = len(negatives)
    n_neut = len(neutrals)

    print("Num positives:", n_pos)
    print("Num negatives:", n_neg)
    print("Num neutrals:", n_neut)

    # Calculate positive ratio
    total = n_pos + n_neg

    if total > 0:
        r = n_pos / total
        print(f"Positive ratio: {r:.3f}")
    else:
        print("No positive or negative sentiments found.")


if __name__ == "__main__":
    save_video_sentiments(
        "https://youtu.be/e-kSGNzu0hM"
    )
