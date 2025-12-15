import os
import pandas as pd
import math

aws_folder = "AWS"
gcp_folder = "GCP"

TOLERANCE = 0.01   # adjust if needed


def values_equal(a, b):
    """Compare with tolerance for numbers, exact for strings."""
    if pd.isna(a) and pd.isna(b):
        return True

    # If both are numeric → compare with tolerance
    if isinstance(a, (int, float)) and isinstance(b, (int, float)):
        return abs(a - b) < TOLERANCE

    # Otherwise → compare exact
    return a == b

def compare_excels(file1, file2):
    df1 = pd.read_excel(file1)
    df2 = pd.read_excel(file2)

    print(f"\nComparing: {os.path.basename(file1)} vs {os.path.basename(file2)}")

    cols1 = set(df1.columns)
    cols2 = set(df2.columns)

    # Columns present only in AWS or only in GCP
    only_in_aws = cols1 - cols2
    only_in_gcp = cols2 - cols1

    if only_in_aws:
        print("⚠ Columns missing in GCP file:", only_in_gcp)

    if only_in_gcp:
        print("⚠ Columns missing in AWS file:", only_in_aws)

    # Compare only COMMON columns
    common_cols = sorted(list(cols1 & cols2))

    max_rows = max(df1.shape[0], df2.shape[0])
    differences = []

    for row in range(max_rows):
        for col in common_cols:

            val1 = df1[col].iloc[row] if row < len(df1) else None
            val2 = df2[col].iloc[row] if row < len(df2) else None

            if not values_equal(val1, val2):
                differences.append([row, col, val1, val2])

    if not differences:
        print("✅ No differences found (after tolerance check)")
    else:
        print("❌ Differences:")
        for row, col, aws_v, gcp_v in differences:
            print(f"Row {row}, Column '{col}'")
            print(f"   AWS = {aws_v}")
            print(f"   GCP = {gcp_v}")
            print("-" * 40)

aws_files = sorted([f for f in os.listdir(aws_folder) if f.endswith('.xlsx')])
gcp_files = sorted([f for f in os.listdir(gcp_folder) if f.endswith('.xlsx')])

for i in range(len(aws_files)):
    compare_excels(
        os.path.join(aws_folder, aws_files[i]),
        os.path.join(gcp_folder, gcp_files[i])
    )
