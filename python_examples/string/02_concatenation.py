#!/usr/bin/env python3
"""
Python equivalent of COBOL 02_concatenation.cbl
Original COBOL program demonstrates STRING statement for concatenation
"""

def main():
    var_str1 = 'HELLO!'
    var_str2 = 'HELLO!'
    var_str_out = ' ' * 20  # Initialize with spaces
    
    print('Type your name:', end='')
    var_str1 = input()
    
    print('Type your surname:', end='')
    var_str2 = input()
    
    # STRING concatenation (equivalent to COBOL STRING statement)
    # COBOL: STRING var-str2 DELIMITED BY SIZE var-str1 DELIMITED BY space
    try:
        # Split var_str1 at first space (DELIMITED BY space)
        name_part = var_str1.split(' ')[0] if ' ' in var_str1 else var_str1
        
        # Concatenate surname + name (var_str2 + name_part)
        var_str_out = var_str2 + name_part
        
        # Ensure it fits in 20 characters (simulate overflow check)
        if len(var_str_out) > 20:
            print('String overflow!')
            var_str_out = var_str_out[:20]
        else:
            var_str_out = var_str_out.ljust(20)  # Pad with spaces
        
        var_count = len(var_str2 + name_part) + 1  # Pointer position
        
    except Exception:
        print('String overflow!')
        var_count = 1
    
    print(f"str: {var_str_out}")
    print(f"length: {var_count}")

if __name__ == '__main__':
    main()