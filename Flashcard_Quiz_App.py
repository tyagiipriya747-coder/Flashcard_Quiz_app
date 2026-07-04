import tkinter as tk
from tkinter import messagebox

flashcards = [
    ("What is Python?", "Python is a programming language."),
    ("What is HTML?", "HTML is used to create web pages."),
    ("What is CSS?", "CSS is used for styling web pages."),
    ("What is Java?", "Java is an object-oriented programming language."),
    ("What is SQL?", "SQL is used to manage databases."),
    ("What is AI?", "Artificial Intelligence is the simulation of human intelligence."),
    ("What is Machine Learning?", "Machine Learning allows computers to learn from data."),
    ("What is Git?", "Git is a version control system."),
    ("What is GitHub?", "GitHub is a platform to host Git repositories."),
    ("What is Tkinter?", "Tkinter is Python's GUI library.")
]

current = 0

def show_question():
    question_label.config(text=flashcards[current][0])
    answer_label.config(text="Click 'Show Answer'")

def show_answer():
    answer_label.config(text=flashcards[current][1])

def next_card():
    global current
    if current < len(flashcards) - 1:
        current += 1
        show_question()
    else:
        messagebox.showinfo("End", "This is the last flashcard.")

def previous_card():
    global current
    if current > 0:
        current -= 1
        show_question()
    else:
        messagebox.showinfo("Start", "This is the first flashcard.")

root = tk.Tk()
root.title("Flashcard Quiz App")
root.geometry("700x450")
root.configure(bg="#EAF6FF")

heading = tk.Label(
    root,
    text="📚 Flashcard Quiz App",
    font=("Arial", 22, "bold"),
    bg="#EAF6FF",
    fg="#0B5394"
)
heading.pack(pady=20)

question_label = tk.Label(
    root,
    text="",
    font=("Arial", 18, "bold"),
    bg="#EAF6FF",
    wraplength=500,
    justify="center"
)
question_label.pack(pady=20)

answer_label = tk.Label(
    root,
    text="Click 'Show Answer'",
    font=("Arial", 15),
    bg="#EAF6FF",
    fg="green",
    wraplength=500,
    justify="center"
)
answer_label.pack(pady=20)

show_question()# -----------------------------
# Buttons Frame
# -----------------------------
button_frame = tk.Frame(root, bg="#EAF6FF")
button_frame.pack(pady=20)

show_btn = tk.Button(
    button_frame,
    text="👁 Show Answer",
    font=("Arial", 11, "bold"),
    bg="#4CAF50",
    fg="white",
    command=show_answer
)
show_btn.grid(row=0, column=0, padx=8)

prev_btn = tk.Button(
    button_frame,
    text="⬅ Previous",
    font=("Arial", 11, "bold"),
    bg="#2196F3",
    fg="white",
    command=previous_card
)
prev_btn.grid(row=0, column=1, padx=8)

next_btn = tk.Button(
    button_frame,
    text="Next ➡",
    font=("Arial", 11, "bold"),
    bg="#FF9800",
    fg="white",
    command=next_card
)
next_btn.grid(row=0, column=2, padx=8)


# -----------------------------
# Add Flashcard
# -----------------------------
def add_flashcard():
    question = question_entry.get()
    answer = answer_entry.get()

    if question and answer:
        flashcards.append((question, answer))
        messagebox.showinfo("Success", "Flashcard Added Successfully!")
        question_entry.delete(0, tk.END)
        answer_entry.delete(0, tk.END)
    else:
        messagebox.showwarning("Warning", "Please fill both fields.")

input_frame = tk.Frame(root, bg="#EAF6FF")
input_frame.pack(pady=15)

question_entry = tk.Entry(input_frame, width=30)
question_entry.grid(row=0, column=0, padx=5)

answer_entry = tk.Entry(input_frame, width=30)
answer_entry.grid(row=0, column=1, padx=5)

add_btn = tk.Button(
    root,
    text="➕ Add Flashcard",
    font=("Arial", 11, "bold"),
    bg="#9C27B0",
    fg="white",
    command=add_flashcard
)
add_btn.pack(pady=8)


# -----------------------------
# Exit Button
# -----------------------------
exit_btn = tk.Button(
    root,
    text="❌ Exit",
    font=("Arial", 11, "bold"),
    bg="#F44336",
    fg="white",
    command=root.destroy
)
exit_btn.pack(pady=10)


root.mainloop()