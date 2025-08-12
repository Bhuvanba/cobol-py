#!/usr/bin/env python3
"""
Python equivalent of COBOL 01_read.cbl
Original COBOL program reads a file line by line and displays the contents
"""

import os

class Person:
    def __init__(self, person_id="000", name=" "*16, surname=" "*25):
        self.person_id = person_id
        self.name = name
        self.surname = surname
    
    def __str__(self):
        return f"{self.person_id}{self.name}{self.surname}"

def main():
    # File path (equivalent to COBOL SELECT statement)
    file_path = os.path.join('..', 'SampleData', 'persons.txt')
    
    try:
        # Open file (equivalent to OPEN INPUT PERSON)
        with open(file_path, 'r') as file:
            # Read until end of file (equivalent to PERFORM UNTIL B_EOF = 'T')
            for line in file:
                line = line.strip()
                if line:  # Skip empty lines
                    # Parse the line (equivalent to READ into structure)
                    parts = line.split(maxsplit=2)
                    if len(parts) >= 3:
                        person = Person(parts[0], parts[1].ljust(16)[:16], parts[2].ljust(25)[:25])
                    elif len(parts) == 2:
                        person = Person(parts[0], parts[1].ljust(16)[:16], " "*25)
                    else:
                        person = Person(parts[0] if parts else "000", " "*16, " "*25)
                    
                    # Display the person (equivalent to DISPLAY S_PERSON)
                    print(person)
    
    except FileNotFoundError:
        print(f"Error: File {file_path} not found")
    except Exception as e:
        print(f"Error reading file: {e}")

if __name__ == '__main__':
    main()