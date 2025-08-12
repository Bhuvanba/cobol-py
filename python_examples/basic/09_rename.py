#!/usr/bin/env python3
"""
Python equivalent of COBOL 09_rename.cbl
Original COBOL program demonstrates RENAMES clause for grouping fields
In Python, we simulate this using string slicing and formatting
"""

def main():
    # Get input from user
    numbers = []
    for i in range(1, 7):
        print(f"Enter number {i}: ", end="")
        numbers.append(int(input()))
    
    # Create the record string (simulating COBOL record structure)
    var_record = f"{numbers[0]:>10} {numbers[1]:>10} {numbers[2]:>10} {numbers[3]:>10} {numbers[4]:>10} {numbers[5]:>10}"
    
    # Simulate RENAMES: var-group covers var-num1 THRU var-num3
    # Extract the first three numbers (equivalent to RENAMES)
    var_group = f"{numbers[0]:>10} {numbers[1]:>10} {numbers[2]:>10}"
    
    print("var-group : ")
    print(var_group)

if __name__ == '__main__':
    main()