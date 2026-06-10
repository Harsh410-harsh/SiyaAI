#  SiyaAI - Your Personal Voice Assistant

SiyaAI is a Python-based AI voice assistant that listens to your voice, understands your commands, and responds back with speech. It is powered by **Groq AI (LLaMA 3.3 70B)** and works on Windows systems.



# Features

*  Voice input using your microphone
*  Voice output using text-to-speech
*  AI-powered chat using Groq (LLaMA 3.3 70B)
*  Open websites by voice commands
  * YouTube
  * Google
  * Wikipedia
*  Tell current time on request
*  Save AI responses to text files
*  Reset conversation memory anytime



#  Project Structure

SiyaAI/
├── main.py              # Main program - run this to start SiyaAI
├── openaitest.py        # Test your API connection
├── config.py            # Your API key goes here (not on GitHub)
├── config.example.py    # Template for config.py
├── requirements.txt     # All required packages
└── .gitignore           # Keeps your API key safe


#  Setup Guide

## Step 1 — Clone the Project

bash
git clone https://github.com/Harsh410-harsh/SiyaAI.git
cd SiyaAI


## Step 2 — Create Virtual Environment

*(Python 3.11 Recommended)*

bash
py -3.11 -m venv venv
venv\Scripts\activate


## Step 3 — Install Dependencies

```bash
pip install -r requirements.txt
```

## Step 4 — Add Your API Key

### Copy `config.example.py` and rename it to `config.py`

Get your free Groq API key from:

https://console.groq.com/keys

Paste your key inside `config.py`:

python
apikey = "gsk_xxxxxxxxxxxxxxxxxxxx"


## Step 5 — Test API Connection

```bash
python openaitest.py
```

You should see:

bash
✅ SiyaAI connected successfully!


# Step 6 — Run SiyaAI

bash
python main.py



#  Voice Commands

| Say This                         | What Happens                 |
| -------------------------------- | ---------------------------- |
| Open YouTube                     | Opens YouTube in browser     |
| Open Google                      | Opens Google in browser      |
| Open Wikipedia                   | Opens Wikipedia in browser   |
| What is the time                 | SiyaAI tells current time    |
| Using artificial intelligence... | Saves AI response to a file  |
| Reset chat                       | Clears conversation memory   |
| Siya Quit                        | Closes SiyaAI                |
| Anything else                    | SiyaAI chats back with voice |

---

#  Requirements

* Python 3.11
* Groq API Key
  https://console.groq.com
* Microphone
* Windows OS

---

#  Security Note

 Never share your `config.py` file or upload it to GitHub.

Your `.gitignore` file already protects it automatically.

---

# Built With

* **Groq API** — Free AI backend
* **LLaMA 3.3 70B** — AI model
* **SpeechRecognition** — Voice input
* **pyttsx3** — Voice output
* **PyAudio** — Microphone access

---

# Author

**Harsh Prajapat**

GitHub:
https://github.com/Harsh410-harsh


# License

This project is open source and free to use.
