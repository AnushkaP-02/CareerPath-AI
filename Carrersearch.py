
import pandas as pd

# Load career dataset
df = pd.read_csv("D:\python\STmira\Sem 02\Python\CareerAI_path\Careerpath.csv")

print("================================")
print("       CAREERPATH AI")
print("        CAREER SEARCH")
print("================================")

# Display available careers
print("\nAvailable Careers:")

for career in df["career_name"]:
    print("-", career)

# Ask the student to search
search_name = input(
    "\nEnter the career you want to explore: "
).strip()

# Search for the career
result = df[
    df["career_name"].str.lower() == search_name.lower()
]

# Display career information
if result.empty:

    print("\nSorry! Career not found.")
    print("Please check the career name and try again.")

else:

    career = result.iloc[0]

    print("\n================================")
    print("       CAREER INFORMATION")
    print("================================")

    print("\nCareer:", career["career_name"])
    print("Category:", career["category"])

    print("\nDescription:")
    print(career["description"])

    print("\nRequired Subjects:")
    print(career["subjects"].replace("|", ", "))

    print("\nImportant Skills:")
    print(career["skills"].replace("|", ", "))

    print("\nSuggested Learning Activity:")
    print(career["learning"])

print("\nThank you for using CareerPath AI!")
