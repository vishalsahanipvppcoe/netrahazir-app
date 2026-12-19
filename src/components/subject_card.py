import streamlit as st


def subject_card(name, code, section, stats=None, footer_callback=None):
    html = f"""
        <div class="sc-subject-card">
            <h3>{name}</h3>
            <p class="sc-subject-meta">Code : <span class="sc-code-chip">{code}</span> | Section : {section}</p>
    """

    if stats:
        html += '<div class="sc-stat-row">'
        for icon, label, value in stats:
            html += f'<div class="sc-stat-pill">{icon} <b>{value}</b> {label}</div>'
        html += '</div>'

    html += '</div>'

    st.markdown(html, unsafe_allow_html=True)

    if footer_callback:
        footer_callback()
