n = int(input("Enter number of records: "))
data = []

data.append(["Name","Age","City"])

for i in range(n):
    print(f"\nEnter details for record {i+1}:")
    name=str(input("Name: "))
    age=int(input("Age: "))
    city=str(input("City: "))
    data.append([name,age,city])

with open("manual_output.txt","w") as file:
    for row in data:
        file.write('\t'.join(map(str, row)) + '\n')
print("\nData saved to 'manual_output.txt' in tab - separarted text format.")
