from helper_functions import validate_input, convert_to_binary, create_message 
from file_manager import save_message, read_message
from greetings import show_intro, show_exit_message

def get_user_info():
    """
    Asks the user for name and age until valid input is provided.
    Returns a tuple (name, age).
    """
    while True:
        name = input("Enter your name: ").strip()
        if not validate_input(name):
            print("Invalid name. Please try again.")
            continue

        age = input("Enter your age: ").strip()
        if not age.isdigit():
            print("Age must be a number. Please try again.")
            continue

        return name, age


if __name__ == "__main__":
    show_intro()

    # Step 1: Get user input
    name, age = get_user_info()

    # Step 2: Convert to binary
    name_binary = convert_to_binary(name)
    age_binary = convert_to_binary(age)

    # Step 3: Create and display message
    message = create_message(name, age, name_binary, age_binary)
    print("\n" + message)

    # Step 4: Save to file
    save_message(message)

    # Step 5: Read back and display saved file
    read_message()

    # Step 6: Exit message
    show_exit_message()
