#!/usr/bin/env python3
"""
Python equivalent of COBOL 08_redefines.cbl
Original COBOL program demonstrates REDEFINES clause - viewing same data in different formats
In Python, we simulate this by converting between decimal and integer representations
"""

import struct

def main():
    # Get input from user
    print("Enter number 1: ", end="")
    var_num1 = int(input())
    
    print("Enter number 2: ", end="")
    var_num2 = int(input())
    
    # Calculate division with decimal result
    var_result_dec = var_num1 / var_num2
    var_remainder_dec = var_num1 % var_num2
    
    print("Divide as decimals: ")
    print(f"Result : {var_result_dec:.2f}")
    print(f"Reminder : {var_remainder_dec:.2f}")
    print()
    
    # Show integer representation (simulating REDEFINES)
    # Convert decimal to integer representation
    var_result = int(var_result_dec * 100)  # Simulate COBOL's internal representation
    var_remainder = int(var_remainder_dec * 100)
    
    print("Divide as integers: ")
    print(f"Result : {var_result}")
    print(f"Reminder : {var_remainder}")
    print()

if __name__ == '__main__':
    main()