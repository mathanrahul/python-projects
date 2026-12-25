import csv

file_name = input("Enter CSV file name: ")

try:
    with open(file_name, newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        rows = list(reader)

    print("\n--- DATA SUMMARY ---")
    print("Total Records:", len(rows))
    print("Columns:", ", ".join(reader.fieldnames or []))

    for column in reader.fieldnames or []:
        try:
            values = [float(row[column]) for row in rows if row[column].strip()]

            if values:
                print(f"\n{column}")
                print("Total:", sum(values))
                print("Average:", sum(values) / len(values))
                print("Maximum:", max(values))
                print("Minimum:", min(values))

        except ValueError:
            pass

except FileNotFoundError:
    print("CSV file not found.")
