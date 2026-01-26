def word_counter():
    try: 
        text = input("Please enter text here: ").lower()
        words = text.split()
        unique_words = set(words)
        count = len(words)
        count_noSpace = len(text.replace(" ", ""))
        
        word_frequency = {}
        for word in words:
            if word in word_frequency:
                word_frequency[word] += 1
                mode = word
            else:
                word_frequency[word] = 1
        print(f"word count: {count}")
        print(f"Unique word count: {len(unique_words)}")
        print(f"Character count: {count_noSpace}")
        print("\nWord Frequency: ")
        for word, freq in word_frequency.items():
            print(f"{word}: {freq}")
        print(f"Most frequent word: {mode}")
    except ValueError:
        print("Invalid input")
    except Exception as e:
        print(f"An unexpected error occurred: {e}\n")
        
word_counter()
