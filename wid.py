import tkinter as tk
from PIL import Image, ImageTk

root = tk.Tk()
root.overrideredirect(True)
root.geometry("340x220+500+300")
root.wm_attributes("-topmost", True)
root.config(bg="#F5E9DA")

# ---- Make window draggable ----
drag_data = {"x": 0, "y": 0}

def start_drag(event):
    drag_data["x"] = event.x
    drag_data["y"] = event.y

def do_drag(event):
    x = root.winfo_x() + event.x - drag_data["x"]
    y = root.winfo_y() + event.y - drag_data["y"]
    root.geometry(f"+{x}+{y}")

root.bind("<Button-1>", start_drag)
root.bind("<B1-Motion>", do_drag)

# ---- Load GIF ----
cat_gif = Image.open("strawberrycat.gif")

frames = []
try:
    while True:
        frame = cat_gif.copy().convert("RGBA")
        frame = frame.resize((100, 100), Image.Resampling.LANCZOS)
        frames.append(ImageTk.PhotoImage(frame))
        cat_gif.seek(len(frames))
except EOFError:
    pass

# ---- Cat Label ----
label = tk.Label(root, bg="#F5E9DA", bd=0)
label.place(x=0, y=100)

frame_index = 0

def animate():
    global frame_index
    label.config(image=frames[frame_index])
    frame_index = (frame_index + 1) % len(frames)
    root.after(100, animate)

animate()

# ---- Movement ----
direction = 1
speed = 3
cat_y = 100

def move_side_to_side():
    global direction
    x = label.winfo_x()
    window_width = 340

    if x <= 0:
        direction = 1
    elif x >= window_width - 100:
        direction = -1

    label.place(x=x + speed * direction, y=cat_y)
    root.after(20, move_side_to_side)

move_side_to_side()

# ---- Energy System ----
energy = 100

energy_label = tk.Label(root, text=f"Energy: {energy}", bg="#000000", font=("Arial", 10, "bold"))
energy_label.place(x=110, y=10)

def feed_pet():
    global energy
    energy = min(100, energy + 10)
    energy_label.config(text=f"Energy: {energy}")

feed_button = tk.Button(
    root,
    text="Feed Me 🍓",
    command=feed_pet,
    bg="#FF9EC4",
    activebackground="#FF7AB8",
    font=("Arial", 10, "bold"),
    bd=0
)
feed_button.place(x=120, y=180)

root.mainloop()