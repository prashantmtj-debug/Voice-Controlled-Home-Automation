
import tkinter as tk
import threading
import speech_recognition as sr
import pyttsx3

engine = pyttsx3.init()
engine.setProperty("rate",170)

light=False
fan=False

def speak(msg):
    engine.say(msg)
    engine.runAndWait()

def log(msg):
    history.insert(tk.END,msg+"\n")
    history.see(tk.END)

def update():
    status.config(text=f"Light: {'ON' if light else 'OFF'} | Fan: {'ON' if fan else 'OFF'}")

def process(cmd):
    global light,fan
    cmd=cmd.lower()
    if "light on" in cmd:
        light=True; log("Light ON"); speak("Light turned on")
    elif "light off" in cmd:
        light=False; log("Light OFF"); speak("Light turned off")
    elif "fan on" in cmd:
        fan=True; log("Fan ON"); speak("Fan turned on")
    elif "fan off" in cmd:
        fan=False; log("Fan OFF"); speak("Fan turned off")
    else:
        log("Unknown command: "+cmd); speak("Command not recognized")
    update()

def listen():
    r=sr.Recognizer()
    try:
        with sr.Microphone() as src:
            log("Listening...")
            r.adjust_for_ambient_noise(src,duration=0.5)
            audio=r.listen(src,timeout=5)
        cmd=r.recognize_google(audio)
        log("You: "+cmd)
        process(cmd)
    except Exception as e:
        log("Error: "+str(e))

root=tk.Tk()
root.title("Voice Controlled Home Automation")
root.geometry("500x450")

tk.Label(root,text="Voice Controlled Home Automation",font=("Arial",16,"bold")).pack(pady=10)
status=tk.Label(root,text="Light: OFF | Fan: OFF",font=("Arial",12))
status.pack()

tk.Button(root,text="Start Voice Command",command=lambda:threading.Thread(target=listen,daemon=True).start()).pack(pady=10)

history=tk.Text(root,height=15,width=55)
history.pack(padx=10,pady=10)

update()
root.mainloop()
