import streamlit as st

from components import footer, hero, metrics, navbar, services, training, trusted_logos
from components.utils import load_css


st.set_page_config(
    page_title="Weblogix | Data, AI & Web Solutions",
    page_icon="🌐",
    layout="wide",
    initial_sidebar_state="collapsed",
)


load_css()
navbar.render()
hero.render()
trusted_logos.render()
services.render()
training.render()
metrics.render()
footer.render()
