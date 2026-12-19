import base64
from pathlib import Path
import streamlit as st

_LOGO_PATH = Path(__file__).resolve().parents[2] / "assets" / "netrahazir_logo.png"


@st.cache_data
def _logo_data_uri() -> str:
    data = base64.b64encode(_LOGO_PATH.read_bytes()).decode("ascii")
    return f"data:image/png;base64,{data}"


def header_home():
    logo_uri = _logo_data_uri()

    st.markdown(f"""
        <div style="display:flex; flex-direction:column; align-items:center; justify-content:center; margin-bottom:28px; margin-top:24px; gap:12px;">
            <img src="{logo_uri}" style="height:96px; width:96px; border-radius:24px; box-shadow:0 12px 30px rgba(15,23,42,0.22);" alt="NetraHazir Logo" />
            <h1 style="text-align:center; color:#FFFFFF;">NETRA<br/>HAZIR</h1>
            <p style="text-align:center; color:#FFFFFF; font-size:1.05rem; font-weight:500; margin:0;">Intelligent AI Attendance System</p>
        </div>
    """, unsafe_allow_html=True)


def header_dashboard():
    logo_uri = _logo_data_uri()

    st.markdown(f"""
        <div style="display:flex; align-items:center; justify-content:center; gap:14px;">
            <img src="{logo_uri}" style="height:72px; width:72px; border-radius:18px; box-shadow:0 8px 20px rgba(59,73,223,0.18);" alt="NetraHazir Logo" />
            <h2 style="text-align:left; color:#3B49DF;">NETRA<br/>HAZIR</h2>
        </div>
    """, unsafe_allow_html=True)
