import streamlit as st
import pickle
import numpy as np
import pandas as pd

# --- 1. PAGE CONFIG & THEME ---
st.set_page_config(page_title="Laptop Price Predictor", page_icon="💻", layout="wide")

# Custom CSS for Dark Mode and Styling
st.markdown("""
    <style>
    .main { background-color: #0e1117; color: white; }
    .stSelectbox label, .stNumberInput label { color: #3eb4ff !important; font-weight: bold; }
    div.stButton > button:first-child {
        background-color: #3eb4ff;
        color: white;
        border-radius: 10px;
        height: 3em;
        width: 100%;
        font-weight: bold;
        border: none;
        transition: 0.3s;
    }
    div.stButton > button:hover {
        background-color: #0088ff;
        box-shadow: 0px 0px 15px #3eb4ff;
    }
    .prediction-box {
        background-color: #1e2130;
        padding: 20px;
        border-radius: 15px;
        border: 2px solid #3eb4ff;
        text-align: center;
        margin-top: 20px;
    }
    </style>
    """, unsafe_allow_html=True)

# --- 2. LOAD DATA & MODEL ---
pipe = pickle.load(open('pipe.pkl', 'rb'))
df = pickle.load(open('data.pkl', 'rb'))

# --- 3. HEADER & TOP ROBOT ---
col_head1, col_head2 = st.columns([1, 6])
with col_head1:
    # Top Robot Icon
    st.image("https://cdn-icons-png.flaticon.com/512/4712/4712139.png", width=100)
with col_head2:
    st.markdown("<h1 style='margin-bottom: 0;'>Laptop Price Predictor</h1>", unsafe_allow_html=True)
    st.markdown("<p style='color: #888;'>AI-Powered Estimation using Machine Learning</p>", unsafe_allow_html=True)

st.markdown("---")

# --- 4. INPUT SECTION ---
col1, col2 = st.columns(2)

with col1:
    company = st.selectbox('Brand', df['Company'].unique())
    type = st.selectbox('Type', df['TypeName'].unique())
    ram = st.selectbox('RAM (in GB)', [2, 4, 6, 8, 12, 16, 24, 32, 64])
    weight = st.number_input('Weight of the Laptop (kg)', value=1.5, step=0.1)
    touchscreen = st.selectbox('Touchscreen', ['No', 'Yes'])
    ips = st.selectbox('IPS Display', ['No', 'Yes'])

with col2:
    screen_size = st.number_input('Screen Size (inches)', value=15.6, step=0.1)
    resolution = st.selectbox('Screen Resolution', [
        '1920x1080', '1366x768', '1600x900', '3840x2160', '3200x1800', 
        '2880x1800', '2560x1600', '2560x1440', '2304x1440'
    ])
    
    cpu = st.selectbox('CPU Brand', df['Cpu_Brand'].unique())
    hdd = st.selectbox('HDD (in GB)', [0, 128, 256, 512, 1024, 2048])
    ssd = st.selectbox('SSD (in GB)', [0, 8, 128, 256, 512, 1024])
    gpu = st.selectbox('GPU Brand', df['Gpu brand'].unique())
    os = st.selectbox('OS', df['OS'].unique())

# --- 5. PREDICTION LOGIC ---
if st.button('Predict Price'):
    # PPI Calculation
    X_res = int(resolution.split('x')[0])
    Y_res = int(resolution.split('x')[1])
    ppi = ((X_res**2) + (Y_res**2))**0.5 / screen_size
    
    # Matching binary encoding
    ts = 1 if touchscreen == 'Yes' else 0
    ips_val = 1 if ips == 'Yes' else 0
    
    # Create DataFrame for prediction
    query = pd.DataFrame([[
        company, type, ram, weight, ts, ips_val, ppi, cpu, hdd, ssd, gpu, os
    ]], columns=['Company', 'TypeName', 'Ram', 'Weight', 'TouchScreen', 'Ips', 'ppi', 'Cpu_Brand', 'HDD', 'SSD', 'Gpu brand', 'OS'])
    
    # Predict (Real Price from Model)
    real_price = int(np.exp(pipe.predict(query)[0]))
    
    # --- UPDATE: PRICE RANGE LOGIC ---
    max_price = real_price
    min_price = max_price - 12000
    if min_price < 0: min_price = 0

    # --- RESULT UI WITH ROBOT ---
    st.markdown("---")
    res_col1, res_col2 = st.columns([1, 2])
    
    with res_col1:
        # Prediction Robot Icon (Thinking Robot)
        st.image("https://cdn-icons-png.flaticon.com/512/6231/6231405.png", width=180)
        st.write("### BEEP BOOP! Analysis Complete!")
        
    with res_col2:
        st.markdown(f"""
            <div class="prediction-box">
                <h2 style='color: white; margin-top: 0;'>Predicted Price Range</h2>
                <h1 style='color: #3eb4ff; font-size: 45px;'>₹ {min_price:,} - ₹ {max_price:,}</h1>
                <p style='color: white; font-weight: bold;'>The Maximum Market Price is: ₹ {max_price:,}</p>
                <p style='color: #888;'>My logic suggests a budget window of 12,000 below market value.</p>
            </div>
        """, unsafe_allow_html=True)