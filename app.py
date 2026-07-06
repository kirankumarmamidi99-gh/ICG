import streamlit as st
from PIL import Image
from utils.caption import generate_caption

st.set_page_config(
    page_title="Image Caption Generator",
    page_icon="🖼",
    layout="centered"
)

st.title("🖼 Image Caption Generator")

st.write("Upload an image and let AI describe it.")

uploaded_file = st.file_uploader(
    "Choose an Image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:

    image = Image.open(uploaded_file)

    st.image(image, caption="Uploaded Image", use_container_width=True)

    if st.button("Generate Caption"):

        with st.spinner("Generating Caption..."):

            caption = generate_caption(image)

        st.success("Caption Generated!")

        st.subheader("AI Caption")

        st.write(caption)