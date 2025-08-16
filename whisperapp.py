import whisper
import sys
import os
from pathlib import Path

def transcribe_mp4(video_path, model_size="medium", output_format="txt"):
    """
    Transcribe an MP4 file to English text using Whisper
    
    Args:
        video_path (str): Path to the MP4 file
        model_size (str): Whisper model size (tiny, base, small, medium, large)
        output_format (str): Output format (txt, srt, vtt, tsv, json)
    """
    
    # Check if file exists
    if not os.path.exists(video_path):
        print(f"Error: File '{video_path}' not found")
        return
    
    # Load Whisper model
    print(f"Loading Whisper model: {model_size}")
    model = whisper.load_model(model_size)
    
    # Transcribe the video
    print(f"Transcribing: {video_path}")
    result = model.transcribe(
        video_path,
        language="en",  # Force English
        task="transcribe"  # Use "translate" to translate to English instead
    )
    
    # Generate output filename
    video_name = Path(video_path).stem
    output_file = f"{video_name}_transcript.{output_format}"
    
    # Save transcript based on format
    if output_format == "txt":
        with open(output_file, "w", encoding="utf-8") as f:
            f.write(result["text"])
    
    elif output_format == "srt":
        # Create SRT subtitle format
        with open(output_file, "w", encoding="utf-8") as f:
            for i, segment in enumerate(result["segments"], 1):
                start_time = format_time(segment["start"])
                end_time = format_time(segment["end"])
                text = segment["text"].strip()
                f.write(f"{i}\n{start_time} --> {end_time}\n{text}\n\n")
    
    elif output_format == "json":
        import json
        with open(output_file, "w", encoding="utf-8") as f:
            json.dump(result, f, indent=2, ensure_ascii=False)
    
    print(f"Transcript saved to: {output_file}")
    return result

def format_time(seconds):
    """Convert seconds to SRT time format (HH:MM:SS,mmm)"""
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = int(seconds % 60)
    millisecs = int((seconds % 1) * 1000)
    return f"{hours:02d}:{minutes:02d}:{secs:02d},{millisecs:03d}"

def main():
    # Example usage
    if len(sys.argv) < 2:
        print("Usage: python whisperapp.py <video_file.mp4> [model_size] [output_format]")
        print("Model sizes: tiny, base, small, medium, large")
        print("Output formats: txt, srt, vtt, json")
        print("\nExample: python whisperapp.py video.mp4 medium srt")
        return
    
    video_file = sys.argv[1]
    model_size = sys.argv[2] if len(sys.argv) > 2 else "medium"
    output_format = sys.argv[3] if len(sys.argv) > 3 else "txt"
    
    # Transcribe the video
    transcribe_mp4(video_file, model_size, output_format)

if __name__ == "__main__":
    main()
