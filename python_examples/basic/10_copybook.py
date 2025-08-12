#!/usr/bin/env python3
"""
Python equivalent of COBOL 10_copybook.cbl
Original COBOL program demonstrates using COPY to include external code
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'copybooks'))

from sample_data_row import SampleDataRow

def main():
    # Headers
    headers = "lp|    number|   decimal|  currency"
    
    # Line of dashes
    line = "-" * 80
    
    # Create data row instance (equivalent to COPY SampleDataRow)
    struct_row = SampleDataRow()
    
    # Display headers and line
    print(headers)
    print(line)
    
    # Set values (equivalent to MOVE statements)
    struct_row.var_lp = 1
    struct_row.var_number = 3721
    
    # Display the row
    print(struct_row)

if __name__ == '__main__':
    main()