import streamlit as st
import random
import time

dinner_spots = [
  "Local Grinds",
  "Mcdonals",
  "Dairy Queen",
  "Spolettos",
  "SweetHome Smash"]

if st.button("Where should we go for dinner?"):
  with st.spinner("Spinning the wheel..."):
    time.sleep(1.5)
  pick = random.choice(dinner_spots)
  st.success(f"Tonight's winner is: **{pick}**!")
  st.balloons()
       
