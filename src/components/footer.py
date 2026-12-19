import streamlit as st


def footer_home():
    st.markdown("""
        <div style="margin-top:2.25rem; display:flex; align-items:center; justify-content:center; gap:8px;">
            <p style="font-weight:600; color:#FFFFFF; margin:0; font-size:0.95rem;">
                NetraHazir &middot; Built by Vishal Sahani
            </p>
        </div>
    """, unsafe_allow_html=True)


def footer_dashboard():
    st.markdown("""
        <div style="margin-top:2.25rem; display:flex; align-items:center; justify-content:center; gap:8px;">
            <p style="font-weight:600; color:#0F172A; margin:0; font-size:0.95rem;">
                NetraHazir &middot; Built by Vishal Sahani
            </p>
        </div>
    """, unsafe_allow_html=True)
