# voice input
import speech_recognition as sr

# voice output
import pyttsx3

# online voice (optional)
from gtts import gTTS

# AI brain
from openai import OpenAI

# automation
import os
import webbrowser
import pyautogui

# internet check
import requests

# utilities
import datetime
import time
import json

# GUI (optional)
import tkinter as tk


from voice.speech_to_text import listen
from voice.text_to_speech import speak

from brain.offline_brain import run_offline_command
from brain.online_brain import ask_ai

from utils.internet_check import is_internet_available


speak("Hi Sourav, kemon achoo")
speak("ki korchoo")


while True:

    text = listen()

    if text == "":
        continue

    command_found = run_offline_command(text, speak)

    if not command_found:

        if is_internet_available():

            reply = ask_ai(text)

            speak(reply)

        else:

            speak("No internet connection")