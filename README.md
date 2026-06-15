# Personal Information Manager

## Project Description
This is my first Python project! It's a program that stores and displays personal information using variables, user input/output, and string formatting.

## Project Goals & Objectives
- Learn how to declare and use variables with different data types
- Practice getting user input and displaying formatted output
- Understand basic input validation
- Use f-strings for clean string formatting
- Build a complete working Python program from scratch

## Setup Instructions
### Prerequisites
- Python 3.x installed on your system

### Installation & Configuration
1. Open terminal/command prompt
2. Clone or download the project:
   ```
   git clone https://github.com/charanvenkat2004/week1-personal-info.git
   cd week1-personal-info
   ```
3. Run the program:
   ```
   python personal_info.py
   ```
4. Follow the prompts to enter your favorite food and color

## Code Structure
```
week1-personal-info/
│── personal_info.py    # Main Python program with all logic
│── README.md           # Project documentation
│── test_inputs.txt     # Test cases and validation results
└── .gitignore          # Git ignore rules
```

### File Hierarchy
- **personal_info.py** - Contains welcome message, static variables, user input with validation, age calculation, and formatted output display
- **README.md** - Complete project documentation with setup, features, sample output, and technical details
- **test_inputs.txt** - Documentation of test cases covering normal input, empty input, whitespace input, and long input scenarios
- **.gitignore** - Ignores Python bytecode, virtual environments, IDE configs, and OS files

## Visual Documentation

### Program Execution (Normal Input)
```
========================================
    PERSONAL INFORMATION MANAGER
========================================

Please tell me about yourself:
------------------------------
What's your favorite food? Pizza
What's your favorite color? Blue

========================================
        YOUR INFORMATION
========================================

Name: Alex Johnson
Age: 22 years (264 months old)
City: San Francisco
Hobby: playing guitar

Favorite Food: Pizza
Favorite Color: Blue

========================================
Thanks for using this program!
========================================
```

### Program Execution (Empty Input Validation)
```
========================================
    PERSONAL INFORMATION MANAGER
========================================

Please tell me about yourself:
------------------------------
What's your favorite food? 
Please enter a valid food!
What's your favorite food? Burger
What's your favorite color? 
Please enter a valid color!
What's your favorite color? Red

========================================
        YOUR INFORMATION
========================================
...
```

## Technical Details

### Algorithms and Logic
1. **Sequential Execution**: The program runs top-to-bottom with no loops beyond input validation
2. **Input Validation Algorithm**: Uses a `while` loop that checks if `.strip()` returns an empty string. If so, it prints an error and re-prompts until valid input is received
3. **Age Conversion**: Simple arithmetic `age * 12` converts years to months

### Data Structures
- **String variables**: `name`, `city`, `hobby`, `favorite_food`, `favorite_color`
- **Integer variable**: `age`
- **Integer calculation**: `age_in_months`

### Architecture
- Single-file procedural script with no functions or classes
- Sections separated by banner comments (`# --- SECTION ---`)
- Output formatted using `=` and `-` string repetition and f-strings

## Testing Evidence

### Test Cases and Validation
| Test Case | Input | Expected Result | Actual Result |
|-----------|-------|----------------|---------------|
| Normal input | Pizza, Blue | All fields displayed | Pass |
| Empty input (food) | "", Burger, Red | Validation catches, re-prompts, succeeds | Pass |
| Empty input (color) | Taco, "", Green | Validation catches, re-prompts, succeeds | Pass |
| Whitespace input | " Taco ", " Green " | Strips to "Taco" and "Green" | Pass |
| Long input | Long strings | Displays without truncation | Pass |

## What I Learned
- **Variables**: How to store different types of data (strings, integers)
- **Input/Output**: Getting user input and displaying results
- **String Formatting**: Using f-strings to create nice output with f"{variable}"
- **Error Handling**: Basic validation for user input using while loops
- **String Methods**: Using `.strip()` to clean user input of leading/trailing whitespace

## Features
- Welcome message with decorative banner
- Stores static information (name, age, city, hobby)
- Gets dynamic information from user (favorite food, color)
- Displays all information in a formatted way with separators
- Basic input validation (rejects empty input)
- Age calculation in months
- Clean goodbye message

## Challenges & Solutions
- **Challenge**: User might enter empty input
  - **Solution**: Added `while` loop that re-prompts until valid input is provided
- **Challenge**: Extra whitespace in user input
  - **Solution**: Used `.strip()` to clean leading/trailing spaces
- **Challenge**: Formatting the output nicely
  - **Solution**: Used f-strings with separator lines (`"=" * 40`) for clean sections
- **Challenge**: User could enter spaces as input (still passes empty check?)
  - **Solution**: Used `.strip()` before the emptiness check so whitespace-only input is rejected too
