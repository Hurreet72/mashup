import sys
import os
import yt_dlp
import subprocess

if len(sys.argv) != 5:
    print("Usage: python main.py <Singer> <N> <Y> <OutputFile>")
    sys.exit()

singer = sys.argv[1]
N = int(sys.argv[2])
Y = int(sys.argv[3])
output_file = sys.argv[4]

folders = ["videos", "audios", "cuts", "output"]

for f in folders:
    if not os.path.exists(f):
        os.mkdir(f)

ydl_opts = {
    "format": "mp4",
    "outtmpl": "videos/%(id)s.%(ext)s",
    "noplaylist": True
}

with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    ydl.download([f"ytsearch{N}:{singer} songs"])

for file in os.listdir("videos"):
    video_path = os.path.join("videos", file)
    audio_path = os.path.join("audios", file.split(".")[0] + ".mp3")
    subprocess.run(["ffmpeg", "-i", video_path, "-q:a", "0", "-map", "a", audio_path, "-y"])

cut_files = []

for file in os.listdir("audios"):
    input_path = os.path.join("audios", file)
    cut_path = os.path.join("cuts", file)
    subprocess.run(["ffmpeg", "-i", input_path, "-t", str(Y), cut_path, "-y"])
    cut_files.append(cut_path)

with open("cuts/list.txt", "w") as f:
    for file in cut_files:
        f.write(f"file '{os.path.abspath(file)}'\n")

final_path = os.path.join("output", output_file)

subprocess.run([
    "ffmpeg", "-f", "concat", "-safe", "0",
    "-i", "cuts/list.txt",
    "-c", "copy",
    final_path, "-y"
])

print("Done:", final_path)