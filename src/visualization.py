import pandas as pd
import matplotlib.pyplot as plt
import plotly.express as px

def create_plots():
    
    df = pd.read_csv("data/dataset.csv")

    
    df = df.dropna()
    df = df[(df["budget"] > 0) & (df["revenue"] > 0)]

    
    df["release_year"] = pd.to_datetime(df["release_date"]).dt.year


    
    plt.figure()
    plt.scatter(df["budget"], df["revenue"])
    plt.title("Budget vs Revenue")
    plt.xlabel("Budget")
    plt.ylabel("Revenue")
    plt.savefig("outputs/plots/plot_1.png")
    plt.close()

    
    plt.figure()
    plt.hist(df["vote_average"], bins=20)
    plt.title("Distribution of Movie Ratings")
    plt.xlabel("Rating")
    plt.ylabel("Count")
    plt.savefig("outputs/plots/plot_2.png")
    plt.close()

    
    plt.figure()
    plt.scatter(df["runtime"], df["vote_average"])
    plt.title("Runtime vs Rating")
    plt.xlabel("Runtime")
    plt.ylabel("Rating")
    plt.savefig("outputs/plots/plot_3.png")
    plt.close()

    

    
    fig1 = px.scatter(df, x="budget", y="vote_average",
                      title="Interactive: Budget vs Rating")
    fig1.write_html("outputs/plots/plot_4.html")

    
    yearly = df.groupby("release_year")["vote_average"].mean().reset_index()

    fig2 = px.line(yearly, x="release_year", y="vote_average",
                   title="Average Movie Rating Over Years")
    fig2.write_html("outputs/plots/plot_5.html")