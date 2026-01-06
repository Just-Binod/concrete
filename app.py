import streamlit as st
import pickle
import numpy as np

# 1 Load the saved model
with open('concrete.pkl', 'rb') as file:
    model = pickle.load(file)

st.title("Concrete Strength Prediction")
st.write("Enter the mixture components to predict compressive strength.")

# 2 Create Input Fields
# We use columns to make the UI look cleaner
col1, col2 = st.columns(2)

with col1:
    cement = st.number_input("Cement (kg/m^3)", value=500.8)
    slag = st.number_input("Blast Furnace Slag (kg/m^3)", value=100.0)
    ash = st.number_input("Fly Ash (kg/m^3)", value=100.0)
    water = st.number_input("Water (kg/m^3)", value=300.0)

with col2:
    superplasticizer = st.number_input("Superplasticizer (kg/m^3)", value=13.0)
    coarse = st.number_input("Coarse Aggregate (kg/m^3)", value=990.0)
    fine = st.number_input("Fine Aggregate (kg/m^3)", value=900.0)
    age = st.number_input("Age (Days)", value=28)

# 3. Prediction Logic
if st.button("Predict Strength"):
    # Arrange inputs into the exact shape the model expects
    input_data = np.array([[cement, slag, ash, water, superplasticizer, coarse, fine, age]])
    
    prediction = model.predict(input_data)
    
    st.success(f"The predicted compressive strength is: {prediction[0]:.2f} MPa")




