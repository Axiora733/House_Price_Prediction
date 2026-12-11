import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

# Page configuration
st.set_page_config(
    page_title="House Price Prediction",
    page_icon="🏠",
    layout="centered"
)

# Load trained model
MODEL_PATH = Path(__file__).parent / "house_price_model.pkl"

try:
    model = joblib.load(MODEL_PATH)
except Exception as e:
    st.error(f"Unable to load model: {e}")
    st.stop()


# Custom CSS
st.markdown("""
<style>

/* Remove extra space above the page */
[data-testid="stHeader"] {
    height: 0rem !important;
    visibility: hidden !important;
}

[data-testid="stAppViewBlockContainer"] {
    padding-top: 0rem !important;
}

[data-testid="stAppViewContainer"] > .main {
    padding-top: 0rem !important;
}

.main .block-container {
    padding-top: 0rem !important;
    padding-bottom: 2rem !important;
}

/* Main background */
.stApp {
    background-color: #0f172a;
    color: white;
}

/* Rounded heading box */
div[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: #e2e8f0 !important;
    border: 2px solid #38bdf8 !important;
    border-radius: 25px !important;
    padding: 15px 20px !important;
}

/* Heading in navy blue */
div[data-testid="stVerticalBlockBorderWrapper"] h1 ,
div[data-testid="stVerticalBlockBorderWrapper"] h1 span{
    color: #000080 !important;
    text-align: center !important;
    font-weight: 800 !important;
    text-transform: uppercase !important;
}

/* Subtitle */
div[data-testid="stVerticalBlockBorderWrapper"] p {
    color: #334155 !important;
    text-align: center !important;
}

/* Section headings */
h2, h3 {
    color: #38bdf8 !important;
}

/* Labels */
.stApp label {
    color: white !important;
}

/* White number input boxes */
div[data-testid="stNumberInput"] input {
    background-color: white !important;
    color: #111827 !important;
    border: 1px solid #cbd5e1 !important;
    border-radius: 8px !important;
}

/* Prediction button */
div.stButton > button {
    width: 100%;
    background-color: #0284c7;
    color: white;
    border: none;
    border-radius: 10px;
    padding: 10px;
    font-weight: bold;
}

div.stButton > button:hover {
    background-color: #0369a1;
    color: white;
}

/* Prediction result */
.result-box {
    background-color: #164e63;
    border: 2px solid #38bdf8;
    border-radius: 15px;
    padding: 20px;
    text-align: center;
    margin-top: 20px;
}

</style>
""", unsafe_allow_html=True)


# Heading
with st.container(border=True):
     st.markdown("""
<div style="
    color: #C4B5FD;
    text-align: center;
    font-size: 36px;
    font-weight: 800;
    font-family: Arial, sans-serif;
">
    HOUSE PRICE PREDICTION
</div>
""", unsafe_allow_html=True)
     st.markdown("""
        <p style="text-align:center; color:#F5D98E; font-size: 16px;">
                 Smart property price estimation powered by Machine Learning.
        </p>
        """,unsafe_allow_html=True
    )


# City and locality details
localities = {
    "Chennai": [
        "Adyar", "Anna Nagar", "Velachery", "Porur",
        "Tambaram", "Medavakkam", "Ambattur", "Guindy"
    ],
    "Coimbatore": [
        "RS Puram", "Gandhipuram", "Peelamedu",
        "Saravanampatty", "Singanallur", "Vadavalli"
    ],
    "Villupuram": [
        "Salamedu", "Koliyanur", "Valavanur",
        "Kandamangalam", "Mundiyampakkam", "Kedar",
        "Vikravandi", "Tindivanam", "Gingee",
        "Marakkanam", "Mailam", "Vanur", "Olakkur",
        "Arakandanallur", "Vazhudareddy"
    ],
    "Cuddalore": [
        "Cuddalore OT", "Manjakuppam", "Thirupapuliyur",
        "Chidambaram", "Panruti", "Neyveli", "Virudhachalam"
    ],
    "Salem": [
        "Fairlands", "Hasthampatti", "Ammapet",
        "Suramangalam", "Meyyanur", "Attur", "Mallur"
    ],
    "Tiruchirappalli": [
        "Srirangam", "Thillai Nagar", "KK Nagar",
        "Woraiyur", "Cantonment"
    ],
    "Madurai": [
        "Anna Nagar", "KK Nagar", "Tallakulam",
        "Vilangudi", "Thirunagar"
    ],
    "Erode": [
        "Perundurai", "Thindal", "Surampatti",
        "Veerappanchatram"
    ],
    "Tiruppur": [
        "Avinashi", "Palladam", "Tiruppur North",
        "Tiruppur South", "Mangalam"
    ],
    "Vellore": [
        "Katpadi", "Gandhi Nagar", "Sathuvachari", "Thorapadi"
    ],
    "Thanjavur": [
        "Medical College Road", "Pudukkottai Road",
        "Nanjikottai", "Vallam"
    ],
    "Kanchipuram": [
        "Enathur", "Pillaiyarpalayam", "Orikkai",
        "Olimuhamedpet"
    ],
    "Chengalpattu": [
        "Maraimalai Nagar", "Guduvanchery",
        "Singaperumal Koil", "Mahindra World City"
    ],
    "Tirunelveli": [
        "Palayamkottai", "Vannarpettai",
        "Thachanallur", "Melapalayam"
    ],
    "Dindigul": [
        "Natham Road", "Begampur", "Palani Road", "Thadikombu"
    ],
    "Thoothukudi": [
        "Millerpuram", "Bryant Nagar",
        "Thoothukudi Town", "Ettayapuram Road"
    ],
    "Kanyakumari": [
        "Nagercoil", "Marthandam", "Colachel", "Kuzhithurai"
    ],
    "Puducherry": [
        "Lawspet", "White Town", "Muthialpet",
        "Ariyankuppam", "Reddiarpalayam"
    ]
}


# Property details
st.subheader("Enter Property Details")

city = st.selectbox(
    "Select City",
    list(localities.keys())
)

locality = st.selectbox(
    "Select Locality",
    localities[city]
)

property_type = st.selectbox(
    "Property Type",
    ["Independent House", "Apartment"]
)


# BHK and Area side by side
col1, col2 = st.columns(2)

with col1:
    bhk = st.number_input(
        "Number of BHK",
        min_value=1,
        max_value=10,
        value=2,
        step=1
    )

with col2:
    area = st.number_input(
        "Area (sq.ft)",
        min_value=100,
        max_value=10000,
        value=1000,
        step=100
    )


# Prediction
if st.button("Predict House Price"):

    input_data = pd.DataFrame({
        "City": [city],
        "Locality": [locality],
        "Property_Type": [property_type],
        "BHK": [bhk],
        "Area_sqft": [area]
    })

    try:
        prediction = model.predict(input_data)[0]

        st.markdown(
            f"""
            <div class="result-box">
                <h3 style="color:white;">Estimated House Price</h3>
                <h1 style="color:#67e8f9;">
                    ₹ {prediction:.2f} Lakhs
                </h1>
                <p style="color:#cbd5e1;">
                    Approximate price predicted by the ML model.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

    except Exception as e:
        st.error(f"Prediction failed: {e}")

