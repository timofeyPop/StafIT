import argparse
import csv
from collections import defaultdict
from statistics import mean
from pathlib import Path

from tabulate import tabulate


def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument("--files", nargs="+", required=True)
    parser.add_argument("--report", required=True)
    return parser.parse_args()


def load_data(files):
    data = []

    for file in files:
        path = Path(file)

        if not path.exists():
            raise FileNotFoundError(f"File not found: {file}")

        with path.open(encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                data.append(row)

    return data


def average_gdp_report(data):
    gdp_by_country = defaultdict(list)

    for row in data:
        country = row["country"]
        gdp = float(row["gdp"])
        gdp_by_country[country].append(gdp)

    result = []

    for country, values in gdp_by_country.items():
        avg = mean(values)
        result.append([country, round(avg, 2)])

    result.sort(key=lambda x: x[1], reverse=True)

    return result


def main():
    args = parse_args()

    if args.report != "average-gdp":
        raise ValueError("Only 'average-gdp' report is supported")

    data = load_data(args.files)

    result = average_gdp_report(data)

    print(tabulate(result, headers=["Country", "Average GDP"], tablefmt="grid"))


if __name__ == "__main__":
    main()
