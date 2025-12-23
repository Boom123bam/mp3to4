import subprocess
import sys
import os
from os import listdir
from os.path import isfile, join

def convert_mp3_to_mp4_ffmpeg(input_mp3, output_mp4, text="Audio", resolution="1280x720"):
    """Convert using FFmpeg command line"""
    
    cmd = [
        'ffmpeg',
        '-i', input_mp3,
        '-f', 'lavfi',
        '-i', f'color=c=black:s={resolution}:r=1',
        '-vf', f"drawtext=text='{text}':fontcolor=white:fontsize=60:x=(w-text_w)/2:y=(h-text_h)/2",
        '-c:v', 'libx264',
        '-c:a', 'aac',
        '-shortest',
        '-y',  # Overwrite output file
        output_mp4
    ]
    
    print(f"Converting: {input_mp3} -> {output_mp4}")
    print(f"Text: {text}")
    
    try:
        subprocess.run(cmd, check=True)
        print(f"Successfully created: {output_mp4}")
        return True
    except subprocess.CalledProcessError as e:
        print(f"Error: {e}")
        return False
    except FileNotFoundError:
        print("Error: FFmpeg not found. Please install FFmpeg first.")
        print("Download from: https://ffmpeg.org/download.html")
        return False

if __name__ == "__main__":
    if not os.path.exists("input") or not os.path.exists("output"):
        os.makedirs("input", exist_ok=True)
        os.makedirs("output", exist_ok=True)

    text = sys.argv[1] if len(sys.argv) > 1 else "This video probably sucks.\nI just made it as an exercise for myself."
    input_files = [f for f in listdir("input") if isfile(join("input", f))]
    output_files = [f for f in listdir("output") if isfile(join("output", f))]
    
    for file in input_files:
        if file.replace('.mp3', '.mp4') in output_files:
            print(f"Skipping {file}, output already exists.")
            continue
        if file.lower().endswith('.mp3'):
            input_path = join("input", file)
            output_path = join("output", file.replace('.mp3', '.mp4'))
            convert_mp3_to_mp4_ffmpeg(input_path, output_path, text)