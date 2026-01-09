import pandas as pd
import matplotlib.pyplot as plt


csv_data = """Name,Maths,Physics,Chemistry,English
Aman,78,85,80,75
Riya,88,90,92,85
Ankit,65,70,68,72
Neha,92,88,90,91
"""


with open("marks.csv", "w") as file:
    file.write(csv_data)

print("CSV file created successfully.\n")


data = pd.read_csv("marks.csv")

print("Student Marks Data:\n")
print(data)


subjects = ["Maths", "Physics", "Chemistry", "English"]

print("\nSubject-wise Analysis:\n")
for subject in subjects:
    avg = data[subject].mean()
    maximum = data[subject].max()
    minimum = data[subject].min()

    print(f"{subject}:")
    print(f"  Average = {avg}")
    print(f"  Maximum = {maximum}")
    print(f"  Minimum = {minimum}\n")


data.set_index("Name")[subjects].plot(kind="bar")

plt.title("Student Marks Comparison")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.legend(title="Subjects")
plt.tight_layout()
plt.show()
