import streamlit as st
import  cv2

st.title("Machine Learning")
st.write("Hello world")
st.write("Deep Learning")
st.write("Gen AI")
#a=st.number_input("Enter a number")
#st.text(a)
img=cv2.imread("butterfly-on-leaf.jpg")
st.image(img)
Height=st.slider("select the height",100,500)
width=st.slider("select the width",100,500)


img1=cv2.resize(img,(width,Height))

st.image(img1)

