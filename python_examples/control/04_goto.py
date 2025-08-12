#!/usr/bin/env python3
"""
Python equivalent of COBOL 04_goto.cbl
Original COBOL program demonstrates GO TO statements
In Python, we simulate this with function calls and conditional logic
"""

def para_to_skip():
    print('You never see that.')

def para_next():
    print('Hello in PARA-NEXT!')

def para_1():
    print('PARA-1')

def para_2():
    print('PARA-2')

def para_3():
    print('PARA-3')

def main():
    # Simulate GO TO PARA-NEXT (skip para_to_skip)
    para_next()
    
    # Simulate computed GO TO DEPENDING ON
    print("Enter number 1,2 or 3:", end="")
    var_switch = int(input())
    
    # Choose function depending on var_switch
    if var_switch == 1:
        para_1()
    elif var_switch == 2:
        para_2()
    elif var_switch == 3:
        para_3()
    else:
        print("Invalid choice")

if __name__ == '__main__':
    main()