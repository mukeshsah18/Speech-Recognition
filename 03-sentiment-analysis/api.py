import json
import time
import requests
from api_secrets import API_KEY_ASSEMBLYAI


upload_endpoint = "https://api.assemblyai.com/v2/upload"
transcript_endpoint = "https://api.assemblyai.com/v2/transcript"

headers_auth_only = {"authorization": API_KEY_ASSEMBLYAI}
headers = {
    "authorization": API_KEY_ASSEMBLYAI,
    "content-type": "application/json",
}

CHUNK_SIZE = 5_242_880  # 5 MB


def upload(filename):
    def read_file():
        with open(filename, "rb") as audio_file:
            while True:
                data = audio_file.read(CHUNK_SIZE)
                if not data:
                    break
                yield data

    response = requests.post(
        upload_endpoint,
        headers=headers_auth_only,
        data=read_file(),
        timeout=120,
    )
    response.raise_for_status()
    return response.json()["upload_url"]


def transcribe(audio_url, sentiment_analysis):
    transcript_request = {
        "audio_url": audio_url,
        "sentiment_analysis": sentiment_analysis,
    }

    response = requests.post(
        transcript_endpoint,
        json=transcript_request,
        headers=headers,
        timeout=30,
    )
    response.raise_for_status()
    return response.json()["id"]


def poll(transcript_id):
    polling_endpoint = transcript_endpoint + "/" + transcript_id
    response = requests.get(polling_endpoint, headers=headers, timeout=30)
    response.raise_for_status()
    return response.json()


def get_transcription_result_url(audio_url, sentiment_analysis):
    transcript_id = transcribe(audio_url, sentiment_analysis)

    while True:
        data = poll(transcript_id)
        status = data["status"]
        print("Transcription status:", status)

        if status == "completed":
            return data, None

        if status == "error":
            return None, data.get("error", "Unknown transcription error")

        time.sleep(10)


def save_transcript(audio_url, title, sentiment_analysis=False):
    data, error = get_transcription_result_url(audio_url, sentiment_analysis)

    if error:
        print("Transcription error:", error)
        return False

    if not data.get("text"):
        print("Transcription completed, but no text was returned.")
        return False

    with open(title + ".txt", "w", encoding="utf-8") as file:
        file.write(data["text"])

    if sentiment_analysis:
        sentiments = data.get("sentiment_analysis_results") or []
        with open(title + "_sentiments.json", "w", encoding="utf-8") as file:
            json.dump(sentiments, file, indent=4, ensure_ascii=False)

    print("Transcript saved successfully.")
    return True
