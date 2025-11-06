# mongo-im

## Excel Roll Number Populator

A Python script to populate roll numbers from one Excel file into another by matching names.

### Features
- Matches names between two Excel files
- Populates roll numbers automatically
- Shows matching statistics
- Handles whitespace in names
- Reports unmatched names for review

### Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

### Usage

1. **Place your Excel files** in the project directory or note their paths

2. **Edit the script** `populate_roll_numbers.py` to configure:
   - File paths (FILE1, FILE2, OUTPUT)
   - Column names (FILE1_NAME_COL, FILE2_NAME_COL, etc.)

3. **Run the script**:
```bash
python populate_roll_numbers.py
```

### Configuration Example

In `populate_roll_numbers.py`, modify these variables:

```python
FILE1 = "students.xlsx"           # File to be populated
FILE2 = "roll_numbers.xlsx"       # File with roll numbers
OUTPUT = "students_updated.xlsx"  # Output file

FILE1_NAME_COL = "Name"           # Name column in file1
FILE2_NAME_COL = "Student Name"   # Name column in file2
FILE2_ROLL_COL = "Roll Number"    # Roll number column in file2
FILE1_ROLL_COL = "Roll Number"    # Where to add roll numbers in file1
```

### Example

If you have:
- **File 1** (students.xlsx): Names only
- **File 2** (master_list.xlsx): Names and Roll Numbers

The script will create a new file with roll numbers populated for matching names.

---

Some mongo scripts to store
