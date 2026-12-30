import tkinter as tk
from tkinter import messagebox
from datetime import datetime
import time

root = tk.Tk()
root.title("Smart Wall Clock")
root.configure(bg="black")
root.attributes("-fullscreen", True)

running = False
remaining = 0

title = tk.Label(
    root, text="SMART WALL CLOCK",
    font=("Arial", 30, "bold"),
    fg="cyan", bg="black"
)
title.pack(pady=30)

clock = tk.Label(
    root, font=("Arial", 65, "bold"),
    fg="white", bg="black"
)
clock.pack(pady=20)

date_label = tk.Label(
    root, font=("Arial", 22),
    fg="cyan", bg="black"
)
date_label.pack()

day_label = tk.Label(
    root, font=("Arial", 20),
    fg="lightgreen", bg="black"
)
day_label.pack(pady=10)

timer_title = tk.Label(
    root, text="COUNTDOWN TIMER",
    font=("Arial", 25, "bold"),
    fg="orange", bg="black"
)
timer_title.pack(pady=20)

timer_display = tk.Label(
    root, text="00:00:00",
    font=("Arial", 45, "bold"),
    fg="orange", bg="black"
)
timer_display.pack()

def update_clock():
    now = datetime.now()
    clock.config(text=now.strftime("%I:%M:%S %p"))
    date_label.config(text=now.strftime("%d-%m-%Y"))
    day_label.config(text=now.strftime("%A"))
    root.after(1000, update_clock)

def start_timer():
    global remaining, running
    try:
        h = int(hours.get())
        m = int(minutes.get())
        s = int(seconds.get())

        if h < 0 or not 0 <= m < 60 or not 0 <= s < 60:
            raise ValueError

        remaining = h * 3600 + m * 60 + s

        if remaining <= 0:
            raise ValueError

        running = True
        countdown()

    except ValueError:
        messagebox.showerror(
            "Invalid input",
            "Enter valid hours, minutes and seconds."
        )

def countdown():
    global remaining, running

    if running and remaining >= 0:
        h = remaining // 3600
        m = (remaining % 3600) // 60
        s = remaining % 60

        timer_display.config(
            text=f"{h:02d}:{m:02d}:{s:02d}"
        )

        if remaining == 0:
            running = False
            messagebox.showinfo("Timer", "Time is up!")
            return

        remaining -= 1
        root.after(1000, countdown)

def stop_timer():
    global running
    running = False

def close_app():
    root.destroy()

hours = tk.Entry(root, width=5, font=("Arial", 18))
minutes = tk.Entry(root, width=5, font=("Arial", 18))
seconds = tk.Entry(root, width=5, font=("Arial", 18))

hours.insert(0, "0")
minutes.insert(0, "1")
seconds.insert(0, "0")

hours.pack(pady=3)
minutes.pack(pady=3)
seconds.pack(pady=3)

tk.Button(root, text="START", command=start_timer).pack(pady=5)
tk.Button(root, text="STOP", command=stop_timer).pack(pady=5)
tk.Button(root, text="EXIT", command=close_app).pack(pady=5)

update_clock()
root.mainloop()
