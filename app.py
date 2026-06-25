import streamlit as st
import tensorflow as tf
import numpy as np
from tensorflow import keras
from PIL import Image, ImageOps

st.title("🔢 Handwritten Digit Classifier")

try:
    model = keras.models.load_model("model.h5")
except Exception as e:
    st.error("model unavailable")
    st.stop()

input_file = st.file_uploader("click to choose the image", type=["png","jpg","jpeg"])
if input_file is not None:
    img = Image.open(input_file)
    st.image(img, caption='Uploaded Image', width=200)
    img = img.resize((28,28))
    img = ImageOps.grayscale(img)
    
    # AI MODELS EXPECT WHITE TEXT ON BLACK BACKGROUND!
    # If the user uploads a black drawing on a white paper, we must invert the colors.
    if np.mean(np.array(img)) > 127:
        img = ImageOps.invert(img)
        
    imgarray = np.array(img)
    imgarray = imgarray.astype(float)/255.0
    imgarray = imgarray.reshape(1, 28, 28, 1)

    pred_prob = model.predict(imgarray)
    pred = np.argmax(pred_prob, axis=1)
    confidence = np.max(pred_prob) * 100
    st.header(f"Number in image: {pred}\nConfidence: {confidence:.2f}%")


