<<<<<<< HEAD
Voice-Controlled Browser

A Python-based voice-controlled browser automation tool that lets you navigate, scroll, search, and interact with your browser using voice commands. Built with AI-ready design for easy integration with future speech-to-text (STT) models.

Features

Wake/Sleep Control: Activate or pause listening with “start” / “stop listening”.

Browser Navigation: Open new tabs, switch tabs, close tabs, go back, go forward.

Scroll Control: Scroll up/down, go to top, bottom, or middle of the page.

Open Website: Navigate to any website by speaking its URL.

Search & Write Text: Type text or search queries in the browser.

Find Text: Locate specific text on the current page.

Audio Feedback: Uses text-to-speech (TTS) to confirm actions.

Safe Handling: Confirms dangerous actions like closing tabs or stopping the program.

Installation

Clone the repository:

git clone https://github.com/your-username/voice_browser.git
cd voice_browser


Create and activate a virtual environment:

python -m venv venv
.\venv\Scripts\activate  # Windows


Install dependencies:

pip install -r requirements.txt

Usage

Run the program:

python main.py


Speak commands:

Start listening: start

Stop listening: stop listening

Stop program: stop program

Open new tab: new tab

Go to website: go to example.com

Scroll: scroll down, scroll to top, scroll to bottom, scroll to middle

Find text: find text Python

Close tab: close tab

Switch tab: switch to tab 2

Dependencies

Python 3.10+

pyautogui

pyperclip

pygetwindow

pyttsx3

sounddevice

numpy

scipy

SpeechRecognition

Project Structure
voice_browser/
│
├── main.py          # Entry point
├── voice.py         # Voice recognition module
├── commands.py      # Command parsing
├── actions.py       # Browser actions
├── requirements.txt # Python dependencies
└── README.md        # Project documentation

Future Enhancements

Add multi-step commands and conditional actions.

Add form filling automation and advanced tab management.

Continuous learning from user commands for personalized shortcuts.
=======
Voice-Controlled Browser

A Python-based voice-controlled browser automation tool that lets you navigate, scroll, search, and interact with your browser using voice commands. Built with AI-ready design for easy integration with future speech-to-text (STT) models.

Features

Wake/Sleep Control: Activate or pause listening with “start” / “stop listening”.

Browser Navigation: Open new tabs, switch tabs, close tabs, go back, go forward.

Scroll Control: Scroll up/down, go to top, bottom, or middle of the page.

Open Website: Navigate to any website by speaking its URL.

Search & Write Text: Type text or search queries in the browser.

Find Text: Locate specific text on the current page.

Audio Feedback: Uses text-to-speech (TTS) to confirm actions.

Safe Handling: Confirms dangerous actions like closing tabs or stopping the program.

Installation

Clone the repository:

git clone https://github.com/gkrnitr2027/voice_browser.git
cd voice_browser


Create and activate a virtual environment:

python -m venv venv
.\venv\Scripts\activate  # Windows


Install dependencies:

pip install -r requirements.txt

Usage

Run the program:

python main.py


Speak commands:

Start listening: start

Stop listening: stop listening

Stop program: stop program

Open new tab: new tab

Go to website: go to example.com

Scroll: scroll down, scroll to top, scroll to bottom, scroll to middle

Find text: find text Python

Close tab: close tab

Switch tab: switch to tab 2

Dependencies

Python 3.10+

pyautogui

pyperclip

pygetwindow

pyttsx3

sounddevice

numpy

scipy

SpeechRecognition

Project Structure
voice_browser/
│
├── main.py          # Entry point
├── voice.py         # Voice recognition module
├── commands.py      # Command parsing
├── actions.py       # Browser actions
├── requirements.txt # Python dependencies
└── README.md        # Project documentation

Future Enhancements

Integrate AI STT models like Whisper or Vosk for better command recognition.

Add multi-step commands and conditional actions.

Add form filling automation and advanced tab management.

Continuous learning from user commands for personalized shortcuts.
>>>>>>> 8dcaeafbbf2f179dcff76816a0ac4f67af1b2352
