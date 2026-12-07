import tkinter as tk
import keyboard

def red():
    red_btn.invoke()

def blue():
    blue_btn.invoke()

def r_score():
    print("RED")

def b_score():
    print("BLUE")


root = tk.Tk()
root.title("Scores")
root.state('zoomed')
root.configure(bg="#48BFD4")


#------- RED Part --------

red_frame = tk.Frame(root, bg="red")
red_frame.place(relx=0.2, anchor="center")


red_btn = tk.Button(root, text="RED", command=r_score, font=("Arial", 14, "normal"), width=80, height=2, bg="red", activebackground="#F54927")
red_btn.place(relx=0.25, rely=0.97, anchor="center")

red_score = tk.Label(root, text="0", bg="#48BFD4", fg="red", font=("Arial", 50))
red_score.place(relx=0.2, rely=0.1)

#------- BLUE Part --------


blue_frame = tk.Frame(root, bg="blue")
blue_frame.place(relx=0.8, anchor="center")

blue_btn = tk.Button(root, text="Blue", command=b_score, font=("Arial", 14, "normal"), width=80, height=2, bg="blue", activebackground="#0084D1")
blue_btn.place(relx=0.75, rely=0.97, anchor="center")

blue_score = tk.Label(root, text="0", bg="#48BFD4", fg="blue", font=("Arial", 50))
blue_score.place(relx=0.8, rely=0.1)

keyboard.on_press_key("1", lambda _: red())
keyboard.on_press_key("2", lambda _: blue())

root.protocol("WM_DELETE_WINDOW", lambda: (keyboard.unhook_all(), root.destroy()))

root.mainloop()
