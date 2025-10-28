def save_message(message):
    """
    Writes the message to user_message.txt and prints confirmation.
    """
    try:
        with open("user_message.txt", "w", encoding="utf-8") as file:
            file.write(message)
        print("\nMessage saved successfully to 'user_message.txt'.")
    except Exception as e:
        print(f"Error saving message: {e}")


def read_message():
    """
    Reads the saved message and prints it to the console.
    Handles missing file errors gracefully.
    """
    try:
        with open("user_message.txt", "r", encoding="utf-8") as file:
            content = file.read()
            print("\nSaved Message:\n")
            print(content)
    except FileNotFoundError:
        print("No saved message found. Please save one first.")
    except Exception as e:
        print(f"Error reading message: {e}")