import speech_recognition as SR
def transcripcion():

    mic = SR.Microphone()
    recoc = SR.Recognizer()

    with mic as audioFile:
        recoc.adjust_for_ambient_noise(audioFile)
        audio = recoc.listen(audioFile)

        
        try:
            text = recoc.recognize_google(audio, language = "en-EN")

        except SR.UnknownValueError:
            text = "Error"

        except SR.RequestError:
            text = "Error de conexion"
    return(text)
