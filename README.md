# ⌨️ Task 04: Simple Keylogger
**Internship Path:** Prodigy InfoTech - Cybersecurity

## 📝 Overview
This project is a basic keylogger developed in Python. It monitors keyboard events and logs them into a local text file with timestamps. This tool is designed to demonstrate how background processes can intercept user input.

## ⚠️ Ethical Disclaimer
This tool is for **educational purposes only**. Unauthorized use of keyloggers to monitor users without their explicit consent is illegal and unethical. As a cybersecurity student, I developed this to understand the mechanics of input logging and defensive mitigation.

## 🛠️ Features
- **Real-time Logging**: Captures every keystroke in the background.
- **Timestamping**: Every event is recorded with the exact date and time.
- **Special Key Handling**: Correctly identifies keys like `Space`, `Enter`, and `Shift`.
- **Safe Exit**: Stop the program anytime by pressing the `Esc` key.

## 🚀 How to Run
1. Install the required library:
   ```bash
   pip install pynput