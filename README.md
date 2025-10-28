# User Info Program

## Overview

This Python program collects a user’s name and age, validates the input, converts both into binary format, creates a personalized message, and saves it to a file. It demonstrates **modular programming**, **input validation**, **file handling**, and **error management** using four separate files.

## File Structure

### 1. **helper_functions.py**

Contains the core logic for validation, binary conversion, and message creation.
**Functions:**

* `validate_input(user_input)` – Ensures input is not empty and is a string.
* `convert_to_binary(text)` – Converts text or numbers to binary format.
* `create_message(name, age, name_binary, age_binary)` – Builds a personalized message string.

### 2. **file_manager.py**

Handles saving and reading user messages to/from a text file with error handling.
**Functions:**

* `save_message(message)` – Saves the message to `user_message.txt`.
* `read_message()` – Reads and prints the saved message with graceful error handling.

### 3. **greetings.py**

Displays friendly intro and exit messages to improve user experience.
**Functions:**

* `show_intro()` – Displays a welcome banner.
* `show_exit_message()` – Displays a goodbye message.

### 4. **main_program.py**

Controls the flow of the entire program.
**Main tasks:**

* Imports all helper functions.
* Collects and validates user input using `get_user_info()`.
* Converts name and age to binary.
* Creates, displays, saves, and reads the personalized message.
* Displays intro and exit messages.


## How to Run

1. Ensure all four `.py` files are in the same folder.
2. Open a terminal or IDE in that folder.
3. Run the main program:

   ```bash
   python3 main_program.py
   ```
4. Follow the prompts to enter your name and age.
