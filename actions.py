<<<<<<< HEAD
import pyautogui
import pyperclip
import pygetwindow as gw
import time
from voice import listen_to_voice
import pyttsx3

# Initialize TTS
engine = pyttsx3.init()
def speak(text):
    engine.say(text)
    engine.runAndWait()

pyautogui.FAILSAFE = True

# ---------------- FOCUS CHROME ----------------
def focus_chrome():
    windows = gw.getWindowsWithTitle("Chrome")
    if not windows:
        print("Chrome not found.")
        speak("Chrome not found")
        return False
    win = windows[0]
    if not win.isActive:
        win.activate()
        time.sleep(0.3)
    return True

# ---------------- PERFORM ACTION ----------------
def perform_action(cmd):
    action = cmd["action"]
    value = cmd.get("value")

    if action == "UNKNOWN":
        print(f"Unknown command: {value}")
        speak("Unknown command")
        return

    if not focus_chrome():
        return

    # ---- NEW TAB ----
    if action == "NEW_TAB":
        pyautogui.hotkey("ctrl", "t")
        print("Opened new tab")
        speak("Opened new tab")

    # ---- OPEN WEBSITE ----
    elif action == "GO_WEBSITE":
        pyautogui.hotkey("ctrl", "l")
        pyperclip.copy(value)
        pyautogui.hotkey("ctrl", "v")
        pyautogui.press("enter")
        print(f"Navigating to {value}")
        speak(f"Navigating to {value}")
        time.sleep(1)

    # ---- SCROLL FIXED ----
    elif action == "SCROLL_TOP":
        pyautogui.press("home")
        print("Scrolled to top")

    elif action == "SCROLL_BOTTOM":
        pyautogui.press("end")
        print("Scrolled to bottom")

    elif action == "SCROLL_DOWN":
        pyautogui.press("pagedown")
        print("Scrolled down")

    elif action == "SCROLL_UP":
        pyautogui.press("pageup")
        print("Scrolled up")


    # ---- CONTINUOUS SCROLL ----
    elif action == "SCROLL_CONTINUOUS":
        print(f"Continuous scrolling {cmd['direction']}... say 'stop' to end")
        speak(f"Continuous scrolling {cmd['direction']}")
        while True:
            scroll_value = -300 if cmd["direction"] == "down" else 300
            pyautogui.scroll(scroll_value)
            time.sleep(0.3)
            text = listen_to_voice(timeout=2)
            if text and "stop" in text:
                print("Continuous scroll stopped")
                speak("Continuous scroll stopped")
                break

    # ---- BACK / FORWARD ----
    elif action == "BACK":
        pyautogui.hotkey("alt", "left")
        print("Going back")
        speak("Going back")
    elif action == "FORWARD":
        pyautogui.hotkey("alt", "right")
        print("Going forward")
        speak("Going forward")

    # ---- CLOSE TAB ----
    elif action == "CLOSE_TAB":
        pyautogui.hotkey("ctrl", "w")
        print("Closed tab")
        speak("Closed tab")

    # ---- SWITCH TAB ----
    elif action == "SWITCH_TAB":
        if 1 <= value <= 9:
            pyautogui.hotkey("ctrl", str(value))
            print(f"Switched to tab {value}")
            speak(f"Switched to tab {value}")

    # ---- WRITE TEXT ----
    elif action == "WRITE_TEXT":
        pyperclip.copy(value)
        pyautogui.hotkey("ctrl", "v")
        pyautogui.press("enter")
        print(f"Wrote: {value}")
        speak(f"Wrote {value}")

    # ---- FIND TEXT ----
    elif action == "FIND_TEXT":
        pyautogui.hotkey("ctrl", "f")
        time.sleep(0.3)
        pyperclip.copy(value)
        pyautogui.hotkey("ctrl", "v")
        print(f"Finding text: {value}")
        speak(f"Finding {value} on page")
