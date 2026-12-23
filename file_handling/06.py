import csv

with open("file_handling/info.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow(["Name", "Age", "City"])
    writer.writerow(["Ali", 17, "Multan"])
    writer.writerow(["Hamza", 24, "Islamabad"])
    writer.writerow(["Noor", 31, "Lahor"])