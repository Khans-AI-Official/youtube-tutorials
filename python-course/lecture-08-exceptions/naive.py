"""The first try: no error handling at all."""
import csv

rows = []
with open("data/adult_dirty.data", newline="") as f:
    for values in csv.reader(f, skipinitialspace=True):
        rows.append({"age": int(values[0]), "hours": int(values[12])})
print(len(rows), "rows imported")
