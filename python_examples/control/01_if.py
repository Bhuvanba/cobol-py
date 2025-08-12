#!/usr/bin/env python3
"""
Python equivalent of COBOL 01_if.cbl
Original COBOL program demonstrates various IF conditions and level 88 variables
"""

def main():
    # Get input from user
    print('ENTER number 1: ', end='')
    var_num1 = int(input())
    
    print('ENTER number 2: ', end='')
    var_num2 = int(input())
    
    print('ENTER some data: ', end='')
    var_data = input()
    
    # Comparison conditions
    if var_num1 > var_num2:
        print('Number1 is greater than Number2')
    else:
        if var_num1 == var_num2:
            print('Number1 equals Number2')
        else:
            print('Number1 is less than Number2')
    
    # Sign conditions
    if var_num1 > 0:
        print('Number1 is positive')
    
    if var_num1 < 0:
        print('Number1 is negative')
    
    # Data type conditions
    if var_data.isdigit():
        print('Numeric data')
    
    if var_data.isalpha():
        print('Alphabetic data')
    
    # Level 88 conditions (simulated with functions)
    def var_pass1(num):
        return 100 <= num <= 9999
    
    def var_pass2(num):
        return 100 <= num <= 9999
    
    if var_pass1(var_num1):
        print('Number1 is greater than 100')
    
    if not var_pass1(var_num1):
        print('Number1 is less than 100')
    
    if var_pass2(var_num2):
        print('Number2 is greater than 100')
    
    if not var_pass2(var_num2):
        print('Number2 is less than 100')
    
    if var_pass1(var_num1) and var_pass2(var_num2):
        print('Both of numbers are greater than 100')

if __name__ == '__main__':
    main()