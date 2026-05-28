# GUI-CHAT-APP:
# Simple GUI Chat Application

This project is a multi-client instant messaging application developed using Python's native `socket` and `threading` libraries. The Graphical User Interface (GUI) is built using the `tkinter` framework.



[Image of Client-Server Architecture Diagram]


## Features
* **Multi-Client Support:** Multiple users can connect to the server simultaneously and chat in real-time.
* **Graphical User Interface (GUI):** A clean, responsive chat environment built with `tkinter` and `scrolledtext`.
* **Thread-Safe Architecture:** Utilizes `threading.Lock()` and `win.after()` mechanisms to prevent data race conditions and GUI freezing.
* **Quick Send Shortcut:** Users can press the `Enter` key inside the message input box to send messages quickly.

## Requirements
This project uses only Python's standard built-in libraries. No external package installation (`pip`) is required.
* Python 3.x

## How to Run

Follow these steps to launch the application and start chatting:

### Step 1: Start the Server
First, run the central server script from your terminal. This initializes the chat network and opens port 9090 for incoming connections.
```bash
python server.py
Step 2: Start the Client(s)
Next, open a new terminal window (or use another computer/instance) and run the client script to join the chatroom:

Bash
python client.py
Step 3: Choose a Nickname
As soon as you run client.py, a pop-up window titled "Nickname" will appear on your screen.

Type your preferred chat name into the prompt field and click OK.

If you cancel or leave it empty, the application will automatically assign you the name "Anonymous".
