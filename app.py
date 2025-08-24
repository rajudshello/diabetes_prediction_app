import numpy as np
import pickle
import streamlit as st

loaded_model = pickle.load(open('trained_model.sav', 'rb'))

#create a function for prediction

def diabetes_prediction(input_data):    
    # change to numpy array
    my_numpy_array= np.asarray(input_data)
    #reshape the array as we are only prdictiong for one instance or one value. 
    input_data_reshaped = my_numpy_array.reshape(1, -1)
    #standardized_my_test_data = scaler.transform(input_data_reshaped)
    prediction = loaded_model.predict(input_data_reshaped)
    if(prediction[0] == 0):
        return "The person is Non-Diabetic"
    else:
        return "The person is Diabetic"
    

def main():
    #Giving a title
    st.title('Diabetes Prediction System - App')
    #Getting Input Data From User

    pregnancies = st.text_input("Number of Pregnancies")
    glucose = st.text_input("Glucose")
    blood_pressure = st.text_input("Blood Pressure")
    skin_thickness =st.text_input("Skin Thickness")
    insulin =st.text_input("Insulin")
    bmi = st.text_input("BMI")
    dpf = st.text_input("Diabetespedigreefunction")
    age = st.text_input("Age")

    #main code for prediction
    diagnosis = ''

    #Creating a button for prediction
    if st.button("Diabetes Test Result: "):
        diagnosis = diabetes_prediction([pregnancies, glucose, blood_pressure, skin_thickness, insulin, bmi, dpf, age])

    st.success(diagnosis)

if __name__ == '__main__':
        main()

