import tkinter as tk
import keyboard

def press_via_keyboard():
    red_btn.invoke()


def r_score():
    pass

root = tk.Tk()
root.title("Scores")
root.state('zoomed')
root.configure(bg="#48BFD4")

red_frame = tk.Frame(root, bg="red")
red_frame.place(relx=0.2, anchor="center")
red_btn = tk.Button(root, text="RED", command=r_score, font=("Arial", 14, "normal"), width=70, height=30, bg="red", activebackground="#F54927")
red_btn.place(relx=0.2, rely=0.7, anchor="center")

blue_frame = tk.Frame(root, bg="blue")
blue_frame.place(relx=0.2, anchor="center")
blue_btn = tk.Button(root, text="Blue", command=r_score, font=("Arial", 14, "normal"), width=70, height=30, bg="red", activebackground="#5FB8ED")
blue_btn.place(relx=0.2, rely=0.7, anchor="center")

keyboard.on_press_key("1", lambda _: press_via_keyboard())

root.protocol("WM_DELETE_WINDOW", lambda: (keyboard.unhook_all(), root.destroy()))

root.mainloop()
