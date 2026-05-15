<<<<<<< HEAD
import sounddevice as sd
import speech_recognition as sr

recognizer = sr.Recognizer()

def listen_to_voice(duration=3):
    samplerate = 16000
    print("Listening...")

    try:
        audio = sd.rec(
            int(duration * samplerate),
            samplerate=samplerate,
            channels=1,
            dtype="int16"
        )
        sd.wait()

        audio_bytes = audio.tobytes()
        audio_data = sr.AudioData(audio_bytes, samplerate, 2)

        text = recognizer.recognize_google(audio_data)
        print("You said:", text)
        return text.lower()

    except sr.UnknownValueError:
        return ""

    except sr.RequestError:
        print("Internet connection error")
        return ""

    except Exception as e:
        print("Error:", e)
        return ""
=======
import sounddevice as sd
import speech_recognition as sr

recognizer = sr.Recognizer()

def listen_to_voice(duration=3):
    samplerate = 16000
    print("Listening...")

    try:
        audio = sd.rec(
            int(duration * samplerate),
            samplerate=samplerate,
            channels=1,
            dtype="int16"
        )
        sd.wait()

        audio_bytes = audio.tobytes()
        audio_data = sr.AudioData(audio_bytes, samplerate, 2)

        text = recognizer.recognize_google(audio_data)
        print("You said:", text)
        return text.lower()

    except sr.UnknownValueError:
        return ""

    except sr.RequestError:
        print("Internet connection error")
        return ""

    except Exception as e:
        print("Error:", e)
        return ""
>>>>>>> 8dcaeafbbf2f179dcff76816a0ac4f67af1b2352
