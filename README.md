
# Car Fuel Efficiency Prediction System 🚗

## Project Overview

The Car Fuel Efficiency Prediction System is an interactive web-based application developed using Python and Streamlit.

The purpose of this project is to explore the factors that affect vehicle fuel efficiency and provide estimated fuel consumption results based on vehicle specifications.

The project is based on the UCI Auto MPG dataset and focuses on a regression-based machine learning problem.

## Project Features

- User Registration and Login System
- Secure Password Hashing
- SQLite Database Connectivity
- Interactive Streamlit Dashboard
- Simulated Fuel Efficiency Predictions
- Fuel Efficiency Results in Kilometers per Litre (km/L)
- Pakistani Petrol Expense Calculator (PKR)
- Sample Data Visualization and Analytics
- Project Information and Dataset Details

## Dataset

This project uses the UCI Auto MPG dataset.

Dataset Link:
https://archive.ics.uci.edu/dataset/9/auto+mpg

The dataset contains vehicle information such as:

- Miles per Gallon (MPG)
- Number of Cylinders
- Engine Displacement
- Horsepower
- Vehicle Weight
- Acceleration
- Model Year
- Vehicle Origin

## Technologies Used

- Python
- Streamlit
- SQLite
- Pandas
- NumPy
- Matplotlib
- Scikit-learn
- Bcrypt

## Project Structure

Car_Fuel_Prediction/
│
├── data/
├── assets/
├── myenv/
│
├── app.py
├── auth.py
├── database.py
├── requirements.txt
├── README.md
└── .gitignore

## Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_LINK
```

### 2. Open the Project Folder

```bash
cd Car_Fuel_Prediction
```

### 3. Create a Virtual Environment

```bash
python -m venv myenv
```

### 4. Activate the Virtual Environment

For Windows PowerShell:

```bash
.\myenv\Scripts\Activate.ps1
```

### 5. Install Required Libraries

```bash
pip install -r requirements.txt
```

### 6. Run the Application

```bash
streamlit run app.py
```

The application will open in your web browser.

## Current Development Status

The current version includes an interactive dashboard, user authentication, database connectivity, analytics, and simulated fuel efficiency predictions.

The trained machine learning model and actual dataset analysis will be implemented in the next project stage.

## Project Purpose

This project is developed as part of an academic Programming for AI course to demonstrate Python programming, database integration, data visualization, and the development of an interactive machine learning application interface.
