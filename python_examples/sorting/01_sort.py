#!/usr/bin/env python3
"""
Python equivalent of COBOL 01_sort.cbl
Original COBOL program sorts a file by surname and displays the sorted results
"""

import os

class Person:
    def __init__(self, person_id="000", name=" "*16, surname=" "*25):
        self.person_id = person_id
        self.name = name.ljust(16)[:16]
        self.surname = surname.ljust(25)[:25]
    
    def __str__(self):
        return f"{self.person_id}{self.name}{self.surname}"
    
    def __repr__(self):
        return self.__str__()

def main():
    # File paths
    input_file = os.path.join('..', 'SampleData', 'persons.txt')
    output_file = 'sortedOutput.dat'
    
    try:
        # Read input file
        persons = []
        with open(input_file, 'r') as file:
            for line in file:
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
                    persons.append(person)
        
        # Sort by surname (equivalent to SORT F-WORK ON ASCENDING KEY OUT_PERSON-SURNAME)
        persons.sort(key=lambda p: p.surname.strip())
        
        # Write sorted output
        with open(output_file, 'w') as file:
            for person in persons:
                file.write(str(person) + '\n')
        
        print('Finished!')
        
        # Display sorted results
        with open(output_file, 'r') as file:
            for line in file:
                line = line.strip()
                if line:
                    print(line)
    
    except FileNotFoundError:
        print(f"Error: File {input_file} not found")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == '__main__':
    main()