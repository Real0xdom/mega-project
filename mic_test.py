import speech_recognition as sr

r = sr.Recognizer()

try:
    mic_names = sr.Microphone.list_microphone_names()
    print("Available microphones:")
    for i, name in enumerate(mic_names):
        print(f"  {i}: {name}")

    # Use a specific device index (edit this after checking the printed list)
    MIC_DEVICE_INDEX = 5


    with sr.Microphone(device_index=MIC_DEVICE_INDEX) as source:
        print("Microphone() initialized successfully (device_index=", MIC_DEVICE_INDEX, ")", sep="")
        r.adjust_for_ambient_noise(source, duration=1)
        print("Listening... (speak now)")
        # Make debugging easier: give more time to start speaking
        audio = r.listen(source, timeout=15, phrase_time_limit=7)


    print("Captured audio successfully.")

    # Optional: attempt immediate transcription (may still fail if language/noise mismatch)
    try:
        text = r.recognize_google(audio)
        print("Google transcript:", text)
    except sr.UnknownValueError:
        print("Google could not understand the captured audio (UnknownValueError).")
    except sr.RequestError as e:
        print("Google request failed:", e)

except Exception as e:
    print("Microphone test failed:", repr(e))

