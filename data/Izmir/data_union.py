import pandas as pd
import os

data_files = os.listdir()
all_data = []
for data_file in data_files:
    if "csv" in data_file:
        tmp_data = pd.read_csv(data_file, sep=',', skiprows=2)
        if isinstance(all_data, list):
            all_data = tmp_data
        else:
            all_data = pd.concat([all_data, tmp_data])

all_data.to_csv("./all_solar_data.csv", index=False)
