# 🏍️ Old Bike Price Prediction

## 📌 Project Overview

Old Bike Price Prediction is a Machine Learning-based web application that predicts the resale price of used bikes based on various features such as bike brand, model, manufacturing year, kilometers driven, ownership, location, mileage, and engine power.

The project uses the **Random Forest Regression** algorithm to estimate bike resale prices and provides an interactive prediction interface built using Streamlit.

## 🎯 Objectives

- Predict the resale price of used bikes.
- Analyze the relationship between bike features and selling prices.
- Apply machine learning techniques to a real-world regression problem.
- Provide an easy-to-use interface for price prediction.

## 🛠️ Technologies Used

- **Python** – Programming language
- **Pandas** – Data manipulation and preprocessing
- **NumPy** – Numerical computations
- **Scikit-learn** – Machine learning model development
- **Random Forest Regression** – Prediction algorithm
- **Joblib** – Model serialization
- **Streamlit** – Web application interface

## ⚙️ Project Workflow

1. **Data Collection:** Collected used-bike sales data.
2. **Data Cleaning:** Handled missing values and prepared the dataset.
3. **Exploratory Data Analysis:** Analyzed bike features and price distributions.
4. **Feature Engineering:** Processed categorical and numerical features.
5. **Model Training:** Trained a Random Forest Regression model.
6. **Model Evaluation:** Evaluated model performance using regression metrics.
7. **Model Serialization:** Saved the trained model using Joblib.
8. **Deployment:** Developed an interactive Streamlit application for predictions.

## ✨ Features

- Predicts used-bike resale prices.
- Supports different bike brands and models.
- Considers manufacturing year and kilometers driven.
- Takes ownership and selling location into account.
- Considers mileage and engine power.
- Provides instant price predictions through Streamlit.

## 📂 Project Structure

```text
Old-Bike-Price-Prediction/
│
├── Old_Bike_Price_Prediction.ipynb
├── Old_Bike_Price_Predictions.pkl
├── app.py
├── bikes.csv
├── cleaned_bike.csv
├── old_bike_price_model.pkl
└── requirements.txt
```

## 🚀 Installation and Setup

### 1. Clone the Repository

```bash
git clone <your-repository-url>
```

### 2. Navigate to the Project Directory

```bash
cd Old-Bike-Price-Prediction
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser, where you can enter bike details and get the estimated resale price.

## 🤖 Machine Learning Algorithm

### Random Forest Regression

Random Forest Regression is an ensemble learning algorithm that combines multiple decision trees to generate predictions.

It helps capture complex relationships between bike features and resale prices, making it suitable for predicting used-bike values.

## 🔮 Future Improvements

- Improve prediction accuracy through hyperparameter tuning.
- Experiment with additional regression algorithms.
- Include more bike brands and models.
- Deploy the application online for public access.

