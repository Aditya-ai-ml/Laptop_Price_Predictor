
Laptop Price Predictor

A machine learning project that predicts the approximate price of a laptop based on its specifications. The project includes data analysis, model training, and a simple web interface built with Streamlit so that anyone can use the model without writing any code.

About the Project

I built this project to understand the complete machine learning workflow. Instead of only training a model, I wanted to create an application where users can enter laptop specifications and instantly receive a predicted price.

During development, I experimented with multiple machine learning algorithms and compared their performance. The final deployed model is based on a Random Forest Regressor, which provided the best results for this dataset.

Features
Predicts laptop prices based on hardware specifications
Clean and interactive Streamlit interface
Automatic feature preprocessing through a trained pipeline
Responsive dark-themed UI
Real-time price prediction
Technologies Used
Python
Pandas
NumPy
Scikit-learn
Streamlit
Pickle
Project Structure
Laptop_Price_Predictor/
│
├── app.py
├── run.py
├── pipe.pkl
├── data.pkl
├── requirements.txt
├── README.md
├── .gitignore
├── dataset/
│   └── laptop_data.csv
    └── laptop.ipynb

How to Run

Clone the repository:

git clone <repository-link>

Move into the project folder:

cd Laptop_Price_Predictor

Install the required libraries:

pip install -r requirements.txt

Run the application:

streamlit run app.py

The application will automatically open in your browser.

Machine Learning Workflow
Data Cleaning
Exploratory Data Analysis (EDA)
Feature Engineering
Model Comparison
Model Training
Random Forest Selection
Pipeline Creation
Streamlit Deployment
Future Improvements
Include more laptop brands and recent models
Improve prediction accuracy using larger datasets
Deploy the application online
Add model performance metrics inside the application

Author

Aditya Bhatt

BCA Student | Aspiring AI/ML Engineer

