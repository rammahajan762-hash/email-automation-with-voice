import smtplib 
from email.message import EmailMessage
import pyttsx3
import speech_recognition as sr

engine=pyttsx3.init()

def speak(text):
    print(text)
    engine.say(text)
    engine.runAndWait()

def listen():
    recognizer=sr.Recognizer()
    with sr. Microphone()as source:
        recognizer.adjust_for_ambient_noise(source)
        print("Listening...")
        try:
           audio=recognizer.listen(source)
           command=recognizer.recognize_google(audio)
           print(f"you said:{command}")
           return command.lower()
        except sr.UnknownValueError:
          speak("Network error please check your internet connection.")
          return" "
def send_email(receiver,subject,body):
    sender_email="your_email@gmail.com"          
    app_password="your_16_char_app_password"

    msg=EmailMessage()
    msg["From"]= sender_email
    msg["TO"]= receiver
    msg["subject"] = subject
    msg.set_content(body)

    try:
        with smtplib.SMTP_SSL("smtp.gmail.com",465)as server:
            server.login(sender_email,app_password)
            server.send_message(msg)
        speak("Email has been sent successfully!")
    except Exception as e:
        speak("Failed to send the email.")
        print(f"Error:{e}")

if  __name__=="__main__":
      contacts = {
        "rahul":"rahul.example@email.com",
        "office":"manager@company.com"
      }

      speak("Who do you want to send the email to?")
      name= listen()

      if name in contacts:
        receiver_email=contacts[name]

        speak("What is the subject of  the email?")
        email_subject=listen()

        speak("What should I write in the email?")
        email_body=listen()

        speak(f"sending email to {name}with subject{email_subject}.should I send it?say yes or no.")
        confirmation=listen()

        if "yes"in confirmation:
            send_email(receiver_email,email_subject,email_body)
        else:
         speak("Email cancalled.")
      else:
       speak(f"sorry,{name}is not in your contacts list.")