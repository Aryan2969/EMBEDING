
import pandas as pd

def load_excel(file_path):
    data = pd.read_excel(file_path)
    return data.to_string(index=False)

text = load_excel("data/company_data.xlsx")
print(text)
