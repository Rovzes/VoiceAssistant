import os

os.add_dll_directory(r"\ffmpeg-7.1-full_build-shared\bin")

import whisperx


def speech_to_text(filename):

    device = "cpu"
    batch_size = 16
    compute_type = "int8"

    asr_options = {
        "suppress_tokens": [-1]
    }

    model = whisperx.load_model("large-v3", device, asr_options=asr_options, compute_type=compute_type)


    audio = whisperx.load_audio(f"sound/{filename}.wav")
    result = model.transcribe(audio, batch_size=batch_size, language="ru")
    # model_a, metadata = whisperx.load_align_model(
    #     language_code=result["language"],
    #     device=device,
    #     model_name="./alignment_model")
    # result = whisperx.align(result["segments"], model_a, metadata, audio, device, return_char_alignments=False)

    with open("data/" + filename + ".txt", "w", encoding="utf-8") as f:
        for i in result["segments"]:
            f.write(i["text"]+"\n")

    return f"data/{filename}.txt"