=======
import pyautogui
import pyperclip
import pygetwindow as gw
import time
from voice import listen_to_voice
import pyttsx3

# Initialize TTS
engine = pyttsx3.init()
def speak(text):
    engine.say(text)
    engine.runAndWait()

pyautogui.FAILSAFE = True

# ---------------- FOCUS CHROME ----------------
def focus_chrome():
    windows = gw.getWindowsWithTitle("Chrome")
    if not windows:
        print("Chrome not found.")
        speak("Chrome not found")
        return False
    win = windows[0]
    if not win.isActive:
        win.activate()
        time.sleep(0.3)
    return True

# ---------------- PERFORM ACTION ----------------
def perform_action(cmd):
    action = cmd["action"]
    value = cmd.get("value")

    if action == "UNKNOWN":
        print(f"Unknown command: {value}")
        speak("Unknown command")
        return

    if not focus_chrome():
        return

    # ---- NEW TAB ----
    if action == "NEW_TAB":
        pyautogui.hotkey("ctrl", "t")
        print("Opened new tab")
        speak("Opened new tab")

    # ---- OPEN WEBSITE ----
    elif action == "GO_WEBSITE":
        pyautogui.hotkey("ctrl", "l")
        pyperclip.copy(value)
        pyautogui.hotkey("ctrl", "v")
        pyautogui.press("enter")
        print(f"Navigating to {value}")
        speak(f"Navigating to {value}")
        time.sleep(1)

    # ---- SCROLL FIXED ----
    elif action == "SCROLL_TOP":
        pyautogui.press("home")
        print("Scrolled to top")

    elif action == "SCROLL_BOTTOM":
        pyautogui.press("end")
        print("Scrolled to bottom")

    elif action == "SCROLL_DOWN":
        pyautogui.press("pagedown")
        print("Scrolled down")

    elif action == "SCROLL_UP":
        pyautogui.press("pageup")
        print("Scrolled up")


    # ---- CONTINUOUS SCROLL ----
    elif action == "SCROLL_CONTINUOUS":
        print(f"Continuous scrolling {cmd['direction']}... say 'stop' to end")
        speak(f"Continuous scrolling {cmd['direction']}")
        while True:
            scroll_value = -300 if cmd["direction"] == "down" else 300
            pyautogui.scroll(scroll_value)
            time.sleep(0.3)
            text = listen_to_voice(timeout=2)
            if text and "stop" in text:
                print("Continuous scroll stopped")
                speak("Continuous scroll stopped")
                break

    # ---- BACK / FORWARD ----
    elif action == "BACK":
        pyautogui.hotkey("alt", "left")
        print("Going back")
        speak("Going back")
    elif action == "FORWARD":
        pyautogui.hotkey("alt", "right")
        print("Going forward")
        speak("Going forward")

    # ---- CLOSE TAB ----
    elif action == "CLOSE_TAB":
        pyautogui.hotkey("ctrl", "w")
        print("Closed tab")
        speak("Closed tab")

    # ---- SWITCH TAB ----
    elif action == "SWITCH_TAB":
        if 1 <= value <= 9:
            pyautogui.hotkey("ctrl", str(value))
            print(f"Switched to tab {value}")
            speak(f"Switched to tab {value}")

    # ---- WRITE TEXT ----
    elif action == "WRITE_TEXT":
        pyperclip.copy(value)
        pyautogui.hotkey("ctrl", "v")
        pyautogui.press("enter")
        print(f"Wrote: {value}")
        speak(f"Wrote {value}")

    # ---- FIND TEXT ----
    elif action == "FIND_TEXT":
        pyautogui.hotkey("ctrl", "f")
        time.sleep(0.3)
        pyperclip.copy(value)
        pyautogui.hotkey("ctrl", "v")
        print(f"Finding text: {value}")
        speak(f"Finding {value} on page")
>>>>>>> 8dcaeafbbf2f179dcff76816a0ac4f67af1b2352
