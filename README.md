# Student Marks Analysis

## Week 1 – Python for Data Science Basics

A beginner-friendly Data Science project using **Python, Pandas, and NumPy** to explore and analyze student marks.

## Project Objective

The objective of this project is to understand the basics of data analysis using Python. It involves loading a CSV dataset, exploring its structure, checking and handling missing values, and calculating the average, maximum, and minimum scores of students.

## Dataset

**Dataset:** Students Performance in Exams  
**Source:** Kaggle

The dataset contains 1,000 student records and 8 columns:

- Gender
- Race/Ethnicity
- Parental Level of Education
- Lunch
- Test Preparation Course
- Math Score
- Reading Score
- Writing Score

## Tools and Technologies Used

- Python
- Pandas
- NumPy
- VS Code

## Tasks Performed

1. Loaded the CSV dataset using Pandas.
2. Displayed the first five rows using `head()`.
3. Explored the dataset using `info()` and `shape`.
4. Checked column names and data types.
5. Checked for missing values.
6. Performed basic data cleaning by filling missing numerical values with the median and categorical values with the mode, where required.
7. Calculated the average, maximum, and minimum scores for Mathematics, Reading, and Writing.
8. Saved the processed dataset as a new CSV file.

## Results

The dataset contains **1,000 student records and 8 columns**. The analysis produced the following results:

### Dataset Overview

- Total students: 1,000
- Total columns: 8
- Missing values before cleaning: 0
- Missing values after cleaning: 0
- Numerical columns: 3
- Categorical columns: 5

### Subject-wise Score Analysis

| Subject | Average Score | Maximum Score | Minimum Score |
|---|---:|---:|---:|
| Mathematics | 66.089 | 100 | 0 |
| Reading | 69.169 | 100 | 17 |
| Writing | 68.054 | 100 | 10 |

### Key Findings

- Reading had the highest average score (69.169).
- Writing had the second-highest average score (68.054).
- Mathematics had the lowest average score (66.089).
- All three subjects had a maximum score of 100.
- Mathematics had the lowest individual score of 0.
- No missing values were found in the original dataset, so no replacements were required.

## Project Files

- `analysis.py` – Python code used for data analysis.
- `StudentsPerformance.csv` – Original dataset.
- `Cleaned_StudentsPerformance.csv` – Processed dataset.
- `README.md` – Project documentation.

## How to Run the Project

1. Clone or download this repository.
2. Make sure Python is installed.
3. Install the required libraries:

   ```bash
   pip install pandas numpy
   ```

4. Keep `analysis.py` and `StudentsPerformance.csv` in the same folder.
5. Run the Python file:

   ```bash
   python analysis.py
   ```

## Conclusion

The Student Marks Analysis project involved exploring and analyzing student performance using Python, Pandas, and NumPy.

I successfully loaded the CSV dataset, explored its structure, checked for missing values, performed basic data cleaning, and calculated average, maximum, and minimum scores for Mathematics, Reading, and Writing.

Through this project, I gained practical experience in data handling, data exploration, basic data cleaning, and statistical analysis using Python.

---
