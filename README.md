# 🎬 Video BGM Splitter

Remove background music from videos and keep only vocals using Demucs + FFmpeg.

## ✅ Features

- 🎞 Extracts audio from video files (mp4, mkv, etc.)
- 🎤 Splits vocals and background music using Demucs
- 🧼 Automatically cleans up temporary files
- ⚡ Creates a final video with only the voice track
- 💻 One-command alias support

## 📁 Folder Structure

```
video_bgm_splitter/
├── source/       # Put your input video here
├── output/       # Output folder for the voice-only video
├── video_bgm_splitter.py
├── requirements.txt
├── .gitignore
└── README.md
```

## 🚀 How to Use

1. Put one video (e.g., `my_video.mp4`) into the `source/` folder.
2. Run the script:

```bash
python video_bgm_splitter.py
```

Or if you created an alias:

```bash
splitbgm
```

3. Check the `output/` folder — your new voice-only video will be there!

## ⚙️ Requirements

- Python 3.10+
- ffmpeg (install via `brew install ffmpeg` on macOS)
- [Demucs](https://github.com/facebookresearch/demucs)
- `soundfile`, `ffmpeg-python`

Install dependencies:

```bash
pip install -r requirements.txt
```

## 📝 License

MIT License
