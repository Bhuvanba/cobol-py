#!/usr/bin/env python3
"""
Python equivalent of COBOL 03_delete.cbl
Original COBOL program demonstrates database DELETE operations using embedded SQL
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
            
            # Count rows before deletion
            cursor.execute("SELECT count(*) FROM kings_of_poland")
            cnt_old = cursor.fetchone()[0]
            print(f"Rows number before deletion: {cnt_old}")
            
            # Set the king name to delete
            king_name = "Rudolf"
            
            # DELETE operation
            delete_query = "DELETE FROM kings_of_poland WHERE name = %s"
            cursor.execute(delete_query, (king_name,))
            connection.commit()
            
            # Count rows after deletion
            cursor.execute("SELECT count(*) FROM kings_of_poland")
            cnt_new = cursor.fetchone()[0]
            print(f"Rows number after deletion: {cnt_new}")
            
            if cnt_new <= cnt_old:
                print("SUCCESS!")
            else:
                print("FAILED!")
    
    except Error as e:
        print(f"Database error: {e}")
        if connection:
            connection.rollback()
    
    finally:
        # Equivalent to COBOL CONNECT RESET
        if cursor:
            cursor.close()
        if connection and connection.is_connected():
            connection.close()

if __name__ == '__main__':
    main()