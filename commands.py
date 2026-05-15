<<<<<<< HEAD
import re

def parse_command(text):

    text = text.lower().strip()
    text = text.replace(" dot ", ".")
    text = re.sub(r"[^\w\s\.]", "", text)

    # ---- WAKE / SLEEP ----
    if text == "start":
        return {"action": "START_LISTENING"}

    if text in ["stop listening", "sleep"]:
        return {"action": "STOP_LISTENING"}

    if text in ["stop program", "exit program", "quit program"]:
        return {"action": "STOP_PROGRAM"}

    # ---- New Tab ----
    if any(x in text for x in ["new tab", "open new tab", "open a new tab"]):
        return {"action": "NEW_TAB", "value": None}

    # ---- Scroll fixed ----
    # ---- Absolute scroll ----
    if re.search(r"scroll\s+(to\s+)?top", text):
        return {"action": "SCROLL_TOP"}

    if re.search(r"scroll\s+(to\s+)?bottom", text):
        return {"action": "SCROLL_BOTTOM"}

    # ---- Relative scroll ----
    if re.search(r"scroll\s+down", text):
        return {"action": "SCROLL_DOWN"}

    if re.search(r"scroll\s+up", text):
        return {"action": "SCROLL_UP"}

    # ---- Continuous scroll ----
    if "scroll continuously" in text or "scroll until stop" in text:
        direction = "down" if "down" in text else "up"
        return {"action": "SCROLL_CONTINUOUS", "direction": direction}

    # ---- Navigation ----
    if any(x in text for x in ["go back", "back", "previous page", "previous"]):
        return {"action": "BACK", "value": None}
    if any(x in text for x in ["go forward", "forward", "next page"]):
        return {"action": "FORWARD", "value": None}

    # ---- Close tab ----
    if any(x in text for x in ["close tab", "close this tab", "exit tab"]):
        return {"action": "CLOSE_TAB", "value": None}

    # ---- Switch tab ----
    match = re.search(r"(switch tab|tab number|go to tab)\s*(\d+)", text)
    if match:
        return {"action": "SWITCH_TAB", "value": int(match.group(2))}

    # ---- Write / Search text ----
    match = re.search(r"(write|type|search for|enter text)\s+(.+)", text)
    if match:
        return {"action": "WRITE_TEXT", "value": match.group(2)}

    # ---- Open website ----
    match = re.search(r"(go to|open)\s+(.+\.(com|org|net|in|edu|gov|io|tech))", text)
    if match:
        url = match.group(2)
        if not url.startswith("http"):
            url = "https://" + url
        return {"action": "GO_WEBSITE", "value": url}

    # ---- Find text on page ----
    match = re.search(r"(find|search text|find text)\s+(.+)", text)
    if match:
        return {"action": "FIND_TEXT", "value": match.group(2)}

    # ---- Fallback ----
    return {"action": "UNKNOWN", "value": text}
=======
import re

def parse_command(text):

    text = text.lower().strip()
    text = text.replace(" dot ", ".")
    text = re.sub(r"[^\w\s\.]", "", text)

    # ---- WAKE / SLEEP ----
    if text == "start":
        return {"action": "START_LISTENING"}

    if text in ["stop listening", "sleep"]:
        return {"action": "STOP_LISTENING"}

    if text in ["stop program", "exit program", "quit program"]:
        return {"action": "STOP_PROGRAM"}

    # ---- New Tab ----
    if any(x in text for x in ["new tab", "open new tab", "open a new tab"]):
        return {"action": "NEW_TAB", "value": None}

    # ---- Scroll fixed ----
    # ---- Absolute scroll ----
    if re.search(r"scroll\s+(to\s+)?top", text):
        return {"action": "SCROLL_TOP"}

    if re.search(r"scroll\s+(to\s+)?bottom", text):
        return {"action": "SCROLL_BOTTOM"}

    # ---- Relative scroll ----
    if re.search(r"scroll\s+down", text):
        return {"action": "SCROLL_DOWN"}

    if re.search(r"scroll\s+up", text):
        return {"action": "SCROLL_UP"}

    # ---- Continuous scroll ----
    if "scroll continuously" in text or "scroll until stop" in text:
        direction = "down" if "down" in text else "up"
        return {"action": "SCROLL_CONTINUOUS", "direction": direction}

    # ---- Navigation ----
    if any(x in text for x in ["go back", "back", "previous page", "previous"]):
        return {"action": "BACK", "value": None}
    if any(x in text for x in ["go forward", "forward", "next page"]):
        return {"action": "FORWARD", "value": None}

    # ---- Close tab ----
    if any(x in text for x in ["close tab", "close this tab", "exit tab"]):
        return {"action": "CLOSE_TAB", "value": None}

    # ---- Switch tab ----
    match = re.search(r"(switch tab|tab number|go to tab)\s*(\d+)", text)
    if match:
        return {"action": "SWITCH_TAB", "value": int(match.group(2))}

    # ---- Write / Search text ----
    match = re.search(r"(write|type|search for|enter text)\s+(.+)", text)
    if match:
        return {"action": "WRITE_TEXT", "value": match.group(2)}

    # ---- Open website ----
    match = re.search(r"(go to|open)\s+(.+\.(com|org|net|in|edu|gov|io|tech))", text)
    if match:
        url = match.group(2)
        if not url.startswith("http"):
            url = "https://" + url
        return {"action": "GO_WEBSITE", "value": url}

    # ---- Find text on page ----
    match = re.search(r"(find|search text|find text)\s+(.+)", text)
    if match:
        return {"action": "FIND_TEXT", "value": match.group(2)}

    # ---- Fallback ----
    return {"action": "UNKNOWN", "value": text}
>>>>>>> 8dcaeafbbf2f179dcff76816a0ac4f67af1b2352
