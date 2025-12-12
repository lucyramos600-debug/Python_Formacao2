# -*- coding: utf-8 -*-
"""
Spyder Editor

This is a temporary script file.
"""

import streamlit as st
import pandas as pd
import matplotlib as mpl
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.axes3d import Axes3D
import numpy as np 

st.title("Olá Lucy")

from streamlit_option_menu import option_menu

with st.sidebar:
    escolha = option_menu(
        "Navegação", ["Iniciar", "Editar", "Salvar", "Enviar"],
        menu_icon = "cast",
        icons = ["house", "bar-chart", "search", "graph-up-arrow"],
        default_index=0
        )
    
if escolha == "Iniciar":
    st.title("Iniciando")
    df = pd.DataFrame({"x":[1,2], "y":[2,3]})
    st.write(df.describe())
    
if escolha == "Editar":
    st.title("Editando")
    
    x = np.linspace(-5,2,100)
    y1 = x**3 + 5*x**2 + 10
    y2 = 3*x**2 + 10*x
    y3 = 6*x + 10
    fig, ax = plt.subplots()
    ax.plot(x, y1, color = "blue", label = "y(x)")
    ax.plot(x, y2, color = "red", label = "y'(x)")
    ax.plot(x, y3, color = "green", label = "y''(x)")   
    ax.set_xlabel("tempo") 
    ax.set_ylabel("espaço") 
    ax.legend()
    st.pyplot(fig)
    
if escolha == "Salvar":
    st.title("Salvando")

if escolha == "Enviar":
   st.title("Enviando")