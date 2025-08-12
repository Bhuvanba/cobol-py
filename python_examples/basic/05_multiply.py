#!/usr/bin/env python3
"""
Python equivalent of COBOL 05_multiply.cbl
Original COBOL program accepts two numbers and displays their product
"""

def main():
    # Get input from user
    print("Enter number 1: ", end="")
    var_num1 = int(input())
    
    print("Enter number 2: ", end="")
    var_num2 = int(input())
    
    # Calculate result
    var_result = var_num1 * var_num2
    
    # Display result
    print(f"Result : {var_result}")

if __name__ == '__main__':
    main()