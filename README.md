⏰ Python Alarm Clock

A simple and user-friendly Alarm Clock application built using Python Tkinter.
It displays the current time, allows users to set an alarm, and plays a beep sound when the alarm time is reached.

📌 Features

🕒 Real-time digital clock

⏱️ Set alarm using dropdown menus (Hour & Minute)

❌ Cancel alarm anytime

🔊 Alarm sound using winsound (Windows-only)

⚡ Non-blocking alarm sound using threading

🧭 Clean and simple Tkinter GUI

📂 Project Structure
alarm_clock/
│── alarm_clock.py     # Main application code
│── README.md          # Documentation

🛠️ Requirements
Python Version

Python 3.x

Libraries Used

All libraries are included in Python except one (Windows only):

Library	Purpose	Built-in?
tkinter	GUI toolkit	✔️ Yes
time	Time handling	✔️ Yes
winsound	Alarm sound	✔️ Yes (Windows only)
threading	Non-blocking alarm sound	✔️ Yes
▶️ How to Run
Step 1: Download or clone the project
git clone <your-repo-url>

Step 2: Navigate to the project folder
cd alarm_clock

Step 3: Run the Python file
python alarm_clock.py


The GUI window will open and display the current time.

🧑‍💻 How It Works
1. Real-Time Clock Update

The clock updates every second using:

self.root.after(1000, self.update_clock)

2. Setting the Alarm

The user selects:

Hour (00–23)

Minute (00–59)

Then the app validates and stores the alarm time.

3. Triggering the Alarm

When system time matches the alarm time:

A popup message appears

A beep sound plays 5 times

Alarm status resets

4. Non-Freezing Alarm Sound

threading.Thread ensures GUI remains responsive.

🖼️ GUI Layout

Large digital clock at top

Alarm status text

Dropdown menus for hour & minute

Buttons: Set Alarm, Cancel Alarm

⚠️ Notes

winsound.Beep() works only on Windows.
For macOS/Linux, you must replace with another audio library (like playsound).

📜 License

This project is open-source. Feel free to modify and use it in your applications.

🙌 Acknowledgment

Thanks for using this Python Alarm Clock project!
