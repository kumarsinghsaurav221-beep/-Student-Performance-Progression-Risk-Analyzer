import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("students.csv")

# ---------------- Gender Count ----------------
gender = df["gender"].value_counts()

plt.bar(gender.index, gender.values)
plt.title("Gender Count")
plt.xlabel("Gender")
plt.ylabel("Number of Students")
plt.show()

# -------- Parental Education vs Scores --------
edu = df.groupby("parental level of education")[[
    "math score", "reading score", "writing score"
]].mean()

plt.imshow(edu)
plt.colorbar()
plt.xticks(range(3), edu.columns)
plt.yticks(range(len(edu)), edu.index)
plt.title("Parental Education vs Student Scores")
plt.show()

# -------- Test Preparation vs Scores --------
prep = df.groupby("test preparation course")[[
    "math score", "reading score", "writing score"
]].mean()

plt.imshow(prep)
plt.colorbar()
plt.xticks(range(3), prep.columns)
plt.yticks(range(len(prep)), prep.index)
plt.title("Test Preparation Course vs Scores")
plt.show()

# -------- Test Preparation Count --------
prep_count = df["test preparation course"].value_counts()

plt.bar(prep_count.index, prep_count.values)
plt.title("Test Preparation Course Count")
plt.xlabel("Course")
plt.ylabel("Students")
plt.show()

# -------- Parental Education Count --------
parent = df["parental level of education"].value_counts()

plt.bar(parent.index, parent.values)
plt.xticks(rotation=45)
plt.title("Parental Education Distribution")
plt.show()

# -------- Race / Ethnicity Count --------
race = df["race/ethnicity"].value_counts()

plt.bar(race.index, race.values)
plt.title("Race / Ethnicity Distribution")
plt.show()
