#!/usr/bin/env python3
"""
Python equivalent of COBOL motto.cbl
Original COBOL program demonstrates creative syntax - "The motto of GnuCobol programmers"
This is a creative interpretation of the unusual COBOL syntax
"""

def main():
    # Equivalent to the COBOL creative variable declarations
    # Original: programming value is "Highly rewarding"
    programming = "Highly rewarding"
    
    # Original: GnuCOBOL REDEFINES programming pic xx
    # Taking first 2 characters as the REDEFINES would do
    gnucobol = programming[:2]  # "Hi"
    
    # Display the result (equivalent to DISPLAY GnuCOBOL)
    print(gnucobol)

if __name__ == '__main__':
    main()