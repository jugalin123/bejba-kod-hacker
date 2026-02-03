import ctypes
import time
import tkinter as tk

LOCK_TIME = 120  # sekundy

user32 = ctypes.WinDLL("user32", use_last_error=True)

# blokuje mysz + klawiaturę
def block_input(block=True):
    user32.BlockInput(block)

# ukrywa kursor
def hide_cursor():
    while user32.ShowCursor(False) >= 0:
        pass

def show_cursor():
    while user32.ShowCursor(True) < 0:
        pass

# fullscreen black window
root = tk.Tk()
root.attributes("-fullscreen", True)
root.attributes("-topmost", True)
root.configure(bg="black")
root.protocol("WM_DELETE_WINDOW", lambda: None)

label = tk.Label(
    root,
    text="🔒 BEJBA CIE ZHAKOWAŁA 🔒",
    fg="white",
    bg="black",
    font=("Arial", 40)
)
label.pack(expand=True)

root.update()

try:
    hide_cursor()
    block_input(True)

    start = time.time()
    while time.time() - start < LOCK_TIME:
        root.update()
        time.sleep(0.01)

finally:
    block_input(False)
    show_cursor()
    root.destroy()
