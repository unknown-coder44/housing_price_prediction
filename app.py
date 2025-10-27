import streamlit as st
import joblib
import numpy as np

model = joblib.load('model.pkl')

st.title('Housing Price Prediction App')

st.divider()

st.write("This app uses machine learning for predicting house prices based on given features of the house. For using this app you can enter the inputs from this user interface and then use the predict button.")

st.divider()

bedrooms = st.number_input("Number of Bedrooms", min_value=0, value = 0)
bathrooms = st.number_input("Number of Bathrooms", min_value=0, value = 0)
livingarea = st.number_input("Living Area (in sqft)", min_value=0, value = 2000)
condition = st.number_input("Condition", min_value = 0, value = 3)
numberofschools = st.number_input("Number of Schools nearby", min_value=0, value = 0)

st.divider()


X = [[bedrooms, bathrooms, livingarea, condition, numberofschools]]

predictictbutton = st.button("Predict")

if predictictbutton:

    st.balloons()

    X_array = np.array(X)

    prediction = model.predict(X_array)

    st.write(f"Price Prediction is ${prediction:,.2f}")

else:

    st.write("Please use predict button after entering all the inputs.")


# order of X ['number of bedrooms', 'number of bathrooms', 'living area',
#        'condition of the house', 'Number of schools nearby']