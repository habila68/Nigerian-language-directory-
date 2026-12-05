
import tkinter as tk
from tkinter import ttk, messagebox

# Nigerian language dictionary
dictionary = {
    "Hausa": {
        "sannu": "Hello",
        "na gode": "Thank you",
        "ruwa": "Water",
        "abinci": "Food",
        "gida": "House"
    },

    "Yoruba": {
        "bawo ni": "How are you?",
        "e se": "Thank you",
        "omi": "Water",
        "ounje": "Food",
        "ile": "House"
    },

    "Igbo": {
        "ndewo": "Hello",
        "daalu": "Thank you",
        "mmiri": "Water",
        "nri": "Food",
        "ulo": "House"
    },

    "Tiv": {
        "m sugh": "Thank you",
        "aondo": "God",
        "ter": "Father",
        "iye": "Mother",
        "mba": "No"
    },

    "Edo": {
        "koyo": "Welcome",
        "ovbi": "Child",
        "ogie": "King",
        "emwin": "Thing",
        "uhunmwun": "Head"
    }
}

# Create main window
window = tk.Tk()
window.title("NAIJA TRANSLATIONS")
window.geometry("450x450")
window.resizable(False, False)
window.configure(bg="#eaf2f8")

# Heading
heading = tk.Label(
    window,
    text="NAIJA TRANSLATIONS",
    font=("Arial", 20, "bold"),
    bg="#eaf2f8",
    fg="#153e75"
)
heading.pack(pady=25)

# Language selection
language_label = tk.Label(
    window,
    text="Select Language",
    font=("Arial", 12),
    bg="#eaf2f8"
)
language_label.pack()

language_box = ttk.Combobox(
    window,
    values=list(dictionary.keys()),
    state="readonly",
    font=("Arial", 12),
    width=25
)
language_box.pack(pady=10)
language_box.set("Select Language")

# Word input
word_label = tk.Label(
    window,
    text="Enter Word",
    font=("Arial", 12),
    bg="#eaf2f8"
)
word_label.pack(pady=5)

word_entry = tk.Entry(
    window,
    font=("Arial", 14),
    width=27,
    justify="center"
)
word_entry.pack(pady=5)

# Translation display
result_label = tk.Label(
    window,
    text="Translated Word",
    font=("Arial", 14, "bold"),
    bg="#eaf2f8",
    fg="#153e75"
)
result_label.pack(pady=25)

# Translation function
def translate_word():
    language = language_box.get()
    word = word_entry.get().strip().lower()

    if language == "Select Language":
        messagebox.showwarning(
            "Warning",
            "Please select a language!"
        )
        return

    if word == "":
        messagebox.showwarning(
            "Warning",
            "Please enter a word!"
        )
        return

    if word in dictionary[language]:
        result = dictionary[language][word]
        result_label.config(
            text="English Meaning: " + result,
            fg="green"
        )
    else:
        result_label.config(
            text="Invalid! Word not found.",
            fg="red"
        )

# Translate button
translate_button = tk.Button(
    window,
    text="TRANSLATE",
    font=("Arial", 12, "bold"),
    bg="#153e75",
    fg="white",
    width=18,
    command=translate_word
)
translate_button.pack(pady=10)

# Run application
window.mainloop()
