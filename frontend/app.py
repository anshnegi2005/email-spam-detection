
import streamlit as st
import joblib

# Load model and vectorizer


model = joblib.load("frontend/model.pkl")
cv = joblib.load("frontend/cv.pkl")

st.title("📧 Email Spam Detection")
st.write("Check whether an email is Spam or Not Spam.")

st.divider()

email = st.text_area("Enter your email message:")

if st.button("Check Email"):

    if email.strip() == "":
        st.warning("Please enter an email first.")

    else:
        email_vector = cv.transform([email])

        prediction = model.predict(email_vector)

        if prediction[0] == 1:
            st.error("🚨 This is a Spam Email!")

        else:
            st.success("✅ This is a Valid Email!")
