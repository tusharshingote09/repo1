import pandas as pd

input_file = "Sample_Data.csv"
try:
    data = pd.read_csv(input_file)
    print("Data read Sucessfully:\n")
    print(data)
    output_file = "output_data.txt"
    data.to_csv(output_file,sep='\t',index=True)
    print(f"\nData saved to '{output_file}' in text format.")
except FileNotFoundError:
    print(f"Error:File'{input_file}' not found. Please check the file location.")
