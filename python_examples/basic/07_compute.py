#!/usr/bin/env python3
"""
Python equivalent of COBOL 07_compute.cbl
Original COBOL program calculates quadratic formula y = ax^2 + bx + c
"""

def main():
    print("Calc result of quadratic formula y = ax^2 + bx + c")
    print()
    
    # Get input from user
    print("Enter a:", end="")
    var_a = float(input())
    
    print("Enter b:", end="")
    var_b = float(input())
    
    print("Enter c:", end="")
    var_c = float(input())
    
    print("Enter x:", end="")
    var_x = float(input())
    
    # Compute quadratic formula
    var_result = var_a * var_x**2 + var_b * var_x + var_c
    
    # Display result
    print(f"y = {var_result:.2f}")

if __name__ == '__main__':
    main()