import os

from exa_py import Exa
from elevenlabs.client import ElevenLabs
from elevenlabs.play import play
from openai import OpenAI
import speech_recognition as sr
from dotenv import load_dotenv

load_dotenv()
r = sr.Recognizer()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
ELEVENLABS_API_KEY = os.getenv("ELEVENLABS_API_KEY")
EXA_API_KEY = os.getenv("EXA_API_KEY")

exa = Exa(EXA_API_KEY) if EXA_API_KEY else None

if not ELEVENLABS_API_KEY:
    raise RuntimeError("ELEVENLABS_API_KEY is not set")

elevenlabs = ElevenLabs(api_key=ELEVENLABS_API_KEY)

def speak(answer):
    audio = elevenlabs.text_to_speech.convert(
        text=answer,
        voice_id="JBFqnCBsd6RMkjVDRZzb",
        model_id="eleven_multilingual_v2",
        output_format="mp3_44100_128",
    )

    play(audio)
    return

def speak_with_response_from_ai(command):
        if not GROQ_API_KEY:
            raise RuntimeError("GROQ_API_KEY is not set")
        client = OpenAI(
            api_key=GROQ_API_KEY,
            base_url="https://api.groq.com/openai/v1",
                )

        response = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[
                    {"role": "system", "content": """You are a helpful AI voice assistant, and your output must be understandable for the voice 
                    agent no special characters only voice ready output in human like tone, only brief short answers """},
                    {"role": "user", "content": command}
                    ]
                )
        ai_output= response.choices[0].message.content
        speak(ai_output)
        return

def execute_action_with_ai(tool, action, query):
    pass

def exa_search(query):
    if not exa:
        return "Search is unavailable because EXA_API_KEY is not configured."

    result = exa.search(
        query,
        num_results=2,
        type="auto",
        contents={
            "highlights": True,
        },
    )
    print(result)

    # Convert result to a plain text string so it can be used as prompt content.
    # (Your current code returned None, which later breaks the OpenAI call.)
    try:
        return str(result)
    except Exception:
        return "No search results returned."


if __name__ == "__main__":
    command = ""

    # Pick a specific microphone device index (you can tune this)
    MIC_DEVICE_INDEX = 5  # updated after mic_test (High Definition Audio Device)


    while True:
        try:
            with sr.Microphone(device_index=MIC_DEVICE_INDEX) as source:
                print("Say something!")
                speak("Hello which mode you want me to enable: 1 chat mode or 2 action mode")

                # Calibrate for background noise, then listen
                r.adjust_for_ambient_noise(source, duration=1)
                audio = r.listen(source, timeout=5, phrase_time_limit=5)

            try:
                command = r.recognize_google(audio)
                print("You said:", command)
            except sr.UnknownValueError:
                print("Google Speech Recognition could not understand audio. Try again.")
                continue
            except sr.RequestError as e:
                print(f"Could not request results from Google Speech Recognition service; {e}")
                continue

            if "chat" in command:
                speak("we're in chat mode now, tell me what you want me to do?")
                while True:
                    with sr.Microphone(device_index=MIC_DEVICE_INDEX) as source:
                        print("Say something!")
                        r.adjust_for_ambient_noise(source, duration=0.5)
                        audio = r.listen(source, timeout=5, phrase_time_limit=10)
                    try:
                        # Force Indian English if you're speaking English in India
                        command = r.recognize_google(audio, language="en-IN")
                        print("You said:", command)
                        speak_with_response_from_ai(command)

                    except sr.UnknownValueError:
                        print("Google Speech Recognition could not understand audio. Try again.")

                    except sr.RequestError as e:
                        print(f"Could not request results from Google Speech Recognition service; {e}")

            elif "action" in command:
                speak("we're in action mode now, tell me what you want me to do?")
                while True:
                    with sr.Microphone(device_index=MIC_DEVICE_INDEX) as source:
                        print("Say something!")
                        r.adjust_for_ambient_noise(source, duration=2)
                        audio = r.listen(source, timeout=5, phrase_time_limit=10)
                    try:
                        command = r.recognize_google(audio)
                        print("You said:", command)
                        speak("executing the said action")
                        if "search" in command.lower():
                            searched_output= exa_search(command)    
                            speak_with_response_from_ai(f"""Generate a brief points response of this search output 
                            {searched_output} for your context here is my given prompt {command}""")

                    except sr.UnknownValueError:
                        print("Google Speech Recognition could not understand audio. Try again.")
                    except sr.RequestError as e:
                        print(f"Could not request results from Google Speech Recognition service; {e}")
            else:
                speak("I couldn't understand. Please say chat or action.")

        except sr.WaitTimeoutError:
            speak("I didn't hear anything. Please try again.")

