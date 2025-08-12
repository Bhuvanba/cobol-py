#!/usr/bin/env python3
"""
Python equivalent of COBOL 01_call_main.cbl
Original COBOL program demonstrates calling subroutines with different parameter passing methods
"""

from call_subroutine import call_subroutine
import copy

def main():
    ws_number = 1234
    ws_string = 'Some string'
    
    print('Before CALL BY: ')
    print(f'Number: {ws_number}')
    print(f'String: {ws_string}')
    print()
    
    # Call by reference (default in COBOL)
    # In Python, we simulate this by returning modified values
    ws_number, ws_string = call_subroutine(ws_number, ws_string)
    
    print()
    print('After CALL BY REFERENCE: ')
    print(f'Number: {ws_number}')
    print(f'String: {ws_string}')
    
    # Reset number for next test
    ws_number = 1234
    
    print()
    
    # Call by content (COBOL: CALL ... USING BY CONTENT)
    # In Python, we simulate this by making copies and not using return values
    original_number = copy.copy(ws_number)
    original_string = copy.copy(ws_string)
    
    # Call subroutine but don't use returned values (simulating BY CONTENT)
    call_subroutine(ws_number, ws_string)
    
    print()
    print('After CALL BY CONTENT: ')
    print(f'Number: {ws_number}')  # Should remain unchanged
    print(f'String: {ws_string}')  # Should remain unchanged

if __name__ == '__main__':
    main()