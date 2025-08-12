#!/usr/bin/env python3
"""
Python equivalent of COBOL 06_divide.cbl
Original COBOL program demonstrates integer and decimal division with remainders
"""

def main():
    # Get input from user
    print("Enter number 1: ", end="")
    var_num1 = int(input())
    
    print("Enter number 2: ", end="")
    var_num2 = int(input())
    
    # Integer division with remainder
    var_result = var_num1 // var_num2
    var_remainder = var_num1 % var_num2
    
    print("Divide as integers: ")
    print(f"Result : {var_result}")
    print(f"Reminder : {var_remainder}")
    print()
    
    # Decimal division
    var_result_dec = var_num1 / var_num2
    var_remainder_dec = var_num1 % var_num2  # Remainder stays the same
    
    print("Divide as decimals: ")
    print(f"Result : {var_result_dec:.2f}")
    print(f"Reminder : {var_remainder_dec:.2f}")
    print()

if __name__ == '__main__':
    main()