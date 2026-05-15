import speech_recognition as sr

def voice_to_text():
    r = sr.Recognizer()

    try:
        with sr.Microphone() as source:
            print("Speak now...")
            audio = r.listen(source)

        text = r.recognize_google(audio)
        return text.lower()

    except sr.UnknownValueError:
        print("Could not understand audio")
        return "could not understand"

    except sr.RequestError:
        print("API error")
        return "api error"

    except Exception as e:
        print("Mic Error:", str(e))
        return str(e)