def _generate_azure_tts(text, output_file, voice=None):
    """Generate audio using Azure Speech TTS (cognitiveservices)."""
    api_key = os.getenv("AZURE_SPEECH_KEY")
    region = os.getenv("AZURE_SPEECH_REGION")
    voice = voice or os.getenv("AZURE_SPEECH_VOICE", "en-US-JennyNeural")

    if not api_key or not region:
        raise ValueError("AZURE_SPEECH_KEY and AZURE_SPEECH_REGION must be set for Azure Speech TTS")

    endpoint = f"https://{region}.tts.speech.microsoft.com/cognitiveservices/v1"

    headers = {
        "Ocp-Apim-Subscription-Key": api_key,
        "Content-Type": "application/ssml+xml",
        "X-Microsoft-OutputFormat": "audio-16khz-128kbitrate-mono-mp3",
        "User-Agent": "tts-client"
    }

    # SSML payload
    ssml = f"""
    <speak version='1.0' xml:lang='en-US'>
        <voice xml:lang='en-US' name='{voice}'>
            {text}
        </voice>
    </speak>
    """

    try:
        response = requests.post(endpoint, headers=headers, data=ssml.encode("utf-8"), timeout=30)
        response.raise_for_status()

        with open(output_file, "wb") as f:
            f.write(response.content)

        print(f"Azure Speech TTS audio saved to: {output_file}")
        return output_file

    except requests.exceptions.RequestException as e:
        raise RuntimeError(f"Azure Speech TTS failed: {e}")
