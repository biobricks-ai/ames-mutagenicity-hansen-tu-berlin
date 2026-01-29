import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq
import os

def clean_column_name(col):
    return col.strip().lower().replace(" ", "_").replace("-", "_").replace(".", "")

if __name__ == "__main__":
    input_path = "download/Mutagenicity_N6512.csv"
    output_dir = "brick"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "data.parquet")

    print(f"Reading {input_path}...")
    # The dataset is a CSV. 
    df = pd.read_csv(input_path)
    
    # Clean column names
    df.columns = [clean_column_name(c) for c in df.columns]
    
    print("Columns found:", df.columns.tolist())
    
    # Ensure directory exists
    os.makedirs(output_dir, exist_ok=True)
    
    print(f"Writing to {output_path}...")
    table = pa.Table.from_pandas(df)
    pq.write_table(table, output_path)
    print("Build complete.")
