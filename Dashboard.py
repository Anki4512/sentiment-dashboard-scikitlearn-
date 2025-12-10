import streamlit as st
import time 
import Brain
st.title("Live Sentiment Dashboard")
vectorizer, clf = Brain.load_model()
placeholder = st.empty()
while True:
    # Get the prediction using our tools
    tweet, prediction = Brain.get_prediction(vectorizer, clf)
    if prediction == 1:
        label = "Positive 🙂"
    else:
        label = "Negative 🙁"
    
    # Display the result
    # We use the placeholder to overwrite the previous text
    placeholder.write(f"Tweet: {tweet} \n\n Prediction: {label}")
    
    # Wait a bit
    time.sleep(1)