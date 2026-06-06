import pandas as pd
import numpy as np
emp = {
    "emp_id":[101,102,103,104,105,106,107,108],
    "Name":["Arham","Arslan","Hassan","Ayesha","Fatima","Omar","Ali","Sara"],
    "Department":["IT","HR","IT","Finance","Marketing","IT","HR","Finance"],
    "Salary":[95000,85000,92000,88000,78000,98000,82000,90000],
    "Experience":[3,5,np.nan,2,4,6,1,3],
    "Join_Date":[
        "2023-01-15",
        "2021-06-10",
        "2022-03-20",
        "2024-02-01",
        "2020-11-12",
        "2019-08-05",
        "2025-01-10",
        "2023-07-18"
    ]
}

df_emp = pd.DataFrame(emp)

perf = {
    "emp_id":[101,102,103,104,105,106,107,108],
    "Performance_Rating":[4.5,3.8,4.7,4.1,4.3,4.9,3.6,4.2]
}

df_perf = pd.DataFrame(perf)

new_emp = {
    "emp_id":[109,110],
    "Name":["Zain","Amara"],
    "Department":["IT","Finance"],
    "Salary":[87000,91000],
    "Experience":[2,4],
    "Join_Date":["2025-05-01","2025-04-10"]
}

df_new_emp = pd.DataFrame(new_emp)
print("-----Employee Data-----\n",df_emp)

merge = pd.merge(df_emp, df_perf, on="emp_id")
print("-----Merged Data------\n",merge)

total_df = pd.concat([merge, df_new_emp], ignore_index=True)
print("-----Complete Data-----\n", total_df)

print("Total Employees :", len(total_df["emp_id"]))

average_salary = total_df["Salary"].mean()
print("Average Salary :\n", average_salary)

average_expy = total_df["Experience"].mean()
print("Average Experience :", average_expy)

top_perfomance = total_df["Performance_Rating"].max()
print("Highest Performer :", top_perfomance)

highest_salary = total_df["Salary"].idxmax()
highest_paid_emp = total_df.loc[highest_salary]
print("Highest Paid Employee :")
print(highest_paid_emp)

highest = total_df["Department"].value_counts()
print("Department-wise Employee Count :\n",highest)

average_salary = total_df.groupby("Department")["Salary"].mean()
sort = average_salary.sort_values(ascending=False)
print("Department-wise Average Salary :\n",sort)

total_emp = len(total_df)
print("Total number of employees :",total_emp)

# Convert Join_Date to datetime
total_df["Join_Date"] = pd.to_datetime(total_df["Join_Date"])
detail_date = total_df[total_df["Join_Date"] > pd.Timestamp("2023-01-01")]
print("Employees Joined After 2023 :\n")
print(detail_date)

print("Missing Values :\n", total_df.isna().sum())

total_df.fillna(
     {
         "Experience" : total_df["Experience"].median() ,
         "Performance_Rating" : total_df["Performance_Rating"].mean()
     },
     inplace=True)
print("----- After Filling Missing Value-----\n",total_df)

print("-----Statistic Summary-----\n", total_df.describe())

lowest_salary = total_df["Salary"].idxmin()
lowest_paid_emp = total_df.loc[lowest_salary]
print("Lowest Paid Employee :\n", lowest_paid_emp)

above = total_df[total_df["Salary"]>90000]
print("Employees details :\n", above)

total = len(above["Name"])
print("Total employees above 90,000 :",total)

hiring_yr = total_df["Join_Date"].dt.year.value_counts()
peak_yr = hiring_yr.idxmax()
hiring_counts = hiring_yr.max()

print(f"Year with highest number of hiring is {peak_yr} with {hiring_counts} employees")

average_exp = total_df.groupby("Department")["Experience"].mean()
print("Average Experience :\n",average_exp)

exp = total_df[total_df["Experience"]>4]
print("Employees having experience of more than 4 years :\n",exp)

top_emp = total_df[total_df["Performance_Rating"]>4.5]
print("Top performers :\n",top_emp)

print("Average Performance :\n", total_df.groupby("Department")["Performance_Rating"].mean())

