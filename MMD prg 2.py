import pandas as pd
file = "2:/prgmmd2.py.xlsx"
df = pd.read_excel(file)
map = []
for _, row in df.iterrows():
    year = int(row['year'])
    consumption = int(row['consumption'])
    map.append((year, consumption))
print("Mapped outputs:")
print(map)
reducer = {}
for year, consumption in map:
    if year in reducer:
        reducer[year] = max(reducer[year], consumption)
    else:
        reducer[year] = consumption
print("Maximum Electricity Consumption per year:")
for year, consumption in sorted(reducer.items()):
    print(f"Year:{year}, Maximum Consumption:{consumption}")
