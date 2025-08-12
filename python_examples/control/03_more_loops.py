#!/usr/bin/env python3
"""
Python equivalent of COBOL 03_more_loops.cbl
Original COBOL program demonstrates various PERFORM loop constructs
"""

def main():
    # Loop n times (PERFORM 3 TIMES)
    for _ in range(3):
        print('Hello world #1')
    
    print()
    
    # Loop like do-while but condition is inversed (PERFORM UNTIL)
    counter = 0
    while counter != 3:
        print("Hello World #2")
        counter += 1
    
    print()
    
    # Loop like while-do but condition is inversed (PERFORM WITH TEST BEFORE UNTIL)
    counter = 0
    while counter != 3:
        print("Hello World #3")
        counter += 1
    
    print()
    
    # Loop like for-loop (PERFORM VARYING)
    for counter in range(1, 4):
        print("Hello World #4")
    
    print()

if __name__ == '__main__':
    main()