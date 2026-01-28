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
    print(f"word count: {word_count}")
    print(f"Unique word count: {unique_word_count}")
    print(f"Character count: {character_count}")
    print("\nWord Frequency: ")
    for word, freq in word_frequency.items():
        print(f"{word}: {freq}")
    if len(modes) == 1:
        print(f"Most frequent word: {modes[0]}, appears {mode_freq} times")
    else:
        print(f"Most frequent words, each appearing {mode_freq} times: ")
        for word in modes:
            print(word)

if __name__ == "__main__":
    main()