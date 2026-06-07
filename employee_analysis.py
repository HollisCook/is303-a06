'''
Hollis Cook
IS 303 - A06

D. Employee Survey	

Employees with department, satisfaction, years, salary	

Satisfaction by department, salary vs years, turnover risk

inputs:
- employee_survey.csv
- Columns to go through: department (str), satisfaction_1_10 (int), years_at_company (int)

processes:
- Load data
- Clean/validate data
    - Department: title case, strip whitespace
    - Satisfaction: convert to numeric, drop rows with invalid values
    - Years at company: convert to numeric, drop rows with invalid values
- Analyze/visualize data
    - Average satisfaction by department, highest and lowest
    - Department with highest average satisfaction
    - Bar chart of satisfaction by department
    - Save chart as chart.png

outputs:
- Print average satisfaction by department, highest and lowest
- Print department with highest average satisfaction
- Print bar chart of satisfaction by department
- Save chart as chart.png

'''
import pandas as pd
import matplotlib.pyplot as plt

def load_data(filepath):
    df = pd.read_csv(filepath)
    return df

def clean_data(df):
    df['department'] = df['department'].str.title().str.strip()
    df['satisfaction_1_10'] = pd.to_numeric(df['satisfaction_1_10'], errors='coerce')
    df['years_at_company'] = pd.to_numeric(df['years_at_company'], errors='coerce')
    df = df.dropna(subset=['satisfaction_1_10', 'years_at_company', 'department'])
    return df

def validate_data(df):
    assert df['department'].notnull().all(), "Department column contains null values"
    assert df['satisfaction_1_10'].notnull().all(), "Satisfaction column contains null values"
    assert df['years_at_company'].notnull().all(), "Years column contains null values"
    return df

def analyze_data(df):
    dept_avg = df.groupby('department')['satisfaction_1_10'].mean().sort_values()
    print("Average Satisfaction by Department:")
    print(dept_avg)
    print(f"\nHighest: {dept_avg.idxmax()} ({dept_avg.max():.2f})")
    print(f"Lowest:  {dept_avg.idxmin()} ({dept_avg.min():.2f})")
    return dept_avg

def visualize_data(dept_avg):
    ax = dept_avg.plot.bar(x='department', y='satisfaction_1_10', alpha=0.7)
    ax.set_title('Satisfaction by Department')
    ax.set_xlabel('Department')
    ax.set_ylabel('Satisfaction (1-10)')
    plt.tight_layout()
    plt.savefig('chart.png')
    plt.show()
    return df

#main
df = load_data('/Users/holliscook/IS 303/is303-a06/employee_survey.csv')
df = clean_data(df)
df = validate_data(df)
print()
dept_avg = analyze_data(df)
visualize_data(dept_avg)