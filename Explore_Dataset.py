import pandas as pd

# STEP 1: Load the dataset
df = pd.read_csv("D:\python\STmira\Sem 02\Python\CareerAI_path\Careerpath.csv")

print("===================================")
print("       CAREERPATH AI")
print("       DATASET EXPLORATION")
print("===================================")


# STEP 2: Display the complete dataset
print("\n1. COMPLETE CAREER DATASET")
print(df.to_string(index=False))


# STEP 3: Display dataset shape
print("\n2. DATASET SHAPE")
print("Rows and Columns:", df.shape)


# STEP 4: Display column names
print("\n3. COLUMN NAMES")
print(df.columns.tolist())


# STEP 5: Display first 5 records
print("\n4. FIRST 5 CAREER RECORDS")
print(df.head())


# STEP 6: Check missing values
print("\n5. MISSING VALUES")
print(df.isnull().sum())


# STEP 7: Display dataset information
print("\n6. DATASET INFORMATION")
df.info()


# STEP 8: Display all career names
print("\n7. ALL CAREER NAMES")
print(df["career_name"].tolist())


# STEP 9: Display unique career categories
print("\n8. CAREER CATEGORIES")
print(df["category"].unique())


# STEP 10: Count careers in each category
print("\n9. CAREER COUNT BY CATEGORY")
print(df["category"].value_counts())


# STEP 11: Search for a particular career
print("\n10. SEARCH FOR DATA ANALYST")
result = df[df["career_name"] == "Data Analyst"]
print(result)


print("\n===================================")
print("   DATASET EXPLORATION COMPLETED!")
print("===================================")
