# 🎵 Mashup Generator Project

This project implements a Mashup Generator as required in the assignment.

## 📌 Project Overview

The application performs the following tasks:

1. Downloads N videos of a given singer from YouTube.
2. Converts videos to audio format.
3. Cuts the first Y seconds from each audio.
4. Merges all audio clips into a single output file.
5. Provides a Web Interface to generate and download the mashup in ZIP format.

---

## 🛠 Technologies Used

- Python
- Flask
- yt-dlp
- FFmpeg
- Git & GitHub

---


## ▶ Program 1: Command Line Usage

python main.py "<SingerName>" <NumberOfVideos> <AudioDuration> <OutputFileName>

---


## 🌐 Program 2: Web Application

Run: python app.py

Run from terminal:

---

User provides:
- Singer Name
- Number of Videos (>10)
- Duration (>20 sec)
- Email ID

The system:
- Generates mashup
- Creates ZIP file
- Allows user to download the result
