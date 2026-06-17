# Take user inputs
name = input("Enter your name: ")
age = int(input("Enter your age: "))
hobby = input("Enter your hobby: ")

# Categorize age
if age < 13:
    category = "a Child"
elif age < 20:
    category = "a Teenager"
elif age < 60:
    category = "an Adult"
else:
    category = "a Senior Citizen"

# Print personalized message
print("\n--- Personalized Message ---")
print(f"Hey {name}! 👋")
print(f"You are {category} and you love {hobby}.")
print("That's awesome, keep enjoying what you do! 😄")