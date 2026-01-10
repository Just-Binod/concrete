

import streamlit as st
import pickle
import numpy as np

# ─── Load everything ───────────────────────────────────────
with open('concrete_v2.pkl', 'rb') as f:
    saved = pickle.load(f)

model  = saved['model']
scaler = saved['scaler']

# Optional: check feature order
# st.write("Expected features:", saved.get('feature_names', 'unknown'))

st.title("Concrete Strength Prediction")

col1, col2 = st.columns(2)

with col1:
    cement = st.number_input("Cement (kg/m³)", value=500.8)
    slag   = st.number_input("Blast Furnace Slag (kg/m³)", value=100.0)
    ash    = st.number_input("Fly Ash (kg/m³)", value=100.0)
    water  = st.number_input("Water (kg/m³)", value=300.0)

with col2:
    sp     = st.number_input("Superplasticizer (kg/m³)", value=13.0)
    coarse = st.number_input("Coarse Aggregate (kg/m³)", value=990.0)
    fine   = st.number_input("Fine Aggregate (kg/m³)", value=900.0)
    age    = st.number_input("Age (days)", value=28, step=1)

if st.button("Predict Strength"):
    X_new = np.array([[cement, slag, ash, water, sp, coarse, fine, age]])
    
    X_scaled = scaler.transform(X_new)          # ← This was missing!
    
    pred = model.predict(X_scaled)
    
    st.success(f"**Predicted compressive strength: {pred[0]:.2f} MPa**")



# 



# import streamlit as st
# import pickle
# import numpy as np

# # 1 Load the saved model
# with open('concrete.pkl', 'rb') as file:
#     model = pickle.load(file)

# st.title("Concrete Strength Prediction")
# st.write("Enter the mixture components to predict compressive strength.")

# # 2 Create Input Fields
# # We use columns to make the UI look cleaner
# col1, col2 = st.columns(2)

# with col1:
#     cement = st.number_input("Cement (kg/m^3)", value=500.8)
#     slag = st.number_input("Blast Furnace Slag (kg/m^3)", value=100.0)
#     ash = st.number_input("Fly Ash (kg/m^3)", value=100.0)
#     water = st.number_input("Water (kg/m^3)", value=300.0)

# with col2:
#     superplasticizer = st.number_input("Superplasticizer (kg/m^3)", value=13.0)
#     coarse = st.number_input("Coarse Aggregate (kg/m^3)", value=990.0)
#     fine = st.number_input("Fine Aggregate (kg/m^3)", value=900.0)
#     age = st.number_input("Age (Days)", value=28)

# # 3. Prediction Logic
# if st.button("Predict Strength"):
#     # Arrange inputs into the exact shape the model expects
#     input_data = np.array([[cement, slag, ash, water, superplasticizer, coarse, fine, age]])
#     # scale the input, as i have used Robost scaler in my pickel model file

#     prediction = model.predict(input_data)
    
#     st.success(f"The predicted compressive strength is: {prediction[0]:.2f} MPa")




