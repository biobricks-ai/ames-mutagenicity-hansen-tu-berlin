import pandas as pd
import os
import json
import sys

def test_brick():
    print("Running brick validation...")
    
    # Check parquet
    parquet_path = "brick/data.parquet"
    if not os.path.exists(parquet_path):
        print(f"Error: {parquet_path} does not exist")
        sys.exit(1)
        
    try:
        df = pd.read_parquet(parquet_path)
        print(f"Parquet loaded. Shape: {df.shape}")
        if df.empty:
            print("Error: DataFrame is empty")
            sys.exit(1)
    except Exception as e:
        print(f"Error reading parquet: {e}")
        sys.exit(1)

    # Check metadata files
    required_files = [
        ".bb/brick.jsonld",
        ".bb/provenance.jsonld",
        ".bb/datapackage.json"
    ]
    
    for f in required_files:
        if not os.path.exists(f):
            print(f"Error: Metadata file {f} missing")
            sys.exit(1)
        try:
            with open(f, 'r') as fh:
                json.load(fh)
            print(f"Validated JSON: {f}")
        except json.JSONDecodeError as e:
            print(f"Error parsing JSON {f}: {e}")
            sys.exit(1)

    print("Validation passed!")

if __name__ == "__main__":
    test_brick()
