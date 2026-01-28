import tkinter as tk
from tkinter import messagebox

def main():
    text = input("Please enter text here: ")
    
    word_count = get_word_count(text)
    unique_word_count = get_unique_word_count(text)
    character_count = get_character_count(text)
    word_frequency = get_word_frequency(text)
    modes, mode_freq = get_most_frequent_words(word_frequency)
    
    display_results(word_count, unique_word_count, character_count, word_frequency, modes, mode_freq)

def get_word_count(text):
    words = text.lower().split()
    return len(words)

def get_unique_word_count(text):
    words = text.lower().split()
    unique_words = set(words)
    return len(unique_words)

def get_character_count(text):
    return len(text.replace(" ", "").replace("\n", "").replace("\t", ""))

def get_word_frequency(text):
    words = text.lower().split()
    word_frequency = {}
    for word in words:
        if word in word_frequency:
            word_frequency[word] += 1
        else:
            word_frequency[word] = 1
    return word_frequency

def get_most_frequent_words(word_frequency):
    modes = []
    mode_freq = 0
    for word, freq in word_frequency.items():
        if freq > mode_freq:
            modes.clear()
            modes.append(word)
            mode_freq = freq
        elif freq == mode_freq:
            modes.append(word)
    return modes, mode_freq

def display_results(word_count, unique_word_count, character_count, word_frequency, modes, mode_freq):
    # Create the main window
    root = tk.Tk()
    root.title("Text Analysis Results")
    root.geometry("400x500")

    # Create a scrollable text area
    text_widget = tk.Text(root, wrap='word', padx=10, pady=10)
    text_widget.pack(expand=True, fill='both')

    # Build the output string
    output = f"Word Count: {word_count}\n"
    output += f"Unique Word Count: {unique_word_count}\n"
    output += f"Character Count (no spaces): {character_count}\n"
    output += "-" * 30 + "\n"
    output += "Word Frequency:\n"
    
    for word, freq in word_frequency.items():
        output += f"  {word}: {freq}\n"
    
    output += "-" * 30 + "\n"
    if len(modes) == 1:
        output += f"Most frequent word: '{modes[0]}' ({mode_freq} times)\n"
    else:
        output += f"Most frequent words ({mode_freq} times):\n"
        output += ", ".join(modes)

    # Insert text and disable editing
    text_widget.insert('1.0', output)
    text_widget.config(state='disabled')

    # Add a close button
    close_button = tk.Button(root, text="Close", command=root.destroy)
    close_button.pack(pady=10)

    root.mainloop()

if __name__ == "__main__":
    main()