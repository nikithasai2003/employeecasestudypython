import pandas as pd
from sqlalchemy import create_engine

employee_df = pd.read_csv(r"C:\Users\localadmin\Documents\employee_data 1.csv")
attrition_df = pd.read_csv(r"C:\Users\localadmin\Documents\Attrition 1.csv")
performance_df = pd.read_csv(r"C:\Users\localadmin\Documents\employee_performance_data 1.csv")

def clean_columns(df):
    df.columns = df.columns.str.strip().str.replace(" ", "_").str.replace("-", "_").str.lower()
    return df

employee_df = clean_columns(employee_df)
attrition_df = clean_columns(attrition_df)
performance_df = clean_columns(performance_df)

employee_df = employee_df.loc[:, ~employee_df.columns.duplicated()]

employee_df.drop_duplicates(subset=["employee_id"], inplace=True)
attrition_df.drop_duplicates(subset=["employee_id"], inplace=True)
performance_df.drop_duplicates(subset=["employee_id"], inplace=True)


employee_df.fillna({"department": "Unknown", "job_role": "Unknown"}, inplace=True)
attrition_df["exit_interview_score"] = attrition_df["exit_interview_score"].fillna(0)
performance_df["training_hours"] = performance_df["training_hours"].fillna(0)


employee_df = employee_df.astype({
    "employee_id": int,
    "age": "Int64",
    "job_tenure": "Int64",
    "distance_from_home": "Int64"
})

attrition_df = attrition_df.astype({
    "employee_id": int,
    "attrition": bool,
    "exit_interview_score": "Int64"
})

performance_df = performance_df.astype({
    "employee_id": int,
    "performance_rating": "Int64",
    "last_promotion_year": "Int64",
    "training_hours": "Int64",
    "work_life_balance": "Int64",
    "job_satisfaction": "Int64"
})


user = "root"
password = "9164450087"
host = "localhost"   
port = 3306
database = "employee"

engine = create_engine(f"mysql+pymysql://{user}:{password}@{host}:{port}/{database}")


employee_df.to_sql("employeedata", con=engine, if_exists="append", index=False)
attrition_df.to_sql("attrition", con=engine, if_exists="append", index=False)
performance_df.to_sql("performance", con=engine, if_exists="append", index=False)

print("✅ Data cleaned and loaded into MySQL successfully!")
