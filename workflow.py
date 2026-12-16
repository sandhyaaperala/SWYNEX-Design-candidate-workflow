
import pandas as pd
import shutil
import os

# Original input file
input_file = "input/practice-data.csv"

# Separate working copy
working_file = "working/practice-data-working.csv"

# Check whether the original file exists
if not os.path.exists(input_file):
    print("Error: practice-data.csv not found!")
else:

    # Create working copy without overwriting an existing one
    if not os.path.exists(working_file):
        shutil.copy2(input_file, working_file)
        print("Working copy created successfully!")
    else:
        print("Working copy already exists. Original preserved.")

    # Read original CSV
    data = pd.read_csv(input_file)

    # Inspect the data
    print("\nTOTAL RECORDS:")
    print(len(data))

    print("\nCOLUMN NAMES:")
    print(data.columns.tolist())

    print("\nFIRST FIVE RECORDS:")
    print(data.head())

    print("\nMISSING VALUES:")
    print(data.isnull().sum())

    print("\nAPPLICATION STATUS COUNTS:")
    print(data["status"].value_counts(dropna=False))
