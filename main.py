import csv


def read_data(file_path):
    data = []

    with open(file_path, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            row["pm10"] = int(row["pm10"])
            data.append(row)

    return data

def filter_data(data, start_date, end_date):
    filtered_data = []

    for row in data:
        date = row["date"]

        if start_date and date < start_date:
            continue

        if end_date and date > end_date:
            continue

        filtered_data.append(row)

    return filtered_data

if __name__ == "__main__":
    data = read_data("data/test_small.csv")

    print("Dati originali:", len(data))

    filtered = filter_data(
        data, "2026-10-02", "2026-10-04"
    )

    print("Dati filtrati:", len(filtered))

    for row in filtered:
        print(row)

    assert len(filter_data(data, "", "")) == 15
    assert len(filter_data(data, "2030-01-01", "")) == 0

    print("Test superati")