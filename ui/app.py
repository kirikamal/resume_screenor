import streamlit as st
import requests
import json

st.title("Resume Screenor")

uploaded_file = st.file_uploader("Upload a resume (PDF)", type="pdf")

if uploaded_file is not None:
    st.write("File uploaded successfully!", uploaded_file.name)
    print("File uploaded successfully:", uploaded_file.name)

    if st.button("Evaluate Resume"):
        response = requests.post(
            "http://localhost:8000/screening/",
            files={"resume": uploaded_file}
        )
        if response.status_code == 200:
            st.write("Resume processed successfully!")

            try:
                print("Raw response text:", response.text)
                response_data = response.text

                st.write("Evaluation result: ", response_data)
            except ValueError as e:
                st.write("Error parsing JSON response:", response.text)
                print("Error parsing JSON response:", response.text)
        else:
            st.write("Error processing resume:", response.text)
            print("Error processing resume:", response.text)
