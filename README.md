# Employee Data Analysis — Python Project

This is a small data analysis project I built in Python to practice working with pandas. It pulls together employee records, merges performance data, adds new hires, and runs a bunch of exploratory queries to understand the workforce.

---

## What This Project Does

I had two datasets — one with basic employee info (names, departments, salaries, join dates) and one with performance ratings. The goal was to combine them, clean up any gaps, and dig into things like who earns the most, which department hires the most, and who the top performers are.

It's not a huge dataset (10 employees total), but the logic scales well and it was good practice for real-world HR analytics scenarios.

---

## Files

```
employee_analysis.py    # Main script — all the data prep and analysis
README.md               # This file
```

---

## Dataset Overview

**Employee table** (`df_emp`) — 8 original employees:

| Column       | Description                        |
|--------------|------------------------------------|
| emp_id       | Unique employee ID (101–108)       |
| Name         | Employee first name                |
| Department   | IT, HR, Finance, or Marketing      |
| Salary       | Annual salary in PKR/USD           |
| Experience   | Years of experience (one NaN)      |
| Join_Date    | Date of joining (YYYY-MM-DD)       |

**Performance table** (`df_perf`) — ratings out of 5 for the same 8 employees.

**New employees** (`df_new_emp`) — Zain and Amara, both joined in 2025. They don't have performance ratings yet since they're new.

---

## How It Works

### 1. Merging & Combining

I merged the employee and performance tables on `emp_id`, then concatenated the new employees onto the bottom using `pd.concat`. The new hires naturally end up with `NaN` for `Performance_Rating` since they weren't in the ratings table.

### 2. Handling Missing Data

There were two types of missing values to deal with:

- **Experience** — one employee (Hassan, emp_id 103) had a missing value. I filled it with the **median** experience across all employees, which is more robust than the mean when the dataset is this small.
- **Performance_Rating** — the two new hires had no rating. I filled these with the **mean** rating from existing employees as a neutral placeholder.

### 3. Analysis Performed

Once the data was clean, I ran the following:

- **Basic stats** — total employees, average salary, average experience
- **Top & bottom earners** — who gets paid the most and least
- **Department breakdown** — headcount per department, average salary per department, average experience per department
- **Performance** — highest rating, employees above 4.5, department-level averages
- **Hiring trends** — which year had the most new hires
- **Recent joiners** — employees who joined after January 1, 2023
- **Experience filter** — employees with more than 4 years on the job

---

## Key Findings

A few things that stood out:

- **Omar (emp_id 106)** is both the highest paid and the top performer (rating: 4.9). He's in IT with 6 years of experience — makes sense.
- **Fatima** earns the least but has a solid 4.3 performance rating, which is interesting.
- **IT dominates headcount** with the most employees across departments.
- **2023 was the peak hiring year** in this dataset.
- The **Finance department** has the highest average salary, narrowly beating IT.

---

## How to Run

You'll need Python 3 with pandas and numpy installed.

```bash
pip install pandas numpy
python employee_analysis.py
```

The script prints everything to the terminal — there's no output file or dashboard. If you want to extend it, you could easily pipe the results into a CSV or connect it to a visualization tool like matplotlib or even Power BI.

---

## Dependencies

```
pandas
numpy
```

No external APIs, no database connections. Everything runs locally off the in-memory DataFrames.

---

## Notes & Limitations

- The dataset is synthetic — names and salaries are made up for practice purposes.
- Performance ratings for new employees (Zain and Amara) are filled with the group mean, not actual reviews. Any analysis involving ratings should account for this.
- `Join_Date` is stored as a string initially and gets converted to `datetime` mid-script using `pd.to_datetime()`. If you're extending this, it's cleaner to parse dates at load time.
- There's one intentional indentation bug in the original script (`print("Missing Values...")` has a leading space). Fix that before running if you copy the code directly.

---

## What I Learned

Honestly the most useful part was practicing `groupby` + `agg` patterns and understanding when to use `merge` vs `concat`. The missing value handling was also a good reminder that median vs mean actually matters when N is small.

---

*Written for personal learning — feel free to use or adapt.*
