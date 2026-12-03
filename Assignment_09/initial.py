import csv
from statistics import mean, median
def summarize(filename, column):
    with open(filename, encoding="utf-8") as handle:
        values = [float(row[column]) for row in csv.DictReader(handle)]
    return mean(values), median(values)
