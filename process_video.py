import os
import subprocess

files = os.listdir("Video")
for file in files:
    tutorial_number = file.split(" ")[0]
    file_name = file.split(".mp4")[0]
    print(file_name)
    subprocess.run(["ffmpeg", "-i", f"Video/{file}", f"audios/{tutorial_number}_{file_name}.mp3"])