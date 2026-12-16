
import os

file_path = "input/missing-data.csv"

if not os.path.exists(file_path):
    print("T02: PASS - Missing input file detected")
else:
    print("T02: FAIL - File unexpectedly exists")