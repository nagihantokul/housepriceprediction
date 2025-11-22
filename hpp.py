import streamlit as st
import pickle

#Load the pickle file
with open("hpp2.pkl", "rb") as pickleFile:
    model = pickle.load(pickleFile)

#Streamlit app layout
st.title("House Price Prediction App!")
st.image("house.jpg", width = 400)

#Function to encode ocean proximity
def encode_ocean_proximity(ocean_proximity):
    ocean_mapping = {
        "<1H OCEAN" : [1, 0, 0, 0, 0],
        "<INLAND" : [0, 1, 0, 0, 0],
        "<ISLAND" : [0, 0, 1, 0, 0],
        "<NEAR BAY" : [0, 0, 0, 1, 0],
        "<NEAR OCEAN" : [0, 0, 0, 0, 1],
    }
    return ocean_mapping.get(ocean_proximity,[0, 0, 0 ,0 ,0])
#Function to make prediction
def PricePrediction(housing_median_age, median_income, ocean_proximity):
    #Combine the features and encode the ocean_proximity
    features = [housing_median_age, median_income] + encode_ocean_proximity(ocean_proximity)
    return model.predict([features])[0]

#Sidebar Instructions
st.sidebar.header("How to Use!")
instructions = """
1. Enter the details of the house in the form below.
2. Click "Predict" to see the astimated price.
3. Adjust values to test difference scenarios. 
**Example:** A 2000 sqft house, 3 bedrooms, 2 bathrooms, with garage location 1
"""

st.sidebar.markdown(instructions)
st.sidebar.info("Data source and model details can be provided here.")

#Main content 
st.subheader("Enter House Details!")
col1, col2 = st.columns(2)

#User inputs in column 1
with col1:
    housing_median_age = st.number_input('Housing Median Age:', min_value=0, value=41)
    median_income = st.number_input('Median Income:', min_value=0.0, format='%.4f', value=8.3252)
    ocean_proximity = st.selectbox('Ocean Proximity:',['<1H OCEAN', 'INLAND', 'ISLAND', 'NEAR BAY', 'NEAR OCEAN'])

#Predict button and results
if st.button("Predict Price"):
    predicted_price = PricePrediction(housing_median_age, median_income, ocean_proximity)
    st.success(f"Predicted Median House Value: $ { predicted_price:,.2f}")
    st.balloons()