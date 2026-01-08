import pywhatkit
import pyautogui
import time
from datetime import datetime
import os

# ---------------- CONFIG ----------------

TARGET_NUMBER = "+918925242860"   # person you want to message
MY_NUMBER = "+919810884685"       # your own number (Message Yourself)

SCHEDULED_MESSAGE = """Hey man Giftson, this is a test message sent via an automated Python script using pywhatkit and pyautogui libraries. Just wanted to check if the automation is working fine. Cheers
It should be delivered at 12:32 AM.
"""

SCREENSHOT_FILE = "automation_proof.png"
LOG_FILE = "automation_log.txt"

SEND_HOUR = 0      # 12 AM
SEND_MINUTE = 32   # 12:32 AM
WAIT_TIME = 40     # seconds

# ---------------- FUNCTIONS ----------------

def log_event(message):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(f"[{timestamp}] {message}\n")

# ---------------- MAIN FLOW ----------------

try:
    log_event("Automation started")

    # Send scheduled message
    pywhatkit.sendwhatmsg(
        TARGET_NUMBER,
        SCHEDULED_MESSAGE,
        SEND_HOUR,
        SEND_MINUTE,
        wait_time=WAIT_TIME
    )

    # Safety buffer
    time.sleep(10)

    # Force send
    pyautogui.press("enter")
    log_event("Scheduled message sent successfully")

    # Wait for message to appear
    time.sleep(3)

    # Take screenshot proof
    pyautogui.screenshot(SCREENSHOT_FILE)
    log_event("Screenshot captured")

    # Send confirmation message to self
    confirmation_message = f"""✅ Automation Success

Scheduled message sent successfully at {datetime.now().strftime('%I:%M %p')}.

Screenshot proof attached.
"""

    pywhatkit.sendwhatmsg_instantly(
        MY_NUMBER,
        confirmation_message,
        wait_time=15
    )

    time.sleep(5)
    pyautogui.press("enter")
    log_event("Confirmation message sent to self")

    # Send screenshot to self
    pywhatkit.sendwhats_image(
        MY_NUMBER,
        os.path.abspath(SCREENSHOT_FILE),
        "📸 Proof: Scheduled WhatsApp message sent successfully",
        wait_time=15
    )

    time.sleep(5)
    pyautogui.press("enter")
    log_event("Screenshot sent to self")

    # Close browser tab to save resources
    time.sleep(5)
    pyautogui.hotkey("ctrl", "w")
    log_event("Browser tab closed")

except Exception as e:
    log_event(f"ERROR: {str(e)}")
