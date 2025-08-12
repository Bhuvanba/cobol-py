#!/usr/bin/env python3
"""
Python equivalent of COBOL 03_split.cbl
Original COBOL program demonstrates UNSTRING statement for splitting strings
"""

def main():
    var_long_str = 'HELLO!'
    var_name = 'name'
    var_surname = 'name'
    var_rest = ''
    
    print('Type your name and surname (use space as delimiter)', end='')
    var_long_str = input()
    
    # UNSTRING equivalent - split by space
    parts = var_long_str.split(' ', 2)  # Split into maximum 3 parts
    
    # Assign parts to variables (equivalent to UNSTRING INTO)
    if len(parts) >= 1:
        var_name = parts[0][:20]  # Limit to 20 characters
    if len(parts) >= 2:
        var_surname = parts[1][:20]  # Limit to 20 characters
    if len(parts) >= 3:
        var_rest = parts[2][:20]  # Limit to 20 characters
    
    print(f"Name: {var_name}")
    print(f"Surame: {var_surname}")  # Note: keeping original typo from COBOL

if __name__ == '__main__':
    main()