import os   # ✅ make sure os is imported
from dotenv import load_dotenv
from pathlib import Path

# import the function from your module
from tts import _generate_azure_tts  

# Load environment variables
load_dotenv()

def test_azure_tts():
    output_file = "test_output_azure.mp3"
    try:
        result = _generate_azure_tts("Hello! This is a test from Azure Speech TTS.", output_file)
        if Path(result).exists():
            print(f"✅ Test successful: Audio file created at {result}")
        else:
            print("❌ File was not created.")
    except Exception as e:
        print(f"❌ Test failed: {e}")

if __name__ == "__main__":
    test_azure_tts()
