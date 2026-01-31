import pandas as pd

n= int(input("Enter number of records: "))
data = []
data.append(["Index", "Name", "Age", "City"])

for i in range(n):
    print(f"\nEnter details for record {i+1}:")
    name = input("Name: ")
    age = int(input("Age: "))
    city = input("City: ")
    data.append([i,name, age, city])
with open("manual_output.txt", "w") as file:
    for row in data:
        file.write('\t'.join(map(str, row)) + '\n')
print("\nData saved to 'file.txt' in tab-separated text format.")
