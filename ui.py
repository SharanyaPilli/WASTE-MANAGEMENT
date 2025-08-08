import streamlit as st
from tensorflow.keras.models import load_model
import cv2
import numpy as np

ml=load_model("D:\\WASTE-MANAGEMENT\\DATASET\\waste_management.h5")

class_name=["Non-Recyclable","Organic","Recyclable"]
st.set_page_config(page_title="Waste management",layout="Wide")

st.title("♻️ Waste Management 🗑️")

def draw_predict(frame):
    gray=cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
    blur=cv2.GaussianBlur(gray,(5,5),0)
    _,thresh=cv2.threshold(blur,60,255,cv2.THRESH_BINARY)
    conour,_-cv2.findContours(thresh,cv2,RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
    for c in conour:
        area=cv2.contourArea(c)
        if area>1000:
            x,y,w,h=cv2.boundingRect(c)
            cv2.rectangle(frame,(x,y),(x+w,y+h),(255,0,0),3)

tab1,tab2,tab3=st.tabs("📂Upload Video","🎥 Webcam"," 🤖 Chatbot")

with tab1:
    st.header("Upload the video")
    upl=st.file_uploader("Upload the video",type=["mp4","mkv","avi","mov"])
    if upl:
        vid_fil=tempfile.NamedTemporaryFile(delete=False)
        vid_fil=write(upl.read())
        cap=cv2.VideoCapture(vid_fil.name)
        sf=st.empty()
        while cap.isOpened():
            ret,frame=cap.read()
            if not ret:
                break
            frame,label=draw_predict(frame)