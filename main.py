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

def print_results(statistics, best_station):
    print("\nStatistiche per stazione:")

    for row in statistics:
        print(f"\nStazione: {row['station']}")
        print(f"PM10 medio: {row['mean_pm10']:.2f}")
        print(f"Numero di superamenti: {row['n_exceedances']}")
        print(f"Superamento medio: {row['mean_excess']:.2f}")

    print(f"\nStazione con maggior numero di superamenti: {best_station}")

def save_results(statistics, output_path):
    fieldnames = [
        "station",
        "mean_pm10",
        "n_exceedances",
        "mean_excess"
    ]

    with open(output_path, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()

        for row in statistics:
            writer.writerow({
                "station": row["station"],
                "mean_pm10": f"{row['mean_pm10']:.2f}",
                "n_exceedances": row["n_exceedances"],
                "mean_excess": f"{row['mean_excess']:.2f}"
            })

    print(f"\nRisultati salvati in: {output_path}")

if __name__ == "__main__":

    statistics = [
        {
            "station": "S01",
            "mean_pm10": 50.0,
            "n_exceedances": 2,
            "mean_excess": 6.0
        },
        {
            "station": "S02",
            "mean_pm10": 58.0,
            "n_exceedances": 3,
            "mean_excess": 15.0
        },
        {
            "station": "S03",
            "mean_pm10": 40.0,
            "n_exceedances": 0,
            "mean_excess": 0.0
        }
    ]

    best_station = "S02"

    print_results(statistics, best_station)
    save_results(statistics, "test_output.csv")