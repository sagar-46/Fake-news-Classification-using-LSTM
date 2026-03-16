import streamlit as st
import tensorflow as tf
import pickle
import json
from tensorflow.keras.preprocessing.sequence import pad_sequences

st.set_page_config(page_title="Fake News Detector", page_icon="📰")

model = tf.keras.models.load_model("lstm_model.keras")

with open("tokenizer.pkl", "rb") as f:
    tokenizer = pickle.load(f)

# Load config
with open("config.json") as f:
    config = json.load(f)

sent_len = config["sent_len"]

st.title("📰 Fake News Classifier")
st.write("Enter a news headline or article to check if it is Fake or Real.")

# User input
news_text = st.text_area("Enter News Text")

if st.button("Predict"):

    if news_text.strip() == "":
        st.warning("Please enter some text.")
    else:
        # Convert text to sequence
        seq = tokenizer.texts_to_sequences([news_text])

        # Pad sequence
        padded = pad_sequences(seq, maxlen=sent_len)

        # Prediction
        prediction = model.predict(padded)

        if prediction > 0.5:
            st.error("🚨 Fake News")
        else:
            st.success("✅ Real News")

