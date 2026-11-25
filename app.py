import numpy as np
import streamlit as st
import torch
from PIL import Image, ImageOps

from model import DigitNet

st.title("Handwritten Digit Classifier")
st.write("Upload a photo of one digit, dark on a light background.")


@st.cache_resource          # run this function only once
def load_model():
    model = DigitNet()
    state = torch.load("weights.pt", map_location="cpu")
    model.load_state_dict(state)
    model.eval()            # inference mode
    return model


model = load_model()

file = st.file_uploader("Choose an image", type=["png", "jpg", "jpeg"])

if file is not None:
    img = Image.open(file).convert("L")     # grayscale
    img = ImageOps.invert(img)              # white digit on black
    img = img.resize((28, 28))
    x = torch.tensor(np.array(img), dtype=torch.float32) / 255
    x = x.unsqueeze(0)                      # shape (1, 28, 28)

    with torch.no_grad():
        probs = torch.softmax(model(x), dim=1)[0]

    st.image(img, caption="What the model sees", width=150)
    st.metric("Prediction", int(probs.argmax()))
    st.bar_chart(probs.numpy())
