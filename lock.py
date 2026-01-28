import os
from ctypes import windll
import tkinter as tk
from tkinter import messagebox


def activate_sleep_mode():
    """Activates sleep mode on Windows."""
    os.system("rundll32.exe powrprof.dll,SetSuspendState 0,1,0")


def lock_screen():
    """Locks the Windows screen."""
    windll.user32.LockWorkStation()


def shutdown_pc():
    """Schedules a shutdown in 60 seconds."""
    confirm = messagebox.askyesno(
        "Confirm shutdown",
        "Are you sure you want to shut down in 60 seconds?",
    )
    if confirm:
        os.system("shutdown /s /t 60 /c \"System shutting down\"")


def cancel_shutdown():
    """Cancels any scheduled shutdown."""
    os.system("shutdown /a")
    messagebox.showinfo("Shutdown", "Any scheduled shutdown has been cancelled.")


def main():
    root = tk.Tk()
    root.title("PC Control")
    root.resizable(False, False)

    frame = tk.Frame(root, padx=20, pady=20)
    frame.pack()

    tk.Label(frame, text="Choose an action:", font=("Segoe UI", 11, "bold")).pack(pady=(0, 10))

    tk.Button(frame, text="Sleep", width=25, command=activate_sleep_mode).pack(pady=3)
    tk.Button(frame, text="Lock Screen", width=25, command=lock_screen).pack(pady=3)
    tk.Button(frame, text="Shutdown (in 60 seconds)", width=25, command=shutdown_pc).pack(pady=3)
    tk.Button(frame, text="Cancel Shutdown", width=25, command=cancel_shutdown).pack(pady=3)

    tk.Button(frame, text="Close Window", width=25, command=root.destroy).pack(pady=(10, 0))

    root.mainloop()


if __name__ == "__main__":
    main()
