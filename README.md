# 🎬 Movie Rating Prediction - Machine Learning Project

#                                Project Overview
This project is a simple machine learning pipeline that predicts movie ratings based on movie features such as budget, revenue, runtime, and vote count.

The goal is to understand how different movie factors influence audience ratings using regression.



#                                   Dataset
The dataset used is the **TMDb 5000 Movies Dataset** from Kaggle.

It contains information about movies including:
- budget
- revenue
- runtime
- vote count
- vote average (target variable)
- release date

#                         Important Columns Explanation

- **budget** → Money spent to make the movie  
- **revenue** → Money earned from the movie  
- **runtime** → Duration of the movie in minutes  
- **vote_count** → Number of people who rated the movie  
- **vote_average** → Average rating given by users (this is the target we predict)  
- **release_date** → Date the movie was released



#                              Machine Learning Task
- Type: Regression
- Target: `vote_average` (movie rating)



#                                    Model Used
- Linear Regression (Scikit-learn)



#                                   Steps Performed

1. Data loading and exploration
2. Data cleaning and preprocessing
3. Feature selection
4. Train-test split
5. Model training
6. Prediction
7. Model evaluation
8. Data visualization

#                            Features and Target Explanation

# Features (X):
These are the inputs used to predict movie ratings:
- budget
- revenue
- runtime
- vote_count
- release_year

# Target (y):
- vote_average → This is the movie rating we want to predict



#                             Evaluation Metrics
The model was evaluated using:
- Mean Absolute Error (MAE)
- Mean Squared Error (MSE)
- Root Mean Squared Error (RMSE)
- R² Score



#                              Visualizations
The project includes:
- Budget vs Revenue scatter plot
- Rating distribution histogram
- Runtime vs Rating scatter plot
- Interactive Plotly charts





#                            Model Explanation

The model tries to predict movie ratings using features like budget, revenue, runtime, and vote count.

The R² score shows how well the model fits the data. A higher score means better predictions.

The MAE shows the average error between predicted and real ratings.


#                      Model Evaluation Explanation

1. **Machine Learning Task:**  
The task was regression — predicting movie ratings (vote_average) based on movie features like budget, revenue, runtime, and vote count.

2. **Model Used:**  
Linear Regression from Scikit-learn.

3. **Model Performance:**  
The model gives an R² score that shows how well it fits the data. A higher value means better predictions.

4. **Metrics Used:**  
- Mean Absolute Error (MAE)  
- Mean Squared Error (MSE)  
- (RMSE)
- R² Score  

5. **Mistakes:**  
The model is not perfect and makes some prediction errors because movie ratings depend on many complex factors not included in the dataset.

6. **Possible Improvements:**  
The model could be improved by:
- using more features (like genre, cast, director)
- using better models (like Random Forest)
- cleaning data more carefully
- feature engineering