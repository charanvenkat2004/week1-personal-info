# Personal Information Manager

## Project Description
This is my first Python project! It's a program that stores and displays personal information.

## What I Learned
- **Variables**: How to store different types of data (strings for name, city, hobby; integers for age)
- **Input/Output**: Getting user input using `input()` and displaying results with `print()`
- **String Formatting**: Using f-strings to create nice output
- **Error Handling**: Basic validation for user input using `while` loops
- **String Methods**: Using `.strip()` to clean leading/trailing whitespace from input

## Setup Instructions
### Prerequisites
- Python 3.x installed on your system

### Step-by-Step Installation & Configuration
1. Open terminal/command prompt
2. Navigate to the project folder: `cd week1-personal-info`
3. Run the program: `python personal_info.py`
4. Follow the prompts to enter your favorite food and favorite color
5. View the formatted output displaying all your information

## Code Structure
```
week1-personal-info/
│── personal_info.py    # Main program - welcome, input, validation, display
│── README.md           # Project documentation
│── DOCUMENTATION.md    # Detailed submission documentation
│── test_inputs.txt     # Test cases and validation results
└── .gitignore          # Git ignore rules (pycache, venv, IDE files)
```

### File Hierarchy
- **personal_info.py** - Main Python program containing all logic
- **READMED.md** - Quick-start documentation
- **DOCUMENTATION.md** - Complete project documentation for submission
- **test_inputs.txt** - Test case documentation
- **.gitignore** - Git ignore configuration

## Visual Documentation

### Screenshot 1: Normal Program Execution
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

### Screenshot 2: Empty Input Validation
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

Name: Alex Johnson
Age: 22 years (264 months old)
City: San Francisco
Hobby: playing guitar

Favorite Food: Burger
Favorite Color: Red

========================================
Thanks for using this program!
========================================
```

### Screenshot 3: Whitespace Handling
```
========================================
    PERSONAL INFORMATION MANAGER
========================================

Please tell me about yourself:
------------------------------
What's your favorite food?   Taco
What's your favorite color?   Green

========================================
        YOUR INFORMATION
========================================

Name: Alex Johnson
Age: 22 years (264 months old)
City: San Francisco
Hobby: playing guitar

Favorite Food: Taco
Favorite Color: Green

========================================
Thanks for using this program!
========================================
```

## Technical Details

### Explanation of Algorithms
1. **Sequential Execution**: The program runs top-to-bottom procedurally
2. **Input Validation Algorithm**: Uses a `while` loop that checks if stripped input is empty; re-prompts until valid
3. **Age Conversion**: Simple multiplication `age * 12` to calculate age in months
4. **Output Formatting**: Uses string multiplication (`"=" * 40`) for separator lines and f-strings for variable interpolation

### Data Structures Used
- **String variables**: `name`, `city`, `hobby`, `favorite_food`, `favorite_color`
- **Integer variable**: `age`
- **Computed integer**: `age_in_months` (derived from `age * 12`)

### Architecture
- Single-file procedural script
- No functions or classes (introductory level)
- Sections separated by comment banners
- Flow: Welcome → Static Variables → User Input → Validation → Calculation → Formatted Output → Goodbye

## How to Run This Program
1. Make sure you have Python installed
2. Open terminal/command prompt
3. Navigate to the project folder: `cd week1-personal-info`
4. Run: `python personal_info.py`
5. Follow the prompts to enter your information

## Features
- Welcome message with decorative banner using `"=" * 40`
- Stores static information (name, age, city, hobby) with appropriate data types
- Gets dynamic information from user (favorite food, favorite color)
- Displays all information in a formatted way using f-strings and separators
- Basic input validation using `while` loops and `.strip()`
- Age calculation in months (`age * 12`)
- Clean goodbye message with separator

## Sample Output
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

## Testing Evidence

### Test Cases and Results
| Test Case | Input | Expected Result | Actual Result |
|-----------|-------|----------------|---------------|
| Normal input | Pizza, Blue | All fields displayed correctly | Pass |
| Empty food input | "" then Burger, Red | Validation catches, re-prompts, succeeds | Pass |
| Empty color input | Taco, "" then Green | Validation catches, re-prompts, succeeds | Pass |
| Whitespace input | " Taco ", " Green " | Strips to "Taco" and "Green" | Pass |
| Very long input | Long food/color names | Displays full strings without truncation | Pass |

### Edge Cases Covered
- **Empty input**: Caught by `while` loop with `.strip()` check
- **Whitespace-only input**: Handled by `.strip()` before validation
- **Extra spaces**: Cleaned by `.strip()` on input

## Challenges & Solutions
- **Challenge**: User might enter empty input
  - **Solution**: Added `while` loop with condition checking `favorite_food == ""` after `.strip()`
- **Challenge**: User might enter only whitespace
  - **Solution**: Applied `.strip()` before validation so whitespace-only input is caught
- **Challenge**: Formatting the output nicely
  - **Solution**: Used f-strings with proper spacing and string multiplication for separators
- **Challenge**: Making the program beginner-friendly
  - **Solution**: Added clear prompts, section headers, and descriptive comments

## Quality Standards Checklist
- [x] Clear description of project goals and objectives
- [x] Step-by-step installation and configuration guide
- [x] Well-organized code with clear file hierarchy
- [x] Screenshots demonstrating functionality
- [x] Explanation of algorithms, data structures, and architecture
- [x] Examples of test cases and validation
