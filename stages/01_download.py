import os
import requests

def download_file(url, output_path):
    response = requests.get(url, stream=True)
    response.raise_for_status()
    with open(output_path, 'wb') as f:
        for chunk in response.iter_content(chunk_size=8192):
            f.write(chunk)

if __name__ == "__main__":
    url = "http://doc.ml.tu-berlin.de/toxbenchmark/Mutagenicity_N6512.csv"
    output_dir = "download"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "Mutagenicity_N6512.csv")
    
    print(f"Downloading {url} to {output_path}...")
    download_file(url, output_path)
    print("Download complete.")
