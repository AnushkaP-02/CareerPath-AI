
import pandas as pd

# Load career dataset
df = pd.read_csv("D:\python\STmira\Sem 02\Python\CareerAI_path\Careerpath.csv")

print("====================================")
print("          CAREERPATH AI")
print("       LEARNING ROADMAP")
print("====================================")

# Display available careers
print("\nAvailable Careers:")

for career in df["career_name"]:
    print("-", career)

# Get career choice
choice = input(
    "\nEnter the career you want to prepare for: "
).strip()

# Find selected career
result = df[
    df["career_name"].str.lower() == choice.lower()
]

if result.empty:

    print("\nCareer not found. Please try again.")

else:

    career = result.iloc[0]

    # Get required skills
    required_skills = [
        skill.strip()
        for skill in career["skills"].split("|")
    ]

    print("\n====================================")
    print("       YOUR LEARNING ROADMAP")
    print("====================================")

    print("\nSelected Career:", career["career_name"])

    print("\nSTEP 1: Understand the Career")
    print(career["description"])

    print("\nSTEP 2: Learn Important Skills")

    for number, skill in enumerate(required_skills, start=1):
        print(number, ".", skill)

    print("\nSTEP 3: Try This Learning Activity")
    print(career["learning"])

    print("\nSTEP 4: Keep Practising")
    print("Practise your skills regularly.")
    print("Work on small beginner-friendly projects.")
    print("Explore more about your chosen career.")

    print("\n====================================")
    print("       ROADMAP COMPLETED")
    print("====================================")
