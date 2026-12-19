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
        random.choice(dinner_spots)
