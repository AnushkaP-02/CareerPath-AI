
import pandas as pd

# STEP 1: Load career dataset
df = pd.read_csv("D:\python\STmira\Sem 02\Python\CareerAI_path\Careerpath.csv")


# STEP 2: Convert text into lists
def convert_to_list(value):
    return [item.strip().lower() for item in value.split("|")]


# STEP 3: Get student information
print("================================")
print("       CAREERPATH AI")
print("   CAREER GUIDANCE SYSTEM")
print("================================")

interests = input("\nEnter your interests (comma separated): ")
subjects = input("Enter your favourite subjects: ")
skills = input("Enter your current skills: ")


# STEP 4: Convert student information into sets
student_interests = set(convert_to_list(interests.replace(",", "|")))
student_subjects = set(convert_to_list(subjects.replace(",", "|")))
student_skills = set(convert_to_list(skills.replace(",", "|")))


# STEP 5: Calculate career matching score
def calculate_score(row):

    career_interests = set(convert_to_list(row["interests"]))
    career_subjects = set(convert_to_list(row["subjects"]))
    career_skills = set(convert_to_list(row["skills"]))

    interest_match = len(student_interests & career_interests)
    subject_match = len(student_subjects & career_subjects)
    skill_match = len(student_skills & career_skills)

    interest_score = (interest_match / len(career_interests)) * 40
    subject_score = (subject_match / len(career_subjects)) * 30
    skill_score = (skill_match / len(career_skills)) * 30

    total_score = interest_score + subject_score + skill_score

    return round(total_score, 2)


# STEP 6: Calculate scores for all careers
df["match_score"] = df.apply(calculate_score, axis=1)

# Sort careers by matching score
df = df.sort_values(
    by="match_score",
    ascending=False
)


# STEP 7: Display top 3 recommendations
print("\n================================")
print("    YOUR TOP 3 CAREER MATCHES")
print("================================")

for index, row in df.head(3).iterrows():

    print("\n--------------------------------")
    print("Career:", row["career_name"])
    print("Category:", row["category"])
    print("Match Score:", row["match_score"], "%")

    print("\nCareer Description:")
    print(row["description"])

    # Get career skills
    career_skills = set(convert_to_list(row["skills"]))

    # Find matching skills
    matched_skills = student_skills & career_skills

    # Find skills to develop
    missing_skills = career_skills - student_skills

    print("\nSkills You Already Have:")
    if matched_skills:
        print(", ".join(sorted(matched_skills)))
    else:
        print("No direct skill matches yet.")

    print("\nSkills To Develop:")
    if missing_skills:
        print(", ".join(sorted(missing_skills)))
    else:
        print("All listed skills matched!")

    print("\nSuggested Learning Activity:")
    print(row["learning"])


# STEP 8: Finish
print("\n================================")
print(" THANK YOU FOR USING CAREERPATH AI")
print("================================")
