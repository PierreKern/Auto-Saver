import tkinter as tk
from tkinter import messagebox
import pyautogui

def planifier_sauvegarde(root, intervalle_sec):
    pyautogui.hotkey('ctrl', 's')
    root.after(intervalle_sec * 1000, lambda: planifier_sauvegarde(root, intervalle_sec))

def handle_submit(root, cron_time, first_save_time):
    if cron_time <= 0:
        messagebox.showwarncxcing("Error", "Cron must be greater than 0.")
        return
    root.after(first_save_time * 1000, lambda: planifier_sauvegarde(root, cron_time))
    messagebox.showinfo("Success", f"Auto-Saver activated !\nInterval : {cron_time} seconds.")

def submit(root, cron_var, save_var):
    cron_time_value = cron_var.get()
    time_to_first_save_value = save_var.get()

    handle_submit(root, cron_time_value, time_to_first_save_value)

def autosaver():
    root = tk.Tk()
    root.title("User Form")
    root.geometry("300x250")

    cronTime = tk.IntVar(root, value=10)
    timeToFirsteSave = tk.IntVar(root, value=5)

    tk.Label(root, text="Time to first save (secondes)").pack(pady=5)
    tk.Entry(root, textvariable=timeToFirsteSave).pack(pady=5)

    tk.Label(root, text="Cron Time (secondes)").pack(pady=5)
    tk.Entry(root, textvariable=cronTime).pack(pady=5)

    tk.Button(
        root, 
        text="Submit", 
        command=lambda: submit(root, cronTime, timeToFirsteSave)
    ).pack(pady=10)
    tk.Button(root, text="Quitter", command=root.destroy).pack(pady=5)

    root.mainloop()