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
masses = {"H": 1.008, "C": 12.011, "O": 15.999} 
st.title("Molar Mass Calculator") 
c = st.number_input("fluor atoms", 0, 20, 6) 
h = st.number_input("Nitrogen atoms", 0, 40, 12) 
o = st.number_input("Iron atoms", 0, 20, 6) 
M = c*masses["C"] + h*masses["H"] + o*masses["O"] 
st.metric("Molar mass", f"{M:.2f} g/mol")
import streamlit as st 
st.title("pH Explorer") 
pH = st.slider("pH", 0.0, 14.0, 7.0, 0.1) 
# TODO 1: h = 10 ** (-pH)  (mol/L) 
# TODO 2: show h with st.metric 
# TODO 3: acidic / neutral / basic message
