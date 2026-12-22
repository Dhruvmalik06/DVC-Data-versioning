import pandas as pd
import os

data = {"Name": ['Alice', 'Bob', 'Charlie'],
        "Age" : [25, 30, 45],
        "City" : ["Delhi", "Mumbai", "Banglore"]
        }

df = pd.DataFrame(data)

#adding a new row to df for v2
new_row_loc = {"Name": 'Ronnie', "Age": 20, "City": 'City1'}
df.loc[len(df.index)] = new_row_loc

# adding the another row to df
new_row_loc2 = {"Name" : 'Dhruv', "Age": 30, "city": 'Manglore'}
df.loc[len(df.index)] = new_row_loc2

data_dir = 'data'
os.makedirs(data_dir, exist_ok = True)

file_path = os.path.join(data_dir, 'sample_data.csv')

df.to_csv(file_path, index=False)

print("CSV file saved to {file_path}")

# now after this coming to the part of DVC

