import streamlit as st
import numpy as np
import pandas as pd
import plotly.graph_objects as go
from streamlit_extras.let_it_rain import rain
from PIL import Image
import time

### NLP ###
#from transformers import pipeline
#Description
#pipe = pipeline("sentiment_binary")

#### Machine Learning ####
import pickle
with open("preprocessing_4.pkl", "rb") as f:
    scaler = pickle.load(f)

with open("rf_3.pkl", "rb") as f:
    model = pickle.load(f)

### Logo ###
st.logo("logo/HSI_LogoV_K.jpg")
st.title(":dog:_SOS Data Pattes_ :cat:")

### Header ###
st.header("Calculate the :green[adoption rate] for an animal!", divider="green")

### Form ###
## Structure ##
with st.form("form"):
    st.write("Animal information:")
    
    #Type
    animal_type = st.radio("**:dog: Animal type :cat::**",
    ["Dog",
    "Cat"])
    
    #Gender (1 = Male, 2 = Female)
    gender = st.radio("**Animal gender:**",
    ["Female",
    "Male"])
    
    #Age (Year)
    age = st.slider("**Animal age:**", 0, 21, 6)
        
    #Breed
    breed = st.radio("**Breed:**",
    ["Yes", 
    "No"])
    
    #Colors
    # ["Black", "Brown", "Golden", "Yellow", "Cream", "Gray", "White"]
    colors = st.multiselect(
    "**Animal color(s)** (3 max.)**:**",
    ["Black", 
    "Brown", 
    "Golden", 
    "Yellow",
    "Cream", 
    "Gray", 
    "White"],
    max_selections=3,
    accept_new_options=False,
    default=["Golden"])

    #Maturity Size
    #1 = Small, 2 = Medium, 3 = Large, 4 = Extra Large, 0 = Not Specified
    maturity_size = st.radio(
    "**Animal size:**",
    ["Small", 
    "Medium", 
    "Large",
    "Extra Large",
    "Not Specified"],
    index=3)
    
    #Fur lenght
    fur_lenght = st.radio(
    "**Animal fur lenght:**",
    ["Short", 
    "Medium", 
    "Long",
    "Not Specified"],
    index=2)

    #Vaccinated
    vaccinated = st.radio(
    "**Vaccinated:**",
    ["Yes", 
    "No",
    "Not Sure"])
        
    #Dewormed - Pet has been dewormed (1 = Yes, 2 = No, 3 = Not Sure)
    dewormed = st.radio(
    "**Dewormed:**",
    ["Yes", 
    "No",
    "Not Sure"])
    
    #Sterilized - Pet has been spayed / neutered (1 = Yes, 2 = No, 3 = Not Sure)
    sterilized = st.radio(
    "**Sterilized:**",
    ["Yes", 
    "No",
    "Not Sure"],
    index=1)
    
    #Health - Health Condition (1 = Healthy, 2 = Minor Injury, 3 = Serious Injury, 0 = Not Specified)
    health = st.radio(
    "**Health condition:**",
    ["Healthy", 
    "Minor Injury",
    "Serious Injury",
    "Not Specified"])
    
    #Fee - Adoption fee (0 = Free, 1 = fee)
    fee = st.slider("**Adoption fee ($):**", 0, 500, 88)

    #Video amount
    video_amount = st.number_input(
    "**Video amount:**",
    min_value=0,
    max_value=10,
    value=0,
    step=1
    )

    #Photo amount 
    photo_amount = st.number_input(
    "**Photo amount:**",
    min_value=0,
    max_value=30,
    value=3,
    step=1
    )

    #Description
    description = st.text_area("**Animal description**", height=120,
    value="Lily est une Golden Retriever de 6 ans, au pelage crème et long. Douce et très affectueuse, elle aime la compagnie et les longues balades en forêt. Elle recherche une famille attentionnée pour lui offrir stabilité et tendresse.")


    color1 = 0
    color2 = 0
    color3 = 0

    colors_result = [color1, color2, color3]
    
    ### Submit button ###
    submitted = st.form_submit_button("Submit")
    
    if submitted:
        with st.spinner("In progress...", show_time=True):
            time.sleep(3)
        
        #rain(
            #emoji="🐾",
            #font_size=100,
            #falling_speed=15,
            #animation_length="2",)
        #st.success("_Form submitted_ :white_check_mark:")
        st.balloons()
        ##Type
        num_animal_type = None
        if animal_type == "Cat":
            num_animal_type = 2
        else:
            num_animal_type = 1

        ##Gender 
        num_gender = None
        if gender == "Male":
            num_gender = 1
        else:
            num_gender = 2

        ##Breed
        num_breed = None
        if breed == "Yes":
            num_breed = 0
        else:
            num_breed = 1

        ## Colors 
        for i, x in enumerate(colors):
            if x == "Black":
               colors_result[i] = 1
            if x == "Brown":
                colors_result[i] = 2
            if x == "Golden":
               colors_result[i] = 3
            if x == "Yellow":
               colors_result[i] = 4   
            if x == "Cream":
               colors_result[i] = 5
            if x == "Gray":
               colors_result[i] = 6
            if x == "White":
               colors_result[i] = 7

        ## Maturity (1 = Small, 2 = Medium, 3 = Large, 4 = Extra Large, 0 = Not Specified)
        if maturity_size == "Small":
            maturity_size = 1
        if maturity_size == "Medium":
            maturity_size = 2
        if maturity_size == "Large":
            maturity_size = 3
        if maturity_size == "Extra Large":
            maturity_size = 4
        if maturity_size == "Not Specified":
            maturity_size = 0

        ## Fur lenght (1 = Short, 2 = Medium, 3 = Long, 0 = Not Specified)
        if fur_lenght == "Short":
            fur_lenght = 1
        if fur_lenght == "Medium":
            fur_lenght = 2
        if fur_lenght == "Long":
            fur_lenght = 3
        if fur_lenght == "Not Specified":
            fur_lenght = 0


         ## Vaccinated (1 = Yes, 2 = No, 3 = Not Sure)
        if vaccinated == "Yes":
            vaccinated = 1
        if vaccinated == "No":
            vaccinated = 2
        if vaccinated == "Not Sure":
            vaccinated = 3                  
        
        #Dewormed - Pet has been dewormed (1 = Yes, 2 = No, 3 = Not Sure)
        if dewormed == "Yes":
            dewormed = 1
        if dewormed == "No":
            dewormed = 2
        if dewormed == "Not Sure":
            dewormed = 3       
        
        #Sterilized - Pet has been spayed / neutered (1 = Yes, 2 = No, 3 = Not Sure)
        if sterilized == "Yes":
            sterilized = 1
        if sterilized == "No":
            sterilized = 2
        if sterilized == "Not Sure":
            sterilized = 3   
        
        #Health - Health Condition (1 = Healthy, 2 = Minor Injury, 3 = Serious Injury, 0 = Not Specified)
        if health == "Healthy":
            health = 1
        if health == "Minor Injury":
            health = 2
        if health == "Serious Injury":
            health = 3
        if health == "Not Specified":
            health = 0        

        #Fee - Adoption fee (0 = Free, 1 = fee)
        num_fee = None
        if num_fee == "No":
            num_fee = 0
        else:
            num_fee = 1

        #"has_video", "has_photo", "young_animal" (0 = pas / 1 vidéo // si inf à 2 = 1)
        if video_amount == 0:
            has_video = 0
        else:
            has_video = 1
        
        #"has_photo"
        if photo_amount == 0:
            has_photo = 0
        else:
            has_photo = 1

        #"young_animal"
        if age < 2:
            young_animal = 1
        else:
            young_animal = 0
        
        #"description" ("sentiment_binary")
        #if description.strip() == "":
            #sentiment_binary = 0
            #sentiment_score = 0.0
        #else:
            #nlp_result = pipe(Description)[0]
            #label = nlp_result["label"]
        sentiment_binary = 1 #if label == "POSITIVE" else 0
        #st.write("Animal information:")

        #Colonnes : [["Type", "Gender", "Color1", "Color2", "Color3", "MaturitySize", "FurLength", "Vaccinated", 
        #"Dewormed", "Sterilized", "Health", "Fee", "breed", "Age_in_Years"]] + "VideoAmt", "PhotoAmt"
        data = {
            "Type": [num_animal_type],
            "Gender": [num_gender],
            "Color1": [colors_result[0]],
            "Color2": [colors_result[1]],
            "Color3": [colors_result[2]],
            "MaturitySize": [maturity_size],
            "FurLength": [fur_lenght],
            "Vaccinated": [vaccinated],
            "Dewormed": [dewormed],
            "Sterilized": [sterilized],
            "Health": [health],
            "Fee":[num_fee],
            "breed": [num_breed],
            "Age_in_Years": [age],
            "VideoAmt": [video_amount],
            "PhotoAmt": [photo_amount],
            "has_video": [has_video],
            "has_photo": [has_photo],
            "young_animal": [young_animal],
            "sentiment_binary":[sentiment_binary]
            }
       
       
        df_new_X = pd.DataFrame(data)
        #st.dataframe(df_new_X)
        #print(df_new_X.shape)

        df_new_X_scaled = scaler.transform(df_new_X)
        #st.dataframe(df_new_X_scaled) 

        model.predict(df_new_X_scaled)
        model.predict_proba(df_new_X_scaled)

        var = f"{model.predict(df_new_X_scaled)[0]}"
       
        #Affichage  
        if var == "1.0":
            st.success("**Animal will be adopted on day 1**")
            #st.badge("Animal will be adopted on day 1", color="green")
        if var == "2.0":
            st.success("**Animal will be adopted between 1 and 7 days (1st week)**")
            #st.header("Animal will be adopted between 1 and 7 days (1st week)")#, color="green")
        if var == "3.0":
            st.success("**Animal will be adopted between 8 and 30 days (1st month)**")
            #st.badge("Animal will be adopted between 8 and 30 days (1st month)", color="orange")
        if var == "4.0":
            st.success("**Animal will be adopted between 31 and 90 days (2nd & 3rd month)**")
            #st.badge("Animal will be adopted between 31 and 90 days (2nd & 3rd month)", color="orange")
        if var == "0":
            st.success("**No adoption after 100 days**")
            #st.badge("No adoption after 100 days", color="red")
        
       
       # --- Taux de confiance du modèle ---
        probas = model.predict_proba(df_new_X_scaled)[0]

        # Récupérer la probabilité de la classe
        confidence = (probas) * 100
        
        #st.write(round(max(confidence),2))
        #st.write(video_amount)

        
        


##############



        
 