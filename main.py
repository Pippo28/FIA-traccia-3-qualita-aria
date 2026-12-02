import csv


def read_data(file_path):
    data = []

    with open(file_path, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            row["pm10"] = int(row["pm10"])
            data.append(row)

    return data

if __name__ == "__main__":
    data = read_data("data/test_small.csv")

    print(len(data))
    print(data[0])