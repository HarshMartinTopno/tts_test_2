import os
from dotenv import load_dotenv
import azure.cognitiveservices.speech as speechsdk

# Load .env file
load_dotenv()

speech_key = os.getenv("AZURE_SPEECH_KEY")
service_region = os.getenv("AZURE_SPEECH_REGION")

def text_to_speech(text, filename="output.wav"):
    speech_config = speechsdk.SpeechConfig(subscription=speech_key, region=service_region)
    speech_config.speech_synthesis_voice_name = "en-US-JennyNeural"

    audio_config = speechsdk.audio.AudioOutputConfig(filename=filename)
    synthesizer = speechsdk.SpeechSynthesizer(speech_config=speech_config, audio_config=audio_config)

    result = synthesizer.speak_text_async(text).get()

    if result.reason == speechsdk.ResultReason.SynthesizingAudioCompleted:
        print(f"✅ Audio saved to {filename}")
    else:
        if result.reason == speechsdk.ResultReason.Canceled:
            cancellation = result.cancellation_details
            print("❌ CANCELED: Reason =", cancellation.reason)
            print("❌ CANCELED: ErrorDetails =", cancellation.error_details)
            print("❌ CANCELED: Did you update the subscription info?")

        print(f"⚠️ Error: {result.reason}")

# Example
text_to_speech("Hello from Azure TTS with .env!")
