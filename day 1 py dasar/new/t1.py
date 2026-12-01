import pandas as pd


data_nilai = [90, 85, 78, 92, 88] 
print(data_nilai[0])
print(sum(data_nilai))
print(sorted(data_nilai))

#data frame
data_diri = {
    "nama": ["Maliq", "Alya", "Rizky", "Dewi", "Budi"],
    "umur": [20, 22, 20, 21, 23]
}
df = pd.DataFrame(data_diri)
print(df[df["umur"] > 20]) 
print(df.sort_values("umur", ascending=False))