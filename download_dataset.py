import os
import urllib.request

dest = os.path.join(os.getcwd(), "dataset")
os.makedirs(dest, exist_ok=True)

base = "https://archive.ics.uci.edu/ml/machine-learning-databases/adult"
urls = {
    "adult.data" : base + "/adult.data",
    "adult.test" : base + "/adult.test",
    "adult.names" : base + "/adult.names",
    "old.adult.names" : base + "/old.adult.names",
    "Index" : base + "/Index"
}

for filename, url in urls.items():
    print(f"Downloading {filename} ...")
    urllib.request.urlretrieve(url, f"dataset/{filename}")

print("Download complete!")

