import os
import subprocess
import sys
import shutil
from pathlib import Path

VIDEO_EXTENSIONS = [".mp4", ".mkv", ".mov", ".avi"]

def extract_audio(video_path, output_audio):
    print("[1/3] 🎵 영상에서 오디오 추출 중...")
    subprocess.run([
        "ffmpeg", "-y", "-i", video_path,
        "-vn", "-acodec", "pcm_s16le", "-ar", "44100", "-ac", "2", str(output_audio)
    ], check=True)
    print("-> 오디오 추출 완료:", output_audio)

def separate_audio(audio_path):
    print("[2/3] 🎧 Demucs로 음성 분리 중...")
    subprocess.run(["demucs", "--two-stems=vocals", str(audio_path)], check=True)
    for model_dir in ["separated/htdemucs", "separated/demucs"]:
        sep_path = Path(model_dir) / Path(audio_path).stem
        if sep_path.exists():
            return sep_path
    raise RuntimeError("분리된 파일 디렉토리를 찾을 수 없습니다.")

def find_bgm_file(sep_dir):
    candidates = ["no_vocals.wav", "accompaniment.wav", "other.wav"]
    for name in candidates:
        path = sep_dir / name
        if path.exists():
            print(f"-> BGM 파일 감지: {name}")
            return path
    print("⚠️ BGM 파일을 찾을 수 없습니다.")
    return None

def merge_audio_with_video(video_path, vocals_path, output_path):
    print("[3/3] 🎬 영상에 vocals.wav 입히는 중...")
    subprocess.run([
        "ffmpeg", "-y", "-i", str(video_path), "-i", str(vocals_path),
        "-c:v", "copy", "-map", "0:v:0", "-map", "1:a:0", str(output_path)
    ], check=True)
    print("-> 보컬 영상 저장 완료:", output_path)

def clean_temp_files(audio_path, sep_dir, output_dir):
    print("🧹 임시 파일 정리 중...")

    if audio_path.exists():
        audio_path.unlink()

    root_sep_dir = sep_dir.parent.parent
    if root_sep_dir.exists():
        shutil.rmtree(root_sep_dir)

    for f in output_dir.glob("*.wav"):
        f.unlink()

    print("-> 임시 파일 삭제 완료 ✅")

def find_single_video(source_dir):
    video_files = [f for f in source_dir.iterdir() if f.suffix.lower() in VIDEO_EXTENSIONS]
    if not video_files:
        print("❌ source/ 폴더에 영상 파일이 없습니다.")
        sys.exit(1)
    if len(video_files) > 1:
        print("⚠️ source/ 폴더에 영상이 여러 개 있습니다. 하나만 넣어주세요.")
        for f in video_files:
            print(" -", f.name)
        sys.exit(1)
    return video_files[0]

def main():
    BASE_DIR = Path(__file__).resolve().parent
    source_dir = BASE_DIR / "source"
    output_dir = BASE_DIR / "output"
    output_dir.mkdir(exist_ok=True)
    source_dir.mkdir(exist_ok=True)

    video_path = find_single_video(source_dir)
    audio_path = BASE_DIR / "audio.wav"

    print(f"🎯 대상 영상: {video_path.name}")

    extract_audio(video_path, audio_path)
    sep_dir = separate_audio(audio_path)

    vocals = sep_dir / "vocals.wav"
    bgm = find_bgm_file(sep_dir)

    if vocals.exists():
        shutil.copy(vocals, output_dir / "vocals.wav")
    else:
        print("❌ vocals.wav 파일이 존재하지 않습니다.")
        sys.exit(1)

    if bgm:
        shutil.copy(bgm, output_dir / "bgm.wav")

    final_video = output_dir / "vocals_video.mp4"
    merge_audio_with_video(video_path, vocals, final_video)

    clean_temp_files(audio_path, sep_dir, output_dir)

    print(f"\n✅ 최종 결과물: {final_video} (나머지 파일은 자동 삭제되었습니다)")

if __name__ == "__main__":
    main()
