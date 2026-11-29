
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from database import create_table
from auth import signup, login


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Car Fuel Efficiency Predictor",
    page_icon="🚗",
    layout="wide"
)


# ==========================================
# DATABASE SETUP
# ==========================================

create_table()


# ==========================================
# SESSION STATE
# ==========================================

if "logged_in" not in st.session_state:
    st.session_state["logged_in"] = False

if "user_email" not in st.session_state:
    st.session_state["user_email"] = ""


# ==========================================
# APPLICATION TITLE
# ==========================================

st.title("🚗 Car Fuel Efficiency Prediction System")

st.caption(
    "Explore vehicle information and estimate fuel efficiency"
)


# ==========================================
# LOGIN AND SIGNUP
# ==========================================

if not st.session_state["logged_in"]:

    st.markdown(
        "### Welcome! Please log in or create an account."
    )

    login_tab, signup_tab = st.tabs(["Login", "Sign Up"])

    with login_tab:
        login()

    with signup_tab:
        signup()


# ==========================================
# MAIN DASHBOARD
# ==========================================

else:

    st.sidebar.title("Navigation")

    st.sidebar.success("You are logged in!")

    st.sidebar.write(
        "User: " + st.session_state["user_email"]
    )

    page = st.sidebar.radio(
        "Choose a section:",
        ["Home", "Fuel Prediction", "Analytics", "About"]
    )

    if st.sidebar.button("Logout"):

        st.session_state["logged_in"] = False
        st.session_state["user_email"] = ""

        st.rerun()


    # ======================================
    # HOME PAGE
    # ======================================

    if page == "Home":

        st.header("Welcome to Your Dashboard")

        st.write(
            "This project explores how vehicle characteristics "
            "affect fuel efficiency."
        )

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("Project Type", "Regression")

        with col2:
            st.metric("Dataset", "UCI Auto MPG")

        with col3:
            st.metric("Output Unit", "km/L")

        st.subheader("Project Overview")

        st.write(
            "The system is designed to estimate a vehicle's "
            "fuel efficiency using details such as engine size, "
            "horsepower, weight and model year."
        )

        st.info(
            "Current Version: Interactive dashboard with simulated "
            "predictions. A trained machine learning model will be "
            "implemented in the next project stage."
        )

        st.subheader("Dashboard Features")

        st.write(
            """
            - Create an account and securely log in.
            - Enter vehicle specifications.
            - View estimated fuel efficiency.
            - Calculate estimated petrol expenses in Pakistani Rupees.
            - Explore sample vehicle data and visualizations.
            """
        )


    # ======================================
    # FUEL PREDICTION PAGE
    # ======================================

    elif page == "Fuel Prediction":

        st.header("⛽ Car Fuel Efficiency Prediction")

        st.write(
            "Enter the vehicle specifications to estimate "
            "fuel efficiency in kilometers per litre (km/L)."
        )

        st.caption(
            "The input features are based on the UCI Auto MPG dataset."
        )

        st.subheader("Vehicle Details")

        col1, col2 = st.columns(2)

        with col1:

            model_year = st.selectbox(
                "Car Model Year",
                list(range(1970, 1983)),
                index=10
            )

            cylinders = st.selectbox(
                "Number of Cylinders",
                [3, 4, 5, 6, 8],
                index=1
            )

            displacement_cc = st.number_input(
                "Engine Displacement (cc)",
                min_value=500,
                max_value=8000,
                value=2000,
                step=100,
                help="Engine displacement is entered in cc and converted for the dataset calculation."
            )

        with col2:

            horsepower = st.number_input(
                "Horsepower",
                min_value=40,
                max_value=500,
                value=100
            )

            weight = st.number_input(
                "Vehicle Weight (lbs)",
                min_value=1000,
                max_value=6000,
                value=3000
            )

            acceleration = st.number_input(
                "0–97 km/h Acceleration Time (seconds)",
                min_value=5.0,
                max_value=30.0,
                value=15.0,
                step=0.5,
                help="The time taken by the vehicle to accelerate from 0 to approximately 97 km/h."
            )

        origin = st.selectbox(
            "Vehicle Origin",
            ["United States", "Europe", "Japan"]
        )

        st.caption(
            "The original dataset records engine displacement in cubic inches. "
            "This dashboard accepts cc and converts it internally."
        )

        st.divider()

        if st.button("Predict Fuel Efficiency", type="primary"):

            # Convert cc into cubic inches
            displacement = displacement_cc / 16.387

            # Convert origin into dataset category
            if origin == "United States":
                origin_value = 1
            elif origin == "Europe":
                origin_value = 2
            else:
                origin_value = 3

            # Simulated MPG estimate for demonstration
            mpg = (
                42
                - (displacement * 0.045)
                - ((cylinders - 4) * 2.5)
                - (weight * 0.0025)
                - (horsepower * 0.015)
                + (acceleration * 0.25)
                + ((model_year - 1970) * 0.35)
            )

            # Small adjustment for vehicle origin
            if origin_value == 2:
                mpg += 1

            elif origin_value == 3:
                mpg += 2

            # Convert MPG into km/L
            prediction = mpg * 0.425144

            # Keep demonstration result within a reasonable range
            prediction = max(3.0, min(22.0, prediction))

            st.success(
                "Estimated Fuel Efficiency: "
                + str(round(prediction, 2))
                + " km/L"
            )

            st.info(
                "This is a simulated estimate for demonstration purposes. "
                "It is not produced by a trained machine learning model."
            )

            st.caption(
                "The estimate uses model year, cylinders, displacement, "
                "horsepower, weight, acceleration and vehicle origin."
            )

            st.divider()

            # ==================================
            # PETROL COST CALCULATOR
            # ==================================

            st.subheader("🇵🇰 Estimated Petrol Expense")

            st.write(
                "Calculate your estimated petrol expense using "
                "your vehicle's estimated fuel efficiency."
            )

            petrol_price = st.number_input(
                "Petrol Price (PKR per litre)",
                min_value=1.0,
                value=280.0,
                step=1.0
            )

            monthly_distance = st.number_input(
                "Monthly Driving Distance (km)",
                min_value=1,
                value=1000,
                step=100
            )

            litres_needed = monthly_distance / prediction

            monthly_cost = litres_needed * petrol_price

            cost_col1, cost_col2 = st.columns(2)

            with cost_col1:
                st.metric(
                    "Estimated Monthly Petrol",
                    str(round(litres_needed, 2)) + " litres"
                )

            with cost_col2:
                st.metric(
                    "Estimated Monthly Cost",
                    "Rs. " + format(round(monthly_cost), ",")
                )

            st.caption(
                "Enter the current petrol price yourself. "
                "The calculator uses your entered price and distance."
            )


    # ======================================
    # ANALYTICS PAGE
    # ======================================

    elif page == "Analytics":

        st.header("📊 Fuel Efficiency Analytics")

        st.write(
            "Explore sample vehicle information and the relationship "
            "between vehicle weight and fuel efficiency."
        )

        sample_data = pd.DataFrame({

            "Vehicle": [
                "Car A",
                "Car B",
                "Car C",
                "Car D",
                "Car E"
            ],

            "Model Year": [
                1972,
                1975,
                1978,
                1980,
                1982
            ],

            "Cylinders": [
                4,
                6,
                4,
                6,
                4
            ],

            "Weight (lbs)": [
                1800,
                2300,
                2800,
                3500,
                4200
            ],

            "Fuel Efficiency (km/L)": [
                14.88,
                13.60,
                11.48,
                9.35,
                7.23
            ]
        })

        st.subheader("Sample Vehicle Data")

        st.dataframe(
            sample_data,
            use_container_width=True
        )

        st.subheader("Vehicle Weight vs Fuel Efficiency")

        fig, ax = plt.subplots()

        ax.scatter(
            sample_data["Weight (lbs)"],
            sample_data["Fuel Efficiency (km/L)"]
        )

        ax.set_xlabel("Vehicle Weight (lbs)")

        ax.set_ylabel("Fuel Efficiency (km/L)")

        ax.set_title(
            "Vehicle Weight and Fuel Efficiency"
        )

        ax.grid(True)

        st.pyplot(fig)

        st.info(
            "This page currently displays sample data for demonstration. "
            "Actual dataset analysis will be added in the next stage."
        )


    # ======================================
    # ABOUT PAGE
    # ======================================

    elif page == "About":

        st.header("About This Project")

        st.write(
            "The Car Fuel Efficiency Prediction System is an "
            "academic regression-based machine learning project."
        )

        st.subheader("Dataset Information")

        st.write(
            """
            This project is based on the UCI Auto MPG dataset.

            The dataset contains information about vehicles, including:
            - Miles per gallon (MPG)
            - Number of cylinders
            - Engine displacement
            - Horsepower
            - Vehicle weight
            - Acceleration
            - Model year
            - Vehicle origin
            """
        )

        st.markdown(
            "[Visit UCI Auto MPG Dataset]"
            "(https://archive.ics.uci.edu/dataset/9/auto+mpg)"
        )

        st.subheader("Project Objectives")

        st.write(
            """
            - Explore vehicle characteristics.
            - Understand factors affecting fuel efficiency.
            - Build an interactive dashboard.
            - Develop a machine learning regression model.
            - Estimate fuel efficiency in km/L.
            """
        )

        st.subheader("Technologies Used")

        st.write(
            """
            - Python
            - Streamlit
            - SQLite
            - Pandas
            - Matplotlib
            - Scikit-learn
            - Bcrypt
            """
        )

        st.caption(
            "Developed as a Programming for AI academic project."
        )
