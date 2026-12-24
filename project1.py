import re
import pytesseract
import streamlit as st
from PIL import Image

st.title("Bill Splitter")
people = st.number_input("People",min_value = 1, value = 2)
file = st.file_uploader("Receipt photo", type = ["png", "jpg", "jpeg"])
if file:
    image = Image.open(file)
    text = pytesseract.image_to_string(image)

    st.write("Extracted Text:")
    st.write
    amounts = re.findall(r"\d+\.\d{2}", text)
    if amounts:
        total = float(amounts[-1])
        st.write("Total:", total)
        st.write("Each person pays:", round(total / people, 2))
    else:
        st.warning("No amount found on the receipt.")
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
