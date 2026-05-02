import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

def preprocess_data():
    
    df = pd.read_csv("data/dataset.csv")

    
    df = df[[
        "budget",
        "revenue",
        "runtime",
        "vote_count",
        "vote_average",
        "release_date"
    ]]

    
    df = df.dropna()

    
    df["release_year"] = pd.to_datetime(df["release_date"]).dt.year
    df = df.drop(columns=["release_date"])

    
    df = df[(df["budget"] > 0) & (df["revenue"] > 0)]

    
    X = df.drop("vote_average", axis=1)
    y = df["vote_average"]

    print("Features shape:", X.shape)
    print("Target shape:", y.shape)

    
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    
    scaler = StandardScaler()
    X_train = scaler.fit_transform(X_train)
    X_test = scaler.transform(X_test)

    return X_train, X_test, y_train, y_test