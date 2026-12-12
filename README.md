# House Price Prediction
## Project Overview
House Price Prediction is a machine learning web application that estimates property prices based on selected property details.
The application uses a trained Random Forest Regression model and provides predictions through an interactive Streamlit interface.
## Features
- Select city and locality.
- Choose property type.
- Enter BHK and area in square feet.
- Predict estimated property prices.
- Simple and interactive web interface.
## Technologies Used
- Python
- Pandas
- Scikit-learn
- Streamlit
- Joblib
## Machine Learning Model
The project uses a Random Forest Regressor with a preprocessing pipeline that handles categorical and numerical features.
**Input features:**
- City
- Locality
- Property Type
- BHK
- Area (sq. ft.)
**Target variable:** Price (Lakhs)
## Project Structure
```text
House-Price-Prediction/
├── app.py
├── clean_data.py
├── train_model.py
├── evaluate_model.py
├── house_price_model.pkl
├── tamilnadu_data.csv
├── tamilnadu_cleaned.csv
└── requirements.txt
```
## Installation and Usage
1. Clone the repository:
   git clone https://github.com/Axiora733/House_Price_Prediction.git
2. Install dependencies:
   `pip install -r requirements.txt`
3. Run the application:
   `streamlit run app.py`
## Live Demo
https://housepriceprediction-ekjchbmezxzjq7mp77yb28.streamlit.app/
## Project Purpose
This project was developed as part of an internship to gain practical experience in data preprocessing, machine learning model development, evaluation, and web application deployment.

## Note
Predictions are estimates based on the available dataset and may differ from actual market prices.
