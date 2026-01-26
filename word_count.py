def word_counter():
    try: 
        text = input("Please ender text here: ").split()
        count = len(text)
        print(count)
    except ValueError:
        print("Invalid input")
    except Exception as e:
        print(f"An unexpected error occurred: {e}\n")
        
word_counter()