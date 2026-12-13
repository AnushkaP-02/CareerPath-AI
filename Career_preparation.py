
import pandas as pd

# STEP 1: Load the career dataset
df = pd.read_csv("D:\python\STmira\Careerpath.csv")

print("CAREERPATH AI")
print("DATA PREPARATION")
print("-----------------------------")

# STEP 2: Convert text into lists
df["interests"] = df["interests"].str.split("|")
df["subjects"] = df["subjects"].str.split("|")
df["skills"] = df["skills"].str.split("|")

# STEP 3: Display career names
print("\nCAREER NAMES")
print(df["career_name"].tolist())

# STEP 4: Display interests of first career
print("\nINTERESTS OF FIRST CAREER")
print(df.loc[0, "interests"])

# STEP 5: Display subjects of first career
print("\nSUBJECTS OF FIRST CAREER")
print(df.loc[0, "subjects"])

# STEP 6: Display skills of first career
print("\nSKILLS OF FIRST CAREER")
print(df.loc[0, "skills"])

# STEP 7: Display prepared dataset
print("\nPREPARED DATASET")
print(df[["career_name", "interests", "subjects", "skills"]].to_string(index=False))

# STEP 8: Check dataset size
print("\nDATASET SHAPE")
print(df.shape)

print("\nDATA PREPARATION COMPLETED!")
