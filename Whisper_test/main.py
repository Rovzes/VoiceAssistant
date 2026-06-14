import sys

from audio_convert import audio_convert
from speech_to_text import speech_to_text
from llm_corr import parse_command
from execute import execute
import time
import os

def main(args):
    filename = args[0]

    st = time.time()
    print(f"\nSTART {filename}\n")

    if not audio_convert(filename):
        print(f"File {filename} not found")
        return

    print("Transcribe...")
    speech_to_text(filename)
    print(f"Transcribe done for {time.time() - st}")

    print("Parse command...")
    parse_command(filename)
    print(f"Parse command done for {time.time() - st}")

    print("Execute...")
    execute(filename)
    print(f"{filename} executed\n")

    print(f"DONE {filename}\ntime: {time.time() - st}\n\n")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        main(sys.argv[1:])
    else:
        print("Please input the filename")
