#!/usr/bin/env python3
"""
Python equivalent of COBOL 01_call_subroutine.cbl
Original COBOL subroutine that is called by the main program
Demonstrates parameter passing by reference and by content
"""

def call_subroutine(ls_number, ls_string):
    """
    Subroutine equivalent to COBOL 01_call_subroutine
    Parameters:
    - ls_number: number parameter (can be modified)
    - ls_string: string parameter (can be modified)
    
    Returns tuple of (modified_number, modified_string)
    """
    print('Hello subroutine!')
    print(f'String data: {ls_string}')
    
    # Modify the number (equivalent to MOVE 3721 TO LS-NUMBER)
    ls_number = 3721
    
    return ls_number, ls_string

if __name__ == '__main__':
    # This file should not be run directly
    print("This is a subroutine module. Please run 01_call_main.py instead.")