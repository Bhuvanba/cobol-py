#!/usr/bin/env python3
"""
Python equivalent of COBOL 04_ddl.cbl
Original COBOL program demonstrates database DDL operations (CREATE/DROP TABLE) using embedded SQL
This Python version uses mysql-connector-python for MariaDB connectivity
"""

import mysql.connector
from mysql.connector import Error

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
            
            # CREATE TABLE operation
            create_table_sql = """
                CREATE TABLE testtable(
                    id INT NOT NULL AUTO_INCREMENT,
                    name VARCHAR(100) NOT NULL,
                    PRIMARY KEY (id)
                )
            """
            
            try:
                cursor.execute(create_table_sql)
                connection.commit()
                print("table testtable created")
            except mysql.connector.Error as e:
                if e.errno == 1050:  # Table already exists error
                    print("Table testtable already exists.")
                else:
                    raise e
            
            # DROP TABLE operation
            drop_table_sql = "DROP TABLE testtable"
            
            cursor.execute(drop_table_sql)
            connection.commit()
            print("table testtable dropped")
            
            # Try to execute the DROP again (will cause an error)
            try:
                cursor.execute(drop_table_sql)
                connection.commit()
            except mysql.connector.Error as e:
                print(f"Expected error when dropping non-existent table: {e}")
    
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