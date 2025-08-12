#!/usr/bin/env python3
"""
Python equivalent of COBOL 02_loops.cbl
Original COBOL program demonstrates PERFORM statements and paragraph execution
"""

def a_paragraph():
    print('A-PARATRAPH')

def b_paragraph():
    print('B-PARATRAPH')

def c_paragraph():
    print('C-PARATRAPH')

def d_paragraph():
    print('D-PARATRAPH')

def e_paragraph():
    print('E-PARATRAPH')

def main():
    # One step loop (PERFORM END-PERFORM)
    print('HELLO WORLD')
    
    # Loop over paragraphs (PERFORM B-PARAGRAPH THRU D-PARAGRAPH 2 TIMES)
    for _ in range(2):
        b_paragraph()
        c_paragraph()
        d_paragraph()
    
    print("=======")
    
    # Execute individual paragraphs
    a_paragraph()
    b_paragraph()
    c_paragraph()
    d_paragraph()
    e_paragraph()

if __name__ == '__main__':
    main()