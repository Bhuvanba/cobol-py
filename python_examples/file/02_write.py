#!/usr/bin/env python3
"""
Python equivalent of COBOL 02_write.cbl
Original COBOL program reads from persons.txt and writes to an indexed file
In Python, we simulate indexed file with a dictionary and JSON for persistence
"""

import os
import json

class Person:
    def __init__(self, person_id="000", name=" "*16, surname=" "*25):
        self.person_id = person_id
        self.name = name.ljust(16)[:16]
        self.surname = surname.ljust(25)[:25]
    
    def __str__(self):
        return f"{self.person_id}{self.name}{self.surname}"
    
    def to_dict(self):
        return {
            'person_id': self.person_id,
            'name': self.name.strip(),
            'surname': self.surname.strip()
        }

def main():
    # File paths
    input_file = os.path.join('..', 'SampleData', 'persons.txt')
    output_file = 'output.json'  # Using JSON to simulate indexed file
    
    # Dictionary to simulate indexed file organization
    indexed_data = {}
    
    try:
        # Open input file
        with open(input_file, 'r') as file_in:
            for line in file_in:
                line = line.strip()
                if line:
                    # Parse the line
                    parts = line.split(maxsplit=2)
                    if len(parts) >= 3:
                        person = Person(parts[0], parts[1], parts[2])
                    elif len(parts) == 2:
                        person = Person(parts[0], parts[1], "")
                    else:
                        person = Person(parts[0] if parts else "000", "", "")
                    
                    print(person)
                    
                    # Store in indexed structure (key = person_id)
                    indexed_data[person.person_id] = person.to_dict()
        
        # Write to output file (simulating indexed file)
        with open(output_file, 'w') as file_out:
            json.dump(indexed_data, file_out, indent=2)
        
        print(f"\nData written to {output_file}")
    
    except FileNotFoundError:
        print(f"Error: File {input_file} not found")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == '__main__':
    main()