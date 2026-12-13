
import pandas as pd

# Load career dataset
df = pd.read_csv("D:\python\STmira\Sem 02\Python\CareerAI_path\Careerpath.csv")

print("====================================")
print("       CAREERPATH AI")
print("          CAREER EXPLORER")
print("====================================")

# Display available career categories
print("\nAvailable Career Categories:")

categories = df["category"].unique()

for category in categories:
    print("-", category)


# Ask user to select a category
selected_category = input(
    "\nEnter a career category: "
).strip()

# Filter careers by category
category_data = df[
    df["category"].str.lower() == selected_category.lower()
]

if category_data.empty:

    print("\nNo careers found in this category.")

else:

    print("\nCareers in", selected_category)

    for index, row in category_data.iterrows():

        print("\n------------------------------------")
        print("Career:", row["career_name"])
        print("Description:", row["description"])
        print("Subjects:", row["subjects"].replace("|", ", "))
        print("Skills:", row["skills"].replace("|", ", "))
        print("Learning Activity:", row["learning"])

print("\n====================================")
print("Thank you for exploring careers!")
print("====================================")
