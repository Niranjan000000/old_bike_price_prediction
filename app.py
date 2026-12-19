import streamlit as st
import joblib
import pandas as pd
model=joblib.load("old_bike_price_model.pkl")
st.title('Old bike sale price prediction')
st.header("Enter bike details")
model_name=st.text_input("Enter model name of your bike")
model_year=st.number_input("Enter model year of your bike ")
kms_driven=st.number_input("Enter totall run km of your bike")
owner=st.selectbox("Owner",["First Owner","Second Owner","Third Owner"])
location=st.text_input("Enter selling location")
mileage=st.number_input("Enter current mileage of your bike")
power=st.number_input("Enter Power of your bike")

model_columns = joblib.load("Old_Bike_Price_Predictions.pkl")
input_data={
    'model_name':[model_name],
    'model_year':[model_year],
    'kms_driven':[kms_driven],
    'owner':[owner],
    'location':[location],
    'mileage':[mileage],
    'power':[power]
}
input_df=pd.DataFrame(input_data)

input_df=pd.get_dummies(input_df,drop_first=True)
input_df = input_df.reindex(
    columns=model_columns,
    fill_value=0
)
if st.button("Predict Price"):
    prediction=model.predict(input_df)
    st.success(f"Estimated Bike Price: {prediction[0]:,.2f}")