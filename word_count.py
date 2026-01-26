def word_counter():
    try: 
        text = input("Please enter text here: ")
        words = text.split()
        count = len(words)
        count_noSpace = len(text.replace(" ", ""))
        print(f"word count: ", count)
        print(f"Character count: ", count_noSpace)
    except ValueError:
        print("Invalid input")
    except Exception as e:
        print(f"An unexpected error occurred: {e}\n")
        
word_counter()
