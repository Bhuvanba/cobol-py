#!/usr/bin/env python3
"""
Python equivalent of COBOL 02_variables.cbl
Original COBOL program demonstrates variable declarations and formatted output
"""

def main():
    # COBOL struct-headers equivalent
    headers = "lp|    number|   decimal|  currency"
    
    # COBOL var-line equivalent (80 dashes)
    line = "-" * 80
    
    # COBOL struct-row variables
    var_lp = 1
    var_number = 3721
    var_decimal = -317.21
    var_currency = 317.21
    
    # Display headers and line
    print(headers)
    print(line)
    
    # Format and display the row (mimicking COBOL PIC formatting)
    formatted_row = f"{var_lp:02d}|{var_number:>10}|{var_decimal:>+10.2f}|${var_currency:>9.2f}"
    print(formatted_row)

if __name__ == '__main__':
    main()