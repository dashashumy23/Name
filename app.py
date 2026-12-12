import streamlit as st
import cv2
import numpy as np
import io
from PIL import Image

st.set_page_config(page_title='Smart Photo Editor', layout='wide')
st.title("📸 Smart Photo Editor")
st.write("Завантажте фото та застосуйте до нього інтелектуальні фільтри!")

st.sidebar.header('Filter setup')
uploaded_file = st.sidebar.file_uploader("Оберіть зображення...", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    img_array = np.array(image)

    col1,col2 = st.columns(2)

    with col1:
        st.subheader('Original photo')
        st.image(img_array,use_container_width=True)

    filter_option = st.sidebar.selectbox(
        'Choose the filter:',
        ["Original", 'White-Black',
         'Blur', 'Saturation',
         'Contrast', 'Inversion',
         'Sepia', 'Draw'])

    processed_img = img_array.copy()

    if  filter_option ==  'White-Black':
        gray = cv2.cvtColor(img_array, cv2.COLOR_RGB2GRAY)
        processed_img = cv2.cvtColor(gray, cv2.COLOR_GRAY2RGB)

    elif filter_option == 'Blur':
        processed_img = cv2.GaussianBlur(img_array, (15,15), 0)

    elif filter_option == 'Saturation':
        processed_img = cv2.convertScaleAbs(img_array, alpha=1, beta=50)

    elif filter_option == 'Contrast':
        processed_img = cv2.convertScaleAbs(img_array, alpha=1.7, beta=0)

    elif filter_option == 'Inversion':
        processed_img = 255-img_array

    elif filter_option == 'Sepia':
        matrix = np.array([[0.393, 0.769, 0.189],
                           [0.349, 0.686, 0.168],
                           [0.272, 0.534, 0.131]])
        processed_img = cv2.transform(img_array, matrix)
        processed_img = np.clip(processed_img, 0 , 255).astype(np.uint8)
    elif filter_option == 'Draw':
        gray = cv2.cvtColor(img_array, cv2.COLOR_RGB2GRAY)
        invert = 255-gray
        blur = cv2.GaussianBlur(invert, (15,15), 0)
        processed_img = cv2.divide(gray, 255-blur, scale=256.0)

    with col2:
        st.subheader("Оброблена фотографія")
        st.image(processed_img, use_container_width=True)

        result_image = Image.fromarray(processed_img)
        buf = io.BytesIO()
        result_image.save(buf, format='jpeg')
        byte_im = buf.getvalue()

        st.download_button(
            label="💾 Завантажити результат",
            data=byte_im,
            file_name="smart_edit.jpg",
            mime="image/jpeg"
        )
else:
    st.info("Будь ласка, завантажте зображення в бічній панелі, щоб розпочати роботу.")
