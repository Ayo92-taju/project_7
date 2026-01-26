def word_counter():
    try: 
        text = input("Please enter text here: ").lower()
        words = text.split()
        unique_words = set(words)
        count = len(words)
        count_noSpace = len(text.replace(" ", "").replace("\n", "").replace("\t", ""))

        
        word_frequency = {}
        modes = []
        mode_freq = 0
        
        for word in words:
            if word in word_frequency:
                word_frequency[word] += 1
            else:
                word_frequency[word] = 1
        
        for word, freq in word_frequency.items():
            if freq > mode_freq:
                modes.clear()
                modes.append(word)
                mode_freq = freq
            elif freq == mode_freq:
                modes.append(word)
        
        print(f"word count: {count}")
        print(f"Unique word count: {len(unique_words)}")
        print(f"Character count: {count_noSpace}")
        print("\nWord Frequency: ")
        for word, freq in word_frequency.items():
            print(f"{word}: {freq}")
        if len(modes) == 1:
            print(f"Most frequent word: {modes[0]}, appears {mode_freq} times")
        else:
            print(f"Most frequent words, each appearing {mode_freq} times: ")
            for word in modes:
                print(word)
    
    except ValueError:
        print("Invalid input")
    except Exception as e:
        print(f"An unexpected error occurred: {e}\n")
        
word_counter()
