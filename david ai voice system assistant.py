import pyttsx3  # type: ignore
import datetime
import speech_recognition as sr  # type: ignore
import wikipedia
import webbrowser
import os
import random
import threading 
import sys 
import smtplib  
from email.message import EmailMessage 

engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id) 

def speak(audio):
    engine.say(audio)
    engine.runAndWait()

def wishMe():
    hour = int(datetime.datetime.now().hour)
    if hour >= 0 and hour < 12:
        speak("Good morning!")
        speak("Hello, I am the assistant of your system. How may I help you?")

    elif hour >= 12 and hour < 18:
        speak("Good afternoon!")
        speak("Hello, I am the assistant of your system. How may I help you?")

    else:
        speak("Good evening!")
        speak("Hello, I am the assistant of your system. How may I help you?")


def listen():  
    
    r = sr.Recognizer()
    mic = sr.Microphone()
    with mic as source:
        print("Listening...")
        r.pause_threshold = 0.6  
        r.adjust_for_ambient_noise(source)  
        audio = r.listen(source)

    try:  
        print("Recognizing...")
        query = r.recognize_google(audio, language='en-in')
        print(f"User said: {query}")

    except Exception as ex:
        print("Say that again please...")
        return "None"
    return query


def stop_after_timeout():
    print("No command received in 15 seconds. Exiting...")
    speak("No command received in 15 seconds. Goodbye!")
    sys.exit()


def reset_timer(timer):
    if timer.is_alive():
        timer.cancel()


def send_email(to, subject, body):
    try:
  
        sender_email = "ashutoshmalewar1@gmail.com"  
        sender_password = "#Cm1#Cm1" 
        
        msg = EmailMessage()
        msg.set_content(body)
        msg['Subject'] = subject
        msg['From'] = sender_email
        msg['To'] = to

        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
            smtp.login(sender_email, sender_password)
            smtp.send_message(msg)

        speak("Email has been sent successfully.")

    except Exception as e:
        print(e)
        speak("Sorry, I am not able to send the email at the moment.")


def get_email_details():
    speak("Who do you want to send the email to?")
    to = listen().lower()
    
    speak("What is the subject of the email?")
    subject = listen().lower()
    
    speak("What should I say in the email?")
    body = listen().lower()
    
    return to, subject, body

if __name__ == "__main__":
    wishMe()


    timeout_timer = threading.Timer(15.0, stop_after_timeout)

    while True:
  
        timeout_timer.start()

       
        query = listen().lower()

        
        reset_timer(timeout_timer)

     
        if query == "None":
            timeout_timer = threading.Timer(15.0, stop_after_timeout)
            continue

    
        if 'wikipedia' in query:
            speak('Searching Wikipedia...')
            query = query.replace("wikipedia", "")
            results = wikipedia.summary(query, sentences=4)
            speak("According to Wikipedia")
            print(results)
            speak(results)

        elif 'how r u' in query:
            speak('I am good!')

        elif 'what is your name' in query:
            speak('I am an assistant of Ashutosh and Aryan system.')

        elif 'open youtube' in query:
            speak('ok , opening youtube')
            webbrowser.open("youtube.com")

        elif 'open google' in query:
            speak('ok , opening google')
            webbrowser.open("google.com")

        elif 'open overleaf' in query:
            speak('ok , opening overleaf')
            webbrowser.open("overleaf.com")

        elif 'open facebook' in query:
            speak('ok , opening facebook')
            webbrowser.open("facebook.com")

        elif 'open my whatsapp' in query:
            speak('ok , opening whatsapp')
            webbrowser.open("https://web.whatsapp.com/")

        elif 'play music' in query:
            speak('ok , playing music')
            music_dir = r"C:\Users\ashut\Music" 
            songs = os.listdir(music_dir)
            s = random.randint(0, len(songs) - 1)
            os.startfile(os.path.join(music_dir, songs[s]))

        elif 'search google for' in query:
            speak('ok , searching')
            
            search_query = query.replace("search google for", "").strip()
            if search_query:
                speak(f"Searching Google for {search_query}")
              
                webbrowser.open(f"https://www.google.com/search?q={search_query}")
            else:
                speak("I didn't catch that, please say what you want to search for.")

        elif 'send email' in query:
            speak('ok, sending email')
            to, subject, body = get_email_details()
         
            email_recipients = {
                "ashutosh": "ashutosh_malewar088@gmail.com",
                "john": "john_doe@example.com",
                "mary": "mary_jane@example.com"
            }

            if to in email_recipients:
                send_email(email_recipients[to], subject, body)
            else:
                speak(f"I don't have the email address for {to}. Please try again.")

        timeout_timer = threading.Timer(15.0, stop_after_timeout)
