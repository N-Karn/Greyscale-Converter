import streamlit as st
from PIL import Image

with st.expander("Start Camera"):
    camera_image = st.camera_input("Camera")
with st.expander("Convert exiting image"):
    upload_image = st.file_uploader("Upload Image")

if camera_image or upload_image:
    img = Image.open(camera_image or upload_image)
    grey_img = img.convert("L")
    st.image(grey_img)
