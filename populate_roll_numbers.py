#!/usr/bin/env python3
"""
Script to populate roll numbers from one Excel file into another by matching names.
"""

import pandas as pd
import sys
from pathlib import Path


def populate_roll_numbers(
    file1_path: str,
    file2_path: str,
    output_path: str,
    file1_name_column: str = "Name",
    file2_name_column: str = "Name",
    file2_roll_column: str = "Roll Number",
    file1_roll_column: str = "Roll Number"
):
    """
    Populate roll numbers from file2 into file1 by matching names.

    Args:
        file1_path: Path to the first Excel file (to be populated)
        file2_path: Path to the second Excel file (contains roll numbers)
        output_path: Path where the output file should be saved
        file1_name_column: Column name containing names in file1
        file2_name_column: Column name containing names in file2
        file2_roll_column: Column name containing roll numbers in file2
        file1_roll_column: Column name where roll numbers should be added in file1
    """

    print(f"Reading {file1_path}...")
    df1 = pd.read_excel(file1_path)

    print(f"Reading {file2_path}...")
    df2 = pd.read_excel(file2_path)

    print(f"\nFile 1 columns: {list(df1.columns)}")
    print(f"File 1 shape: {df1.shape}")
    print(f"\nFile 2 columns: {list(df2.columns)}")
    print(f"File 2 shape: {df2.shape}")

    # Verify required columns exist
    if file1_name_column not in df1.columns:
        raise ValueError(f"Column '{file1_name_column}' not found in file1. Available columns: {list(df1.columns)}")

    if file2_name_column not in df2.columns:
        raise ValueError(f"Column '{file2_name_column}' not found in file2. Available columns: {list(df2.columns)}")

    if file2_roll_column not in df2.columns:
        raise ValueError(f"Column '{file2_roll_column}' not found in file2. Available columns: {list(df2.columns)}")

    # Create a mapping dictionary from file2: name -> roll number
    print(f"\nCreating name to roll number mapping...")
    # Strip whitespace and handle case sensitivity
    roll_number_map = dict(zip(
        df2[file2_name_column].str.strip(),
        df2[file2_roll_column]
    ))

    print(f"Found {len(roll_number_map)} unique names in file2")

    # Strip whitespace from names in file1
    df1[file1_name_column] = df1[file1_name_column].str.strip()

    # Map roll numbers to file1
    print(f"\nPopulating roll numbers...")
    df1[file1_roll_column] = df1[file1_name_column].map(roll_number_map)

    # Report matching statistics
    matched = df1[file1_roll_column].notna().sum()
    total = len(df1)
    print(f"\nMatched {matched} out of {total} names ({matched/total*100:.1f}%)")

    # Show unmatched names if any
    unmatched = df1[df1[file1_roll_column].isna()]
    if len(unmatched) > 0:
        print(f"\nWarning: {len(unmatched)} names could not be matched:")
        for name in unmatched[file1_name_column].head(10):
            print(f"  - {name}")
        if len(unmatched) > 10:
            print(f"  ... and {len(unmatched) - 10} more")

    # Save the result
    print(f"\nSaving result to {output_path}...")
    df1.to_excel(output_path, index=False)
    print("Done!")

    return df1


if __name__ == "__main__":
    # Example usage - modify these paths and column names as needed

    # Default configuration
    FILE1 = "file1.xlsx"  # File to be populated
    FILE2 = "file2.xlsx"  # File with roll numbers
    OUTPUT = "file1_with_roll_numbers.xlsx"

    FILE1_NAME_COL = "Name"
    FILE2_NAME_COL = "Name"
    FILE2_ROLL_COL = "Roll Number"
    FILE1_ROLL_COL = "Roll Number"

    # Check if files exist
    if not Path(FILE1).exists():
        print(f"Error: {FILE1} not found!")
        print("\nUsage:")
        print("  1. Place your Excel files in this directory")
        print("  2. Edit this script to set the correct file paths and column names")
        print("  3. Run: python populate_roll_numbers.py")
        sys.exit(1)

    if not Path(FILE2).exists():
        print(f"Error: {FILE2} not found!")
        sys.exit(1)

    # Run the population
    populate_roll_numbers(
        file1_path=FILE1,
        file2_path=FILE2,
        output_path=OUTPUT,
        file1_name_column=FILE1_NAME_COL,
        file2_name_column=FILE2_NAME_COL,
        file2_roll_column=FILE2_ROLL_COL,
        file1_roll_column=FILE1_ROLL_COL
    )
