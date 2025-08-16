import whisper

print("Testing whisper import...")
try:
    model = whisper.load_model("base")  # Try smaller model first
    print("Model loaded successfully!")
except Exception as e:
    print(f"Error: {e}")