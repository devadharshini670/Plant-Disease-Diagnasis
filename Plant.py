import streamlit as st
import json
from PIL import Image

with open("plants.json", "r") as file:
    plant_data = json.load(file)["plants"]


st.title("Plant Disease Diagnosis System")
img = Image.open("image.png")
st.title("🌱 Plant Disease Diagnosis System")
st.image(img,width=1000)

st.markdown(
    "<h4 style='text-align: center;'><i><b>The Plant Disease Diagnosis System enables users to identify potential plant health issues by selecting a plant and entering the symptoms they observe </b></i></h4>", 
    unsafe_allow_html=True
)
plant_options = list(plant_data.keys()) + ["Other"]
selected_plant = st.selectbox("Select a plant:", plant_options)


if selected_plant == "Other":
    custom_plant = st.text_input("Enter the plant name:")
    if custom_plant:
        if custom_plant in plant_data:
            st.success(f"✅ {custom_plant} found in our database!")
            selected_plant = custom_plant
        else:
            st.error("❌ Sorry for the inconvenience. We do not have sufficient data for this plant.")
            selected_plant = None
else:
    custom_plant = None


if selected_plant:
    user_symptom = st.text_input("Enter the symptom you observe:")
    if st.button("Diagnose"):
        plant_symptoms = plant_data[selected_plant]["symptoms"]
        diagnosis = plant_data[selected_plant]["diagnosis"]

        if user_symptom.lower() in [s.lower() for s in plant_symptoms]:
            st.success(f"🔍 Diagnosis for {selected_plant}: {diagnosis}")
        else:
            st.warning("⚠️ Symptom not recognized. Please try with another symptom.")
