# ----------------------------------------------------------------------
# Section 1: The classic "Hello, World!"
# This is the simplest possible program to verify Python execution.
# ----------------------------------------------------------------------

def hello_world():
    """Prints a simple greeting."""
    print("Hello, World! This program is running.")

# ----------------------------------------------------------------------
# Section 2: A simple interactive function
# This function asks the user for their name and then prints a personalized greeting.
# ----------------------------------------------------------------------

def personalized_greeting():
    """Asks for the user's name and provides a custom greeting."""
    # The input() function reads a line of text from the user
    user_name = input("What is your name? ")

    # Check if the user entered anything
    if user_name.strip():
        print(f"Nice to meet you, {user_name}! Welcome to the world of Python programming.")
    else:
        print("Hello there, mysterious user! You forgot to enter a name.")

# ----------------------------------------------------------------------
# Section 3: Main execution block
# This standard Python structure ensures the functions only run when the script is executed directly.
# ----------------------------------------------------------------------

if __name__ == "__main__":
    print("--- Starting Execution ---")
    hello_world()
    print("-" * 25)
    personalized_greeting()
    print("--- Execution Complete ---")