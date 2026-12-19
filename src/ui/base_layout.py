import streamlit as st


def style_background_home():
    st.markdown("""
        <style>
            /* Override Streamlit app canvas for Home screen */
            .stApp {
                background: var(--sc-primary) !important;
                color: var(--sc-on-primary) !important;
            }

            /* Two rounded lavender portal cards on Home screen */
            .stApp [data-testid="stColumn"] {
                background-color: var(--sc-bg-dashboard) !important;
                color: var(--sc-text) !important;
                padding: 2.5rem !important;
                border-radius: 3rem !important;
            }

            .stApp [data-testid="stColumn"] h1,
            .stApp [data-testid="stColumn"] h2,
            .stApp [data-testid="stColumn"] h3,
            .stApp [data-testid="stColumn"] p {
                color: var(--sc-text) !important;
            }

            /* Keep portal button labels white on primary blue */
            .stApp [data-testid="stColumn"] [data-testid="stBaseButton-primary"],
            .stApp [data-testid="stColumn"] [data-testid="stBaseButton-primary"] p,
            .stApp [data-testid="stColumn"] [data-testid="stBaseButton-primary"] span {
                color: var(--sc-on-primary) !important;
            }

            @media (max-width: 768px) {
                .stApp [data-testid="stColumn"] {
                    padding: 1.5rem !important;
                    border-radius: 2rem !important;
                }
            }
        </style>
    """, unsafe_allow_html=True)


def style_background_dashboard():
    st.markdown("""
        <style>
            /* Override Streamlit app canvas for Dashboard/Auth screens */
            .stApp {
                background: var(--sc-bg-dashboard) !important;
                color: var(--sc-text) !important;
            }
        </style>
    """, unsafe_allow_html=True)


def style_base_layout():
    st.markdown("""
        <style>
            @import url('https://fonts.googleapis.com/css2?family=Climate+Crisis:YEAR@1979&display=swap');
            @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700&display=swap');

            :root {
                --sc-bg-dashboard: #E0E3FF;
                --sc-surface: #FFFFFF;
                --sc-surface-subtle: #F8FAFC;
                --sc-text: #1E293B;
                --sc-text-muted: #475569;
                --sc-border: #CBD5E1;

                --sc-primary: #4F5CF0;          /* 4.86:1 with #FFFFFF */
                --sc-primary-hover: #3B49DF;    /* 6.13:1 with #FFFFFF */
                --sc-on-primary: #FFFFFF;

                --sc-secondary: #C11C74;        /* 5.70:1 with #FFFFFF (Option 1 AA) */
                --sc-secondary-hover: #9D174D;  /* 7.59:1 with #FFFFFF */
                --sc-on-secondary: #FFFFFF;

                --sc-dark: #0F172A;             /* 17.8:1 with #FFFFFF */
                --sc-dark-hover: #1E293B;
                --sc-on-dark: #FFFFFF;

                --sc-pill-bg: #FCE7F3;
                --sc-pill-text: #831843;        /* 7.45:1 on #FCE7F3 */
                --sc-pill-border: #F9A8D4;

                --sc-code-bg: #E0E3FF;
                --sc-code-text: #3730A3;        /* 7.21:1 on #E0E3FF */

                --sc-font-display: 'Climate Crisis', sans-serif;
                --sc-font-body: 'Outfit', sans-serif;
                --sc-radius-pill: 1.5rem;
                --sc-radius-card: 1.25rem;
            }

            /* Hide Streamlit chrome bar/footer while preserving layout */
            #MainMenu, footer, header[data-testid="stHeader"] {
                visibility: hidden;
            }

            .block-container {
                padding-top: 1.5rem !important;
                padding-bottom: 2rem !important;
            }

            /* Force light color-scheme even when OS prefers dark */
            .stApp,
            [data-testid="stAppViewContainer"],
            [data-testid="stDialog"] [role="dialog"] {
                color-scheme: light;
                color: var(--sc-text);
                font-family: var(--sc-font-body);
            }

            /* Crisp display headings: Climate Crisis only ships weight 400.
               Prevent faux-bold synthesis that causes pixelated/smeared strokes. */
            .stApp h1,
            [data-testid="stDialog"] h1 {
                font-family: var(--sc-font-display) !important;
                font-weight: 400 !important;
                font-synthesis: none !important;
                -webkit-font-smoothing: antialiased;
                -moz-osx-font-smoothing: grayscale;
                font-size: clamp(2.1rem, 5vw, 3.5rem) !important;
                line-height: 1.15 !important;
                margin-bottom: 0.25rem !important;
                color: var(--sc-text);
            }

            .stApp h2,
            [data-testid="stDialog"] h2 {
                font-family: var(--sc-font-display) !important;
                font-weight: 400 !important;
                font-synthesis: none !important;
                -webkit-font-smoothing: antialiased;
                -moz-osx-font-smoothing: grayscale;
                font-size: clamp(1.35rem, 3vw, 2rem) !important;
                line-height: 1.2 !important;
                margin-bottom: 0.25rem !important;
                color: var(--sc-text);
            }

            .stApp h3,
            .stApp h4,
            .stApp p,
            .stApp label,
            [data-testid="stDialog"] h3,
            [data-testid="stDialog"] h4,
            [data-testid="stDialog"] p,
            [data-testid="stDialog"] label {
                font-family: var(--sc-font-body);
                color: var(--sc-text);
            }

            /* Preserve Streamlit Material icon font inside buttons/widgets */
            [data-testid="stIconMaterial"] {
                font-family: "Material Symbols Rounded" !important;
            }

            /* Muted captions */
            .stApp [data-testid="stCaptionContainer"],
            .stApp [data-testid="stCaptionContainer"] p {
                color: var(--sc-text-muted);
            }

            /* Primary buttons (stable data-testid selector; leaves icon/eye buttons alone) */
            button[data-testid="stBaseButton-primary"],
            button[data-testid="stBaseButton-primaryFormSubmit"] {
                border-radius: var(--sc-radius-pill) !important;
                background-color: var(--sc-primary) !important;
                color: var(--sc-on-primary) !important;
                min-height: 44px !important;
                padding: 10px 20px !important;
                border: none !important;
                transition: transform 0.2s ease-in-out, background-color 0.2s ease !important;
            }
            button[data-testid="stBaseButton-primary"] p,
            button[data-testid="stBaseButton-primary"] span,
            button[data-testid="stBaseButton-primaryFormSubmit"] p,
            button[data-testid="stBaseButton-primaryFormSubmit"] span {
                color: var(--sc-on-primary) !important;
            }
            button[data-testid="stBaseButton-primary"]:hover,
            button[data-testid="stBaseButton-primaryFormSubmit"]:hover {
                background-color: var(--sc-primary-hover) !important;
                transform: scale(1.02);
            }

            /* Secondary buttons — Option 1 WCAG AA (#C11C74 + #FFFFFF = 5.70:1) */
            button[data-testid="stBaseButton-secondary"],
            button[data-testid="stBaseButton-secondaryFormSubmit"] {
                border-radius: var(--sc-radius-pill) !important;
                background-color: var(--sc-secondary) !important;
                color: var(--sc-on-secondary) !important;
                min-height: 44px !important;
                padding: 10px 20px !important;
                border: none !important;
                transition: transform 0.2s ease-in-out, background-color 0.2s ease !important;
            }
            button[data-testid="stBaseButton-secondary"] p,
            button[data-testid="stBaseButton-secondary"] span,
            button[data-testid="stBaseButton-secondaryFormSubmit"] p,
            button[data-testid="stBaseButton-secondaryFormSubmit"] span {
                color: var(--sc-on-secondary) !important;
            }
            button[data-testid="stBaseButton-secondary"]:hover,
            button[data-testid="stBaseButton-secondaryFormSubmit"]:hover {
                background-color: var(--sc-secondary-hover) !important;
                transform: scale(1.02);
            }

            /* Tertiary buttons — solid dark pill */
            button[data-testid="stBaseButton-tertiary"] {
                border-radius: var(--sc-radius-pill) !important;
                background-color: var(--sc-dark) !important;
                color: var(--sc-on-dark) !important;
                min-height: 44px !important;
                padding: 10px 20px !important;
                border: none !important;
                transition: transform 0.2s ease-in-out, background-color 0.2s ease !important;
            }
            button[data-testid="stBaseButton-tertiary"] p,
            button[data-testid="stBaseButton-tertiary"] span {
                color: var(--sc-on-dark) !important;
            }
            button[data-testid="stBaseButton-tertiary"]:hover {
                background-color: var(--sc-dark-hover) !important;
                transform: scale(1.02);
            }

            /* Keep keyboard-shortcut hints crisp white at full opacity (WCAG AA 5.70:1) */
            button[data-testid^="stBaseButton-"] kbd {
                color: #FFFFFF !important;
                opacity: 1 !important;
            }

            /* Disabled buttons remain clearly legible */
            button[data-testid^="stBaseButton-"]:disabled {
                opacity: 0.55 !important;
                transform: none !important;
            }

            /* Keep icon-only buttons (password visibility, dialog close) clean and neutral */
            [data-testid="stTextInput"] button {
                background-color: transparent !important;
                color: var(--sc-text-muted) !important;
                min-height: 36px !important;
                padding: 4px 8px !important;
                border: none !important;
            }
            [data-testid="stTextInput"] button:hover {
                color: var(--sc-text) !important;
                background-color: var(--sc-surface-subtle) !important;
            }

            /* Explicit light surfaces & legible text for inputs, placeholders, selects */
            [data-testid="stTextInput"] [data-baseweb="input"],
            [data-testid="stSelectbox"] [data-baseweb="select"] > div {
                background-color: var(--sc-surface) !important;
                color: var(--sc-text) !important;
                border: 1px solid var(--sc-border) !important;
                border-radius: 0.75rem !important;
                min-height: 44px !important;
            }
            [data-testid="stTextInput"] [data-baseweb="base-input"],
            [data-testid="stTextInput"] input {
                background-color: transparent !important;
                color: var(--sc-text) !important;
                border: none !important;
                box-shadow: none !important;
            }
            [data-testid="stTextInput"] input::placeholder {
                color: var(--sc-text-muted) !important;
                opacity: 1 !important;
            }
            [data-testid="stWidgetLabel"] label,
            [data-testid="stWidgetLabel"] p {
                color: var(--sc-text) !important;
                font-weight: 500;
            }

            /* Dropdown menu popup */
            [data-baseweb="popover"] ul,
            [data-baseweb="menu"] {
                background-color: var(--sc-surface) !important;
                color: var(--sc-text) !important;
            }
            [data-baseweb="menu"] li {
                color: var(--sc-text) !important;
            }

            /* Dialogs & dataframes */
            [data-testid="stDialog"] [role="dialog"] {
                background-color: var(--sc-surface) !important;
                color: var(--sc-text) !important;
                border-radius: var(--sc-radius-card);
            }
            [data-testid="stDataFrame"] {
                background-color: var(--sc-surface);
                border-radius: 0.75rem;
            }

            /* Subject card tokens */
            .sc-subject-card {
                background-color: var(--sc-surface);
                border: 1px solid var(--sc-dark);
                border-left: 8px solid var(--sc-secondary);
                border-radius: var(--sc-radius-card);
                padding: 24px;
                margin-bottom: 16px;
                color: var(--sc-text);
            }
            .sc-subject-card h3 {
                margin: 0;
                color: var(--sc-text) !important;
                font-family: var(--sc-font-body) !important;
                font-weight: 700;
                font-size: 1.5rem;
                line-height: 1.25;
            }
            .sc-subject-meta {
                color: var(--sc-text-muted) !important;
                margin: 10px 0;
                font-size: 0.95rem;
            }
            .sc-code-chip {
                background-color: var(--sc-code-bg);
                color: var(--sc-code-text) !important;
                font-weight: 600;
                padding: 2px 8px;
                border-radius: 6px;
            }
            .sc-stat-row {
                display: flex;
                gap: 8px;
                flex-wrap: wrap;
                margin-top: 8px;
            }
            .sc-stat-pill {
                background-color: var(--sc-pill-bg);
                color: var(--sc-pill-text) !important;
                border: 1px solid var(--sc-pill-border);
                padding: 5px 12px;
                border-radius: 12px;
                font-size: 0.9rem;
                font-weight: 500;
            }
            .sc-stat-pill b {
                color: var(--sc-pill-text) !important;
                font-weight: 700;
            }

            /* Ensure alert/info/warning text stays readable on light surface */
            [data-testid="stAlert"] p {
                color: var(--sc-text) !important;
            }

            /* Dividers */
            hr {
                border-color: var(--sc-border) !important;
            }

            /* Mobile responsiveness */
            @media (max-width: 768px) {
                .block-container {
                    padding-left: 1rem !important;
                    padding-right: 1rem !important;
                }
                .sc-subject-card {
                    padding: 18px;
                }
            }
        </style>
    """, unsafe_allow_html=True)
