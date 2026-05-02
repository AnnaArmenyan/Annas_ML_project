import pandas as pd

def explore_data():
    
    df = pd.read_csv("data/dataset.csv")

    print("=== First 5 rows ===")
    print(df.head())

    print("\n=== Dataset Info ===")
    print(df.info())

    print("\n=== Summary Statistics ===")
    print(df.describe())

    
    df = df[[
        "budget",
        "revenue",
        "runtime",
        "vote_count",
        "vote_average",
        "release_date"
    ]]

    
    print("\n=== Missing Values ===")
    print(df.isnull().sum())

    
    df = df.dropna()

    
    df["release_year"] = pd.to_datetime(df["release_date"]).dt.year

    
    df = df.drop(columns=["release_date"])

    
    df = df[(df["budget"] > 0) & (df["revenue"] > 0)]

    
    df = df.sort_values(by="vote_average", ascending=False)

    print("\n=== Cleaned Data Preview ===")
    print(df.head())

    return df