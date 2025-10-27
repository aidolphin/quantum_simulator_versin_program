'''
 # @ Author: Your name
 # @ Create Time: 2025-10-27 10:07:23
 # @ Modified by: Your name
 # @ Modified time: 2025-10-27 10:33:48
 # @ Description: A quantum dream simulator that generates multiple parallel dream scenarios
 #               based on user input with different outcomes and stability ratings.
 '''

# Import the random module for generating random numbers and choices
import random

def quantum():
    """
    Main function that runs the quantum dream simulator.
    Generates multiple parallel dream scenarios with different outcomes and stability ratings.
    Each run produces 3-5 different versions of the dream with varying twists and stability levels.
    """
    # Display the program title
    print("--\nQuantum Dream Simulator--")

    # Initialize empty theme variable to store user input
    theme = ""

    # Keep asking for input until a valid theme is provided
    while not theme:
        try:
            # Get user input and remove leading/trailing whitespace
            theme = input("Enter dream theme: ").strip()

            # Validate that the input is not empty
            if not theme:
                print("Error: theme can't be empty. Try again")

        except ValueError:
            # Handle any invalid input errors
            print("Invalid input - text only")

    # Initialize list to store all parallel dream scenarios
    results = []
    
    # Randomly decide how many parallel dreams to generate (between 3 and 5)
    number_versions = random.randrange(3, 6)

    # Generate multiple versions of the dream
    for i in range(number_versions):
        # Randomly select one of four possible twist endings (0-3)
        twist_type = random.randrange(0, 4)

        # Assign the appropriate twist ending based on the random selection
        if twist_type == 0:
            twist = "ends happily with treasure found"
        elif twist_type == 1:
            twist = "turns scary with monster appearing"
        elif twist_type == 2:
            twist = "becomes weird with loops"
        else:
            twist = "fades into peace with floating clouds"

        # Generate a random stability percentage (0-100)
        stability = random.uniform(0, 100)
        
        # Format the dream result string with all components
        dream_result = f"Parallel Dream {i + 1}: In your {theme} dream, it {twist}. Stability: {stability:.2f}%"
        # Add this dream scenario to our results list
        results.append(dream_result)

    # Display all parallel dream scenarios
    print("\n=== Quantum Dream Results ===")
    for res in results:
        print(res)
        # Print a separator line between dreams for better readability
        print("-" * 50)

# Standard boilerplate to call the main function
if __name__ == "__main__":
    quantum()  # Run the quantum dream simulator
    
# To run this program:
# - In terminal/command prompt, navigate to the program's directory
# - Type: python quantum.py
# - Follow the prompts to enter your dream theme