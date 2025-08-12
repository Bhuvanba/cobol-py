#!/usr/bin/env python3
"""
Python equivalent of COBOL 04_start_and_delete.cbl
Original COBOL program starts at a specific key and deletes records
Requires 02_write.py to be executed first to create output.json
"""

import json
import os

def main():
    output_file = 'output.json'
    
    try:
        # Check if file exists
        if not os.path.exists(output_file):
            print(f"Error: {output_file} not found. Please run 02_write.py first.")
            return
        
        # Read the indexed file
        with open(output_file, 'r') as file:
            indexed_data = json.load(file)
        
        # START PERSON-IN KEY IS GREATER THAN 010
        start_key = "010"
        keys_to_delete = []
        
        # Find all keys greater than start_key
        for person_id in sorted(indexed_data.keys()):
            if person_id > start_key:
                person_data = indexed_data[person_id]
                print(f"Removing {person_id} {person_data['name']} {person_data['surname']}")
                keys_to_delete.append(person_id)
        
        # Delete the records
        for key in keys_to_delete:
            del indexed_data[key]
        
        # Write back to file
        with open(output_file, 'w') as file:
            json.dump(indexed_data, file, indent=2)
        
        print(f"\nDeleted {len(keys_to_delete)} records from {output_file}")
    
    except FileNotFoundError:
        print(f"Error: File {output_file} not found")
    except json.JSONDecodeError:
        print(f"Error: Invalid JSON in {output_file}")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == '__main__':
    main()