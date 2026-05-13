import sys

# ==========================================
# METHOD 1: Using input()
# ==========================================
print("--- Using the input() statement ---")

# We wrap the input() inside int() so we can do math with it!
birth_year_str = input("What year were you born? ")
birth_year = int(birth_year_str)

age = 2026 - birth_year
print(f"You will turn {age} years old this year!\n")


# ==========================================
# METHOD 2: Using sys.argv
# ==========================================
print("--- Using sys.argv ---")

# We check if the user actually typed a number in the terminal
# len(sys.argv) counts how many words were typed.
# 1 word = just the file name. 2 words = file name + a number.

if len(sys.argv) > 1:
    # Grab the number they typed, and turn it into a float (decimal)
    passed_number = float(sys.argv[1])
    double_number = passed_number * 2
    print(f"You passed the number {passed_number} into the terminal.")
    print(f"If we double it, we get {double_number}!")
else:
    print("You didn't pass any extra numbers in the terminal!")
    print("Try running the script like this: py keyboard_input.py 15")