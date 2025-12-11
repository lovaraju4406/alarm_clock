import tkinter as tk
from tkinter import messagebox
import time
import winsound
import threading

class AlarmClock:
    def __init__(self, root):
        self.root = root
        self.root.title("Python Alarm Clock")
        self.root.geometry("400x300")
        self.root.resizable(False, False)
        
        # Alarm variables
        self.alarm_time = None
        self.alarm_active = False
        
        # Create GUI elements
        self.create_widgets()
        
        # Start clock update
        self.update_clock()
    
    def create_widgets(self):
        # Clock display
        self.clock_label = tk.Label(self.root, font=('Helvetica', 48), fg='blue')
        self.clock_label.pack(pady=20)
        
        # Alarm time display
        self.alarm_label = tk.Label(self.root, font=('Helvetica', 14))
        self.alarm_label.pack()
        
        # Time entry frame
        time_frame = tk.Frame(self.root)
        time_frame.pack(pady=10)
        
        # Hour dropdown
        tk.Label(time_frame, text="Hour:").pack(side=tk.LEFT)
        self.hour_var = tk.StringVar(value="00")
        hour_menu = tk.OptionMenu(time_frame, self.hour_var, *[f"{i:02d}" for i in range(24)])
        hour_menu.pack(side=tk.LEFT, padx=5)
        
        # Minute dropdown
        tk.Label(time_frame, text="Minute:").pack(side=tk.LEFT)
        self.minute_var = tk.StringVar(value="00")
        minute_menu = tk.OptionMenu(time_frame, self.minute_var, *[f"{i:02d}" for i in range(60)])
        minute_menu.pack(side=tk.LEFT, padx=5)
        
        # Buttons frame
        button_frame = tk.Frame(self.root)
        button_frame.pack(pady=20)
        
        # Set Alarm button
        set_button = tk.Button(button_frame, text="Set Alarm", command=self.set_alarm)
        set_button.pack(side=tk.LEFT, padx=10)
        
        # Cancel Alarm button
        cancel_button = tk.Button(button_frame, text="Cancel Alarm", command=self.cancel_alarm)
        cancel_button.pack(side=tk.LEFT, padx=10)
    
    def update_clock(self):
        current_time = time.strftime("%H:%M:%S")
        self.clock_label.config(text=current_time)
        
        # Check if alarm should trigger
        if self.alarm_active and self.alarm_time == current_time[:5]:
            self.trigger_alarm()
        
        # Update every second
        self.root.after(1000, self.update_clock)
    
    def set_alarm(self):
        alarm_time = f"{self.hour_var.get()}:{self.minute_var.get()}"
        
        # Validate time
        try:
            time.strptime(alarm_time, "%H:%M")
            self.alarm_time = alarm_time
            self.alarm_active = True
            self.alarm_label.config(text=f"Alarm set for: {alarm_time}", fg="green")
        except ValueError:
            messagebox.showerror("Error", "Invalid time format!")
    
    def cancel_alarm(self):
        self.alarm_active = False
        self.alarm_label.config(text="No alarm set", fg="black")
    
    def trigger_alarm(self):
        self.alarm_active = False
        
        # Show alarm message
        messagebox.showinfo("Alarm", "Time's up! Wake up!")
        
        # Play sound in a separate thread to avoid freezing GUI
        threading.Thread(target=self.play_alarm_sound, daemon=True).start()
        
        # Update alarm label
        self.alarm_label.config(text="Alarm triggered!", fg="red")
        self.root.after(5000, lambda: self.alarm_label.config(text="No alarm set", fg="black"))
    
    def play_alarm_sound(self):
        # Play alarm sound 5 times
        for _ in range(5):
            winsound.Beep(1000, 1000)  # Frequency 1000Hz, duration 1000ms
            time.sleep(1)

if __name__ == "__main__":
    root = tk.Tk()
    app = AlarmClock(root)
    root.mainloop()