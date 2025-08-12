#!/usr/bin/env python3
"""
Python equivalent of COBOL 01_inspect.cbl
Original COBOL program demonstrates INSPECT statement for string analysis and replacement
"""

def main():
    var_str = 'HELLO!'
    
    print('Enter some string:', end='')
    var_str = input()
    
    # Tallying characters (equivalent to INSPECT TALLYING FOR CHARACTERS)
    var_length = len(var_str)
    print(f"Length: {var_length}")
    
    # Tallying spaces (equivalent to INSPECT TALLYING FOR ALL space)
    space_count = var_str.count(' ')
    print(f"Spaces: {space_count}")
    
    # Replacing characters (equivalent to INSPECT REPLACING ALL 'a' BY 'z')
    var_str = var_str.replace('a', 'z')
    print(f"Str: {var_str}")

if __name__ == '__main__':
    main()