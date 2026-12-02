# File: homework2.py

# Your file path should look like:
# python_decal_fa25/yourname/homework2/homework2.py

# Questions (Answer these in the homework2.py file as comments):

# 1) What’s the difference between Git, GitHub, and Git Bash?

# 2) What’s the difference between the terminal and the command line?

# 3) How does Windows PowerShell differ from Git Bash?

# 4) What’s the difference between Anaconda, conda, and Python?

# 5) What is VS Code? 

# 6) What is a Jupyter Notebook? How is it different from Jupyter Lab?

# 7) What does ~/ mean?

# 8) What’s the difference between an absolute path and a relative path?

# 9) Imagine you're in your "yourname" repo. Write the absolute and relative paths to "course_assignments/homework2".

# 10) What command lets you move from "course_assignments/homework2/" to "course_assignments/"?

# 11) What would rm ./ do in your current directory? (Don’t try it!)

# 12) What do the following commands do?
# git add
# git commit
# git push

# 13) What's the difference between "git add ." and "git add <file>"?

# 14) What do "git status" and "git log -1" do?

# 15) What’s the difference between cloning a repository and pulling from it?

# 16) What has been your most frustrating bug or error in this class so far? How did you troubleshoot or fix it?

# 17) What’s a question you still have? What’s something you’re confused about?

# 18) Tell me a fun fact!

# 19) Print your favorite math expression you've learned in Python so far. 
# (Hint: Use print() and add a comment explaining what it does.)


import numpy as np
import pandas as pd

# 1. Load your data (replace with your actual filename and column names)
# Example assumes columns: 'star_name', 'a_au' (semi-major axis in AU), 'P_yr' (period in years)
data = pd.read_csv("galactic_center_stars.csv")

# 2. Define constants in SI units
G = 6.67430e-11          # Gravitational constant (m^3 kg^-1 s^-2)
AU_TO_M = 1.4959787e11   # Meters in 1 AU
YR_TO_S = 3.15576e7      # Seconds in 1 Julian year
M_SUN = 1.98847e30       # Mass of the Sun in kg

# 3. Convert columns to SI units
a_m = data["a_au"] * AU_TO_M
P_s = data["P_yr"] * YR_TO_S

# 4. Apply Newton's version of Kepler's Third Law: M = (4 * pi^2 * a^3) / (G * P^2)
data["mass_kg"] = (4 * np.pi**2 * a_m**3) / (G * P_s**2)
data["mass_solar"] = data["mass_kg"] / M_SUN

# 5. Print results and the average mass across all stars
print(data[["star_name", "mass_solar"]])
mean_mass = data["mass_solar"].mean()
std_mass = data["mass_solar"].std()

print(f"\nEstimated Black Hole Mass: {mean_mass:.2e} +/- {std_mass:.2e} Solar Masses")
