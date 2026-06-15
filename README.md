# Personal Information Manager

## Project Description
This is my first Python project! It's a program that stores and displays personal information.

## What I Learned
- **Variables**: How to store different types of data (strings, integers)
- **Input/Output**: Getting user input and displaying results
- **String Formatting**: Using f-strings to create nice output
- **Error Handling**: Basic validation for user input (empty input checks)
- **String Methods**: Using `.strip()` to clean user input

## How to Run This Program
1. Make sure you have Python installed
2. Open terminal/command prompt
3. Navigate to the project folder
4. Run: `python personal_info.py`
5. Follow the prompts to enter your information

## Features
- Stores static information (name, age, city, hobby)
- Gets dynamic information from user (favorite food, color)
- Displays all information in a formatted way with separators
- Basic input validation (rejects empty input)
- Age calculation in months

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

## Challenges & Solutions
- **Challenge**: User might enter empty input
  - **Solution**: Added validation loop that re-prompts until valid input is provided
- **Challenge**: Extra whitespace in user input
  - **Solution**: Used `.strip()` to clean leading/trailing spaces
- **Challenge**: Formatting the output nicely
  - **Solution**: Used f-strings with separator lines for clean sections
