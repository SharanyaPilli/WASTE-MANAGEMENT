from fastapi import FastAPI,UploadFile,File
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image #convert image or resize
from PIL import Image #read your data
import numpy as np
from io import BytesIO #convert image to numbers(read ur image)

app=FastAPI()
ml=load_model("D:\WASTE MANAGMENT\DATASET\waste_management.h5")

def read_img(file)->Image.Image: #(-> means comparitor)
    return Image.open(BytesIO(file))


#return method
@app.get("/")
def root():
    return {"msg":"vanakam da mapla"}

@app.post("/predict")
def predict(file:UploadFile=File(...)):
    img=read_img(file.file.read())
    img=img.resize((224,224))
    #convert into an array
    img_dim=image.img_to_array(img)
    #expand dimension
    img_dim=np.expand_dims(img_dim,axis=0)/255.0
    prd=ml.predict(img_dim)
    #classification
    class_name=["Non-Recyclable","Organic","Recyclable"]
    #create response
    res=np.argmax(prd)
    return {"predicted_type":class_name[res]}