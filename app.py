print("Welcome to my Python program!")
# Ask the user for input (Task 2)
hours = input("How many hours did you study today? ")
# Convert input to a number (Task 3)
hours = float(hours)

# Perform a calculation
weekly_hours = hours * 7
# Display result to the user (Task 4)
print(f"You are on track to study {weekly_hours} hours this week.")
# Convert input safely (Task 5)
try:
    hours = float(hours)
except ValueError:
    print("Please enter a valid number.")
    exit()
weekly_hours = hours * 7
