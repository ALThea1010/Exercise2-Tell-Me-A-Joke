from tkinter import *
from PIL import Image, ImageTk
import random

# ---- Joke Reading Section ----
# Open the jokes file and collect lines that contain exactly one '?'
with open("randomJokes.txt", "r", encoding="utf-8") as f:
    jokes = [line.strip() for line in f if line.count("?") == 1]

# Raise an error if no valid jokes are found
if not jokes:
    raise ValueError("No valid jokes found in randomJokes.txt. Each line must contain exactly one '?'.")

# Function to randomly select a joke and split into setup and punchline
def get_random_joke():
    joke = random.choice(jokes)
    setup, punchline = joke.split("?", 1)
    return setup + "?", punchline

# ---- Tkinter GUI Setup ----
root = Tk()
root.title("Alexa Joke Teller")                   # Window title
root.geometry("600x500")                          # Window size
root.resizable(0, 0)                              # Disable resizing
root.configure(bg="#f8f8ff")                      # Background color

# Main frame for labels and buttons
frame = Frame(root, bg="#f8f8ff")
frame.place(relx=0.5, rely=0.5, anchor="center", width=480, height=340)

# Title label
Label(frame, text="Alexa Joke Teller", font=("Roboto", 20, "bold"), fg="#4e81ee", bg="#f8f8ff").pack(pady=6)
# Instructions label
Label(frame, text="Press 'Alexa tell me a Joke' for a random joke.", font=("Roboto", 13), bg="#f8f8ff", fg="#222").pack(pady=2)

# Label for joke setup
setup_label = Label(frame, text="", font=("Roboto", 15, "bold"), bg="#f8f8ff", fg="#111")
setup_label.pack(pady=8)
# Label for joke punchline
punchline_label = Label(frame, text="", font=("Roboto", 15), bg="#f8f8ff", fg="#2e8b57")
punchline_label.pack(pady=4)

# ---- Animated GIF Handling ----
gif_path = "oiia-cat.gif"  # Change this to your GIF filename

# Load GIF frames
gif = Image.open(gif_path)
gif_frames = []
try:
    while True:
        gif_frames.append(ImageTk.PhotoImage(gif.copy()))
        gif.seek(len(gif_frames))  # Move to next frame
except EOFError:
    pass  # End of sequence

# Position for the GIF (customize x, y as desired)
GIF_X = 380  # Horizontal position of GIF label
GIF_Y = 300  # Vertical position of GIF label

# Create a label to show the animated GIF, placed at the specified position
image_label = Label(root, bg="#f8f8ff")
image_label.place(x=GIF_X, y=GIF_Y)
# Function to animate the GIF by cycling through frames
def animate_gif(ind=0):
    frame = gif_frames[ind]
    image_label.configure(image=frame)
    ind = (ind + 1) % len(gif_frames)
    root.after(100, animate_gif, ind)  # Repeat after 100ms
animate_gif(0)  # Start GIF animation immediately
curr_punchline = ""    # Stores the punchline for the current joke
waiting_for_key = False  # Tracks whether waiting for key press to show punchline
# Callback for "Alexa tell me a Joke" button
def next_joke():
    global curr_punchline, waiting_for_key
    setup, curr_punchline = get_random_joke()
    setup_label.config(text="Setup: " + setup)
    punchline_label.config(text="(Press any key for punchline)")
    waiting_for_key = True
# Callback for key press to reveal the punchline
def show_punchline(event=None):
    global waiting_for_key
    if waiting_for_key and curr_punchline:
        punchline_label.config(text="Punchline: " + curr_punchline)
        waiting_for_key = False
# Callback for "Quit" button
def quit_app():
    root.destroy()

# Button to get a new joke
Button(frame, text="Alexa tell me a Joke", font=("Roboto", 12, "bold"), bg="#4e81ee", fg="white",
       activebackground="#6aaafd", activeforeground="white", command=next_joke).pack(pady=5)
# Button to quit the application
Button(frame, text="Quit", font=("Roboto", 12), bg="#e94f4f", fg="white",
       activebackground="#f39393", activeforeground="white", command=quit_app).pack(pady=3)

# Bind any key press to show the punchline
root.bind("<Key>", show_punchline)

root.mainloop()