import streamlit as st

st.title("Ideal Gas Law Calculator") 
R = 0.082057  # L*atm/(mol*K)

n = st.number_input("Moles (mol)", 0.1, 10.0, 1.0) 
T = st.slider("Temperature (K)", 200, 500, 298) 
V = st.slider("Volume (L)", 1.0, 50.0, 24.5) 

P = n * R * T / V 
st.metric("Pressure", f"{P:.2f} atm") 
st.latex(r"P = \frac{nRT}{V}")

T = st.slider("Temperature (C)", -20, 120, 25) 
if T <= 0: 
  st.info("Solid (ice)") 
elif T < 100: 
  st.success("Liquid water") 
else: 
  st.warning("Gas (steam)")
