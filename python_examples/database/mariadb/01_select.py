#!/usr/bin/env python3
"""
Python equivalent of COBOL 01_select.cbl
Original COBOL program demonstrates database SELECT operations using embedded SQL
This Python version uses mysql-connector-python for MariaDB connectivity
"""

import mysql.connector
from mysql.connector import Error

class King:
    def __init__(self, king_id=0, name="", year_of_birth=0, year_of_death=0, reign_year_start=0, reign_year_end=0):
        self.king_id = king_id
        self.name = name.ljust(50)[:50]
        self.year_of_birth = year_of_birth
        self.year_of_death = year_of_death
        self.reign_year_start = reign_year_start
        self.reign_year_end = reign_year_end
    
    def __str__(self):
        return f"{self.king_id:>10} | {self.name} | {self.year_of_birth:>4} | {self.year_of_death:>4} | {self.reign_year_start:>4} | {self.reign_year_end:>4}"

def sqlstate_check(cursor):
    """Equivalent to COBOL SQLSTATE-CHECK copybook"""
    # In Python with mysql-connector, exceptions are raised automatically
    # This function is kept for compatibility with COBOL structure
    pass

def main():
    connection = None
    cursor = None
    
    try:
        # Connection string equivalent to COBOL CONNECT TO
        connection = mysql.connector.connect(
            host='10.0.1.2',
            port=3306,
            database='coboldb',
            user='cobolusr',
            password='cobolExamplePassword'
        )
        
        if connection.is_connected():
            cursor = connection.cursor()
            
            # Equivalent to COBOL DECLARE CURSOR and SELECT
            query = """
                SELECT id, name, year_of_birth, year_of_death, 
                       reign_year_start, reign_year_end 
                FROM kings_of_poland
            """
            
            cursor.execute(query)
            
            # Equivalent to COBOL FETCH loop
            for row in cursor:
                king = King(
                    king_id=row[0],
                    name=row[1],
                    year_of_birth=row[2],
                    year_of_death=row[3],
                    reign_year_start=row[4],
                    reign_year_end=row[5]
                )
                print(king)
    
    except Error as e:
        print(f"Database error: {e}")
    
    finally:
        # Equivalent to COBOL CONNECT RESET
        if cursor:
            cursor.close()
        if connection and connection.is_connected():
            connection.close()

if __name__ == '__main__':
    main()