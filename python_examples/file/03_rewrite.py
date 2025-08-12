#!/usr/bin/env python3
"""
Python equivalent of COBOL 03_rewrite.cbl
Original COBOL program rewrites records in an indexed file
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
        
        # Rewrite all records (change surname to 'RODO anon.')
        for person_id, person_data in indexed_data.items():
            person_data['surname'] = 'RODO anon.'
            print(f"Updated: {person_id} {person_data['name']} {person_data['surname']}")
        
        # Write back to file
        with open(output_file, 'w') as file:
            json.dump(indexed_data, file, indent=2)
        
        print(f"\nAll records updated in {output_file}")
    
    except FileNotFoundError:
        print(f"Error: File {output_file} not found")
    except json.JSONDecodeError:
        print(f"Error: Invalid JSON in {output_file}")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == '__main__':
    main()