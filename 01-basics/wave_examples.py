# Audio File Foramt: mp3, flac, wav

import wave

# Audio Signal Parameters
# - number of channels: 1 (mono) or 2 (stereo)
# - sample width: 1, 2, or 4 bytes  
# - frame rate  / sample rate: 8000, 16000, 44100 Hz etc.
# - number of frames: total number of audio samples
# - value of a frame: audio data in bytes

obj = wave.open("output.wav", "rb")

print("Number of Channels:", obj.getnchannels())
print("Sample Width (bytes):", obj.getsampwidth())
print("Frame Rate (samples per second):", obj.getframerate())
print("Number of Frames:", obj.getnframes())
print("Parameters:", obj.getparams())

time_audio = obj.getnframes() / obj.getframerate()
print("Duration (seconds):", time_audio)

frames = obj.readframes(-1) #obj.getnframes() 
print("Type of Frames:", type(frames), type(frames[0]))
print("Length of Frames:", len(frames)/2) # 2 bytes per sample for 16-bit audio

obj.close()

obj_new = wave.open("output_copy.wav", "wb")

obj_new.setnchannels(1)
obj_new.setsampwidth(2)
obj_new.setframerate(16000.0)

obj_new.writeframes(frames)

obj_new.close()