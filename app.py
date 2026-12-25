
import streamlit as st
import pandas as pd
import joblib

# Load trained model
model = joblib.load("house_price_model.pkl")

# Page configuration
st.set_page_config(
    page_title="EstateValue | Property Valuation",
    page_icon="⌂",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Input fields
input_keys = [
    "crim", "zn", "indus", "chas", "nox", "rm",
    "age", "dis", "rad", "tax", "ptratio", "lstat"
]


# Reset function
def reset_inputs():
    for key in input_keys:
        st.session_state[key] = 0

    st.session_state.pop("prediction", None)


# Initialize session state
for key in input_keys:
    if key not in st.session_state:
        st.session_state[key] = 0


# Custom CSS
st.markdown("""
<style>

/* Overall page */
.stApp {
    background-color: #f7f5f0;
    color: #292a27;
}

.block-container {
    max-width: 1150px;
    padding-top: 1.5rem;
    padding-bottom: 3rem;
}

/* Typography */
html, body, [class*="css"] {
    font-family: "Arial", sans-serif;
}

h1, h2, h3, h4 {
    color: #292a27 !important;
}

/* Navigation */
.navbar {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 15px 0 22px 0;
    border-bottom: 1px solid #dedbd3;
    margin-bottom: 40px;
}

.brand {
    font-size: 25px;
    font-weight: 700;
    letter-spacing: -1px;
    color: #292a27;
}

.brand span {
    color: #a47b49;
}

.nav-text {
    color: #77746d;
    font-size: 14px;
    letter-spacing: 1px;
}

/* Hero */
.hero {
    background: #eeebe3;
    border-radius: 16px;
    padding: 55px 45px;
    margin-bottom: 40px;
    border: 1px solid #e2ded4;
}

.hero-tag {
    color: #997345;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 2px;
    text-transform: uppercase;
}

.hero-title {
    color: #292a27;
    font-size: 43px;
    line-height: 1.2;
    font-weight: 700;
    letter-spacing: -1.5px;
    margin-top: 15px;
    margin-bottom: 15px;
}

.hero-description {
    color: #77746d;
    font-size: 16px;
    line-height: 1.7;
    max-width: 600px;
}

/* Section headings */
.section-heading {
    font-size: 25px;
    font-weight: 700;
    color: #292a27;
    margin-bottom: 5px;
}

.section-subtitle {
    color: #817d75;
    font-size: 14px;
    margin-bottom: 25px;
}

/* Input labels */
.stNumberInput label,
.stSelectbox label {
    color: #484740 !important;
    font-size: 13px !important;
    font-weight: 600 !important;
}

/* Input boxes */
.stNumberInput input {
    background-color: #ffffff !important;
    color: #292a27 !important;
    border: 1px solid #d9d5cb !important;
    border-radius: 8px !important;
    min-height: 43px;
}

div[data-baseweb="select"] {
    background-color: #ffffff !important;
    border-radius: 8px !important;
}

div[data-baseweb="select"] * {
    color: #292a27 !important;
}

/* Input focus */
.stNumberInput input:focus {
    border-color: #a47b49 !important;
    box-shadow: 0 0 0 1px #a47b49 !important;
}

/* Buttons */
div.stButton > button {
    border-radius: 8px !important;
    min-height: 48px !important;
    font-size: 14px !important;
    font-weight: 600 !important;
    transition: 0.2s ease;
}

/* Main button */
div.stButton > button[kind="primary"] {
    background-color: #292a27 !important;
    color: #ffffff !important;
    border: 1px solid #292a27 !important;
}

div.stButton > button[kind="primary"]:hover {
    background-color: #a47b49 !important;
    border-color: #a47b49 !important;
    color: #ffffff !important;
}

/* Secondary button */
div.stButton > button[kind="secondary"] {
    background-color: transparent !important;
    color: #55534d !important;
    border: 1px solid #c9c3b8 !important;
}

div.stButton > button[kind="secondary"]:hover {
    background-color: #eeebe3 !important;
    border-color: #a47b49 !important;
}

/* Result */
.result-card {
    background-color: #292a27;
    border-radius: 14px;
    padding: 35px;
    text-align: center;
    margin-top: 25px;
    border: 1px solid #a47b49;
}

.result-caption {
    color: #c9c3b8;
    font-size: 13px;
    letter-spacing: 2px;
    text-transform: uppercase;
}

.result-price {
    color: #e5c18c;
    font-size: 42px;
    font-weight: 700;
    margin: 12px 0;
}

.result-note {
    color: #c9c3b8;
    font-size: 13px;
}

/* Footer */
.footer {
    border-top: 1px solid #dedbd3;
    margin-top: 55px;
    padding-top: 22px;
    text-align: center;
    color: #817d75;
    font-size: 12px;
    line-height: 2;
}

/* Hide Streamlit branding */
#MainMenu {
    visibility: hidden;
}

footer {
    visibility: hidden;
}

header[data-testid="stHeader"] {
    background: transparent;
}

</style>
""", unsafe_allow_html=True)


# Navigation
st.markdown("""
<div class="navbar">
    <div class="brand">Estate<span>Value.</span></div>
    <div class="nav-text">PROPERTY VALUATION</div>
</div>
""", unsafe_allow_html=True)


# Hero section
st.markdown("""
<div class="hero">
    <div class="hero-tag">A Smarter Way to Value Property</div>
    <div class="hero-title">
        Discover Your Property's<br>
        Estimated Value.
    </div>
    <div class="hero-description">
        Get an estimated property value based on property
        characteristics and neighbourhood information.
        Enter your details below to get started.
    </div>
</div>
""", unsafe_allow_html=True)


# Property form heading
st.markdown(
    '<div class="section-heading">Property Information</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-subtitle">'
    'Please provide the following details to estimate the property value.'
    '</div>',
    unsafe_allow_html=True
)


# Property inputs
col1, col2, col3 = st.columns(3, gap="large")

with col1:
    st.markdown("#### Location Details")

    crim = st.number_input(
        "Crime Rate",
        min_value=0.0,
        key="crim",
        help="Per capita crime rate in the neighbourhood."
    )

    zn = st.number_input(
        "Residential Land Zone",
        min_value=0.0,
        key="zn"
    )

    indus = st.number_input(
        "Business Area Proportion",
        min_value=0.0,
        key="indus"
    )

    chas = st.selectbox(
        "Charles River Location",
        [0, 1],
        format_func=lambda x: "Yes" if x == 1 else "No",
        key="chas"
    )

with col2:
    st.markdown("#### Property Characteristics")

    nox = st.number_input(
        "Air Pollution Level",
        min_value=0.0,
        key="nox"
    )

    rm = st.number_input(
        "Average Number of Rooms",
        min_value=0.0,
        key="rm"
    )

    age = st.number_input(
        "Older Property Percentage",
        min_value=0.0,
        max_value=100.0,
        key="age"
    )

    dis = st.number_input(
        "Distance to Employment Centres",
        min_value=0.0,
        key="dis"
    )

with col3:
    st.markdown("#### Neighbourhood Details")

    rad = st.number_input(
        "Highway Accessibility Index",
        min_value=0,
        key="rad"
    )

    tax = st.number_input(
        "Property Tax Rate",
        min_value=0,
        key="tax"
    )

    ptratio = st.number_input(
        "Pupil-Teacher Ratio",
        min_value=0.0,
        key="ptratio"
    )

    lstat = st.number_input(
        "Neighbourhood Demographic Indicator",
        min_value=0.0,
        max_value=100.0,
        key="lstat"
    )


# Action buttons
st.markdown("<br>", unsafe_allow_html=True)

predict_col, reset_col = st.columns([2, 1])

with predict_col:
    predict_button = st.button(
        "Calculate Estimated Value",
        type="primary",
        use_container_width=True
    )

with reset_col:
    st.button(
        "Reset Details",
        type="secondary",
        use_container_width=True,
        on_click=reset_inputs
    )


# Prediction logic
if predict_button:

    st.session_state.pop("prediction", None)

    required_values = [
        nox, rm, dis, rad, tax, ptratio, lstat
    ]

    if any(value <= 0 for value in required_values):
        st.warning(
            "Please enter positive values for all required property details."
        )

    else:
        input_data = pd.DataFrame([{
            "CRIM": crim,
            "ZN": zn,
            "INDUS": indus,
            "CHAS": chas,
            "NOX": nox,
            "RM": rm,
            "AGE": age,
            "DIS": dis,
            "RAD": rad,
            "TAX": tax,
            "PTRATIO": ptratio,
            "LSTAT": lstat
        }])

        prediction = model.predict(input_data)[0]

        st.session_state["prediction"] = prediction


# Display result
if "prediction" in st.session_state:

    prediction = st.session_state["prediction"]

    st.markdown(
        f"""
        <div class="result-card">
            <div class="result-caption">
                Your Estimated Property Value
            </div>
            <div class="result-price">
                ${prediction * 1000:,.2f}
            </div>
            <div class="result-note">
                Estimated value based on the information provided
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )


# Disclaimer
st.markdown("""
<div class="footer">
    Property valuations are estimates and not guaranteed market prices.
    <br>
    Educational project using historical housing data.
    <br><br>
    © 2026 EstateValue. All rights reserved.
</div>
""", unsafe_allow_html=True)
