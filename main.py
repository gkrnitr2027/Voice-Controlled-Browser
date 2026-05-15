from voice import listen_to_voice
from commands import parse_command
from actions import perform_action
import time

DANGEROUS_ACTIONS = ["STOP", "CLOSE_TAB", "GO_WEBSITE"]
listening_active = False

print("Voice-controlled browser started.")
print("Say 'start' to activate commands, 'stop program' to exit.")
time.sleep(1)

while True:
    # Always listen for wake / stop words
    text = listen_to_voice()

    if not text:
        continue

    command = parse_command(text)
    action = command.get("action")

    # -------- PROGRAM STOP --------
    if action == "STOP_PROGRAM":
        print("Program terminated.")
        break

    # -------- WAKE MODE --------
    if action == "START_LISTENING":
        if not listening_active:
            listening_active = True
            print("Listening activated.")
        continue

    # -------- SLEEP MODE --------
    if action == "STOP_LISTENING":
        if listening_active:
            listening_active = False
            print("Listening paused. Say 'start' to activate.")
        continue

    # -------- IGNORE WHEN SLEEPING --------
    if not listening_active:
        print("Sleeping... waiting for 'start'")
        continue

    # -------- EXECUTE COMMAND --------
    perform_action(command)

    # ---- Confirm dangerous actions ----
    if action in DANGEROUS_ACTIONS:
        print(f"Confirm {action}? Say yes or no.")
        confirm = listen_to_voice(duration=4)
        if not (confirm and "yes" in confirm):
            print("Action cancelled.")
            continue

    # ---- Execute command ----
    perform_action(command)

    time.sleep(0.3)

from voice import listen_to_voice
from commands import parse_command
from actions import perform_action
import time

DANGEROUS_ACTIONS = ["STOP", "CLOSE_TAB", "GO_WEBSITE"]
listening_active = False

print("Voice-controlled browser started.")
print("Say 'start' to activate commands, 'stop program' to exit.")
time.sleep(1)

while True:
    # Always listen for wake / stop words
    text = listen_to_voice()

    if not text:
        continue

    command = parse_command(text)
    action = command.get("action")

    # -------- PROGRAM STOP --------
    if action == "STOP_PROGRAM":
        print("Program terminated.")
        break

    # -------- WAKE MODE --------
    if action == "START_LISTENING":
        if not listening_active:
            listening_active = True
            print("Listening activated.")
        continue

    # -------- SLEEP MODE --------
    if action == "STOP_LISTENING":
        if listening_active:
            listening_active = False
            print("Listening paused. Say 'start' to activate.")
        continue

    # -------- IGNORE WHEN SLEEPING --------
    if not listening_active:
        print("Sleeping... waiting for 'start'")
        continue

    # -------- EXECUTE COMMAND --------
    perform_action(command)

    # ---- Confirm dangerous actions ----
    if action in DANGEROUS_ACTIONS:
        print(f"Confirm {action}? Say yes or no.")
        confirm = listen_to_voice(timeout=4)
        if not (confirm and "yes" in confirm):
            print("Action cancelled.")
            continue

    # ---- Execute command ----
    perform_action(command)

    time.sleep(0.3)
