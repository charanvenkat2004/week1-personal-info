# Personal Information Manager
# My first Python project - stores and displays personal information with formatted output

# --- WELCOME MESSAGE ---
print("=" * 40)
print("    PERSONAL INFORMATION MANAGER")
print("=" * 40)
print()

# --- STATIC INFORMATION ---
name = "Alex Johnson"       # String variable for the person's full name
age = 22                    # Integer variable for age in years
city = "San Francisco"      # String variable for city of residence
hobby = "playing guitar"    # String variable for favorite hobby

# --- USER INPUT SECTION ---
print("Please tell me about yourself:")
print("-" * 30)

# Get favorite food with validation (rejects empty input)
favorite_food = input("What's your favorite food? ").strip()
while favorite_food == "":
    print("Please enter a valid food!")
    favorite_food = input("What's your favorite food? ").strip()

# Get favorite color with validation (rejects empty input)
favorite_color = input("What's your favorite color? ").strip()
while favorite_color == "":
    print("Please enter a valid color!")
    favorite_color = input("What's your favorite color? ").strip()

# --- CALCULATIONS ---
age_in_months = age * 12  # Convert years to months

# --- FORMATTED OUTPUT ---
print()
print("=" * 40)
print("        YOUR INFORMATION")
print("=" * 40)
print()

# Display static information
print(f"Name: {name}")
print(f"Age: {age} years ({age_in_months} months old)")
print(f"City: {city}")
print(f"Hobby: {hobby}")

print()

# Display user-provided information
print(f"Favorite Food: {favorite_food}")
print(f"Favorite Color: {favorite_color}")

print()

# --- GOODBYE MESSAGE ---
print("=" * 40)
print("Thanks for using this program!")
print("=" * 40)
