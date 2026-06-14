from pydub import AudioSegment
import os


def audio_convert(filename):
    sound_dir = "sound"

    for i in os.listdir(sound_dir):
        name, ext = os.path.splitext(i)
        if name == filename:
            if ext in [".wav", ".mp3", ".aac", ".ogg"]:
                break
    else: return False

    if ext != '.wav':
        audio = AudioSegment.from_file(f"{sound_dir}/{name}{ext}")
        audio.export(f"sound/{filename}.wav", format="wav")
        os.remove(f"{sound_dir}/{name}{ext}")

    return True
