# COBOL to Python Examples

This directory contains Python equivalents of the COBOL examples found in the `examples` directory. Each Python file demonstrates the same functionality as its corresponding COBOL counterpart, adapted to Python syntax and conventions.

## Directory Structure

### Basic Examples (`basic/`)
- `01_hello_world.py` - Simple "Hello World" program
- `02_variables.py` - Variable declarations and data types
- `03_add.py` - Addition operations
- `04_subtract.py` - Subtraction operations
- `05_multiply.py` - Multiplication operations
- `06_divide.py` - Division operations with remainder
- `07_compute.py` - Complex mathematical computations
- `08_redefines.py` - Data structure redefinition (using classes)
- `09_rename.py` - Variable renaming and aliasing
- `10_copybook.py` - Using external data structures (imports)

### Control Flow Examples (`control/`)
- `01_if.py` - Conditional statements and level 88 conditions
- `02_loops.py` - Basic loop structures and paragraph execution
- `03_more_loops.py` - Advanced loop types (PERFORM variations)
- `04_goto.py` - Goto statements and computed goto

### File Operations (`file/`)
- `01_read.py` - Sequential file reading
- `02_write.py` - Indexed file writing with JSON persistence
- `03_rewrite.py` - Record modification in indexed files
- `04_start_and_delete.py` - Record positioning and deletion

### String Operations (`string/`)
- `01_inspect.py` - String analysis and character replacement
- `02_concatenation.py` - String concatenation with delimiters
- `03_split.py` - String splitting and parsing

### Subroutines (`subroutines/`)
- `01_call_subroutine.py` - Subroutine definition
- `01_call_main.py` - Calling subroutines with parameters

### Sorting (`sorting/`)
- `01_sort.py` - File sorting by key fields

### Database Operations (`database/mariadb/`)
- `01_select.py` - Database SELECT operations
- `02_insert_update.py` - INSERT and UPDATE operations
- `03_delete.py` - DELETE operations
- `04_ddl.py` - Data Definition Language (CREATE/DROP TABLE)
- `requirements.txt` - Database connectivity dependencies

### Mainframe Examples (`mainframe/basic/`)
- `01_hello_world.py` - Mainframe-style "Hello World"

### Copybooks (`copybooks/`)
- `sample_data_row.py` - Data structure definition (equivalent to .cpy files)

### Miscellaneous
- `motto.py` - Creative syntax demonstration

## Key Conversion Patterns

### Data Types
- COBOL `PIC 9(n)` → Python `int`
- COBOL `PIC X(n)` → Python `str` with padding/truncation
- COBOL `PIC S9(n)V9(m)` → Python `float` or `Decimal`

### Control Structures
- COBOL `IF...END-IF` → Python `if...elif...else`
- COBOL `PERFORM...TIMES` → Python `for range()`
- COBOL `PERFORM...UNTIL` → Python `while`
- COBOL `GO TO` → Python function calls

### File Operations
- COBOL sequential files → Python file I/O
- COBOL indexed files → Python dictionaries with JSON persistence
- COBOL record structures → Python classes

### Database Operations
- COBOL embedded SQL → Python mysql-connector-python
- COBOL cursors → Python cursor objects
- COBOL host variables → Python variables

### String Operations
- COBOL `INSPECT` → Python string methods (`count()`, `replace()`)
- COBOL `STRING` → Python string concatenation and formatting
- COBOL `UNSTRING` → Python `split()` method

## Running the Examples

### Basic Examples
Most basic examples can be run directly:
```bash
python basic/01_hello_world.py
```

### Database Examples
For database examples, install dependencies first:
```bash
cd database
pip install -r requirements.txt
```

Then ensure MariaDB is running with the test database:
```bash
python mariadb/01_select.py
```

### File Examples
File examples create and manipulate data files:
```bash
python file/01_read.py
python file/02_write.py
python file/03_rewrite.py
```

## Notes

- Python examples maintain the same logical flow as COBOL originals
- Error handling uses Python exceptions instead of COBOL status codes
- File operations use JSON for indexed file simulation
- Database examples require MariaDB setup as per original COBOL examples
- Some COBOL-specific concepts (like REDEFINES) are implemented using Python classes
- Level 88 conditions are implemented as Python functions returning boolean values

## Dependencies

- Python 3.6+
- mysql-connector-python (for database examples)
- Standard Python libraries (json, os, sys, etc.)