from data_exploration import explore_data
from preprocessing import preprocess_data
from model import train_model
from evaluation import evaluate_model
from visualization import create_plots

def main():
    print("Starting project...\n")

    
    df = explore_data()

    print("\nData exploration done!\n")

    
    X_train, X_test, y_train, y_test = preprocess_data()

    print("\nPreprocessing done")
    print("Ready for model training")

    model, predictions = train_model(X_train, X_test, y_train)

    print("\nModel trained")
    print("Sample predictions:", predictions[:5])

    evaluate_model(y_test, predictions)

    print("\nAll steps completed")

    create_plots()


if __name__ == "__main__":
    main()