import streamlit as st
import pickle
import numpy as np

# ===========================
# Load Trained Model
# ===========================
with open("model.pickle", "rb") as file:
    model = pickle.load(file)

# ===========================
# Streamlit Page Settings
# ===========================
st.set_page_config(
    page_title="Energy Efficiency Prediction",
    page_icon="🏠",
    layout="centered"
)

st.title("🏠 Energy Efficiency Prediction")
st.markdown("### Predict Heating Load of a Building")
st.write("Enter the building characteristics below.")

st.divider()

# ===========================
# Input Fields
# ===========================

relative_compactness = st.number_input(
    "Relative Compactness",
    min_value=0.50,
    max_value=1.00,
    value=0.98,
    step=0.01
)

surface_area = st.number_input(
    "Surface Area",
    min_value=300.0,
    max_value=900.0,
    value=514.5
)

wall_area = st.number_input(
    "Wall Area",
    min_value=200.0,
    max_value=500.0,
    value=294.0
)

roof_area = st.number_input(
    "Roof Area",
    min_value=100.0,
    max_value=300.0,
    value=110.25
)

overall_height = st.selectbox(
    "Overall Height",
    [3.5, 7.0]
)

orientation = st.selectbox(
    "Orientation",
    [2, 3, 4, 5]
)

glazing_area = st.selectbox(
    "Glazing Area",
    [0.0, 0.10, 0.25, 0.40]
)

glazing_distribution = st.selectbox(
    "Glazing Area Distribution",
    [0, 1, 2, 3, 4, 5]
)

st.divider()

# ===========================
# Prediction
# ===========================

if st.button("Predict Heating Load"):

    x = np.array([[
        relative_compactness,
        surface_area,
        wall_area,
        roof_area,
        overall_height,
        orientation,
        glazing_area,
        glazing_distribution
    ]])

    prediction = model.predict(x)

    st.success(f"### 🔥 Predicted Heating Load: {prediction[0]:.2f} kWh/m²")

    st.divider()

    st.subheader("Energy Efficiency Rating")

    if prediction[0] < 20:
        st.success("🟢 Excellent Energy Efficiency")

    elif prediction[0] < 35:
        st.info("🟡 Good Energy Efficiency")

    elif prediction[0] < 50:
        st.warning("🟠 Moderate Energy Efficiency")

    else:
        st.error("🔴 Poor Energy Efficiency")

    st.divider()

    st.subheader("Recommendations")

    if prediction[0] >= 50:
        st.write("""
- Improve wall insulation
- Increase glazing efficiency
- Reduce surface area exposure
- Optimize building orientation
        """)

    elif prediction[0] >= 35:
        st.write("""
- Use energy-efficient windows
- Improve roof insulation
- Consider better glazing distribution
        """)

    else:
        st.write("""
✅ Building has good energy efficiency.

Maintain current insulation and glazing quality.
        """)

st.divider()

st.markdown(
"""
**Developed using**
- Streamlit
- Python
- Scikit-learn
- Random Forest Regression
"""
)
