#!/usr/bin/env python3
"""
Python equivalent of COBOL SampleDataRow.cpy copybook
Defines a data structure for formatted output
"""

class SampleDataRow:
    def __init__(self):
        self.var_lp = 0
        self.var_number = 0
        self.var_decimal = -317.21
        self.var_currency = 317.21
    
    def __str__(self):
        return f"{self.var_lp:02d}|{self.var_number:>10}|{self.var_decimal:>+10.2f}|${self.var_currency:>9.2f}"