import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os


input_file = "participants.csv"
output_dir = "outputs"
os.makedirs(output_dir, exist_ok=True)


df = pd.read_csv(input_file)


df.columns = df.columns.str.strip().str.lower()


def find_col(possible_names):
    for col in df.columns:
        if any(name in col for name in possible_names):
            return col
    return None


year_col = find_col(["year"])
dept_col = find_col(["dept", "department"])
event_col = find_col(["event"])
attendance_col = find_col(["attendance", "present"])
feedback_col = find_col(["feedback", "rating", "score"])
sponsor_col = find_col(["sponsor", "sponsorship", "amount"])


if year_col and dept_col:
    if attendance_col:
        attendance_summary = df.groupby([year_col, dept_col])[attendance_col].count().reset_index()
    else:
        attendance_summary = df.groupby([year_col, dept_col]).size().reset_index(name="count")
    attendance_summary.to_csv(os.path.join(output_dir, "attendance_report.csv"), index=False)

    pivot = attendance_summary.pivot(index=year_col, columns=dept_col, values=attendance_summary.columns[-1])
    pivot.plot(kind="bar", stacked=True, figsize=(8,6))
    plt.title("Attendance by Year and Department")
    plt.ylabel("Count")
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, "attendance_by_year_dept.png"))
    plt.close()


if feedback_col:
    df[feedback_col] = pd.to_numeric(df[feedback_col], errors="coerce")
    if event_col:
        feedback_event = df.groupby(event_col)[feedback_col].mean().reset_index()
        feedback_event.to_csv(os.path.join(output_dir, "feedback_by_event.csv"), index=False)
        sns.barplot(data=feedback_event, x=event_col, y=feedback_col)
        plt.xticks(rotation=45)
        plt.title("Average Feedback per Event")
        plt.tight_layout()
        plt.savefig(os.path.join(output_dir, "avg_feedback_by_event.png"))
        plt.close()
    if dept_col:
        feedback_dept = df.groupby(dept_col)[feedback_col].mean().reset_index()
        feedback_dept.to_csv(os.path.join(output_dir, "feedback_by_department.csv"), index=False)
        sns.barplot(data=feedback_dept, x=dept_col, y=feedback_col)
        plt.xticks(rotation=45)
        plt.title("Average Feedback per Department")
        plt.tight_layout()
        plt.savefig(os.path.join(output_dir, "avg_feedback_by_department.png"))
        plt.close()


if sponsor_col and dept_col:
    df[sponsor_col] = pd.to_numeric(df[sponsor_col], errors="coerce")
    sponsor_summary = df.groupby(dept_col)[sponsor_col].sum().reset_index()
    sponsor_summary.to_csv(os.path.join(output_dir, "sponsorship_summary.csv"), index=False)
    sns.barplot(data=sponsor_summary, x=dept_col, y=sponsor_col)
    plt.xticks(rotation=45)
    plt.title("Sponsorship Distribution by Department")
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, "sponsorship_distribution.png"))
    plt.close()

print("Analysis complete. Check the 'outputs' folder for CSVs and charts.")
