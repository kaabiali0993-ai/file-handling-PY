import csv

try:
    csv_path = r"C:\Users\Mehrad\Desktop\Python\p-advanced\P-advanced.csv"
    with open(csv_path, 'r') as csv_file:
        csv_reader = csv.reader(csv_file)
        for row in csv_reader:
            print(row[1])
except FileNotFoundError:
    print(f"Error: the file at {csv_path} was not found.")
except Exception as e:
    print(f"An error occurred: {e}")
