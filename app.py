import streamlit as st
import joblib
from pathlib import Path
from html import escape

from suspicious_patterns import (
    detect_suspicious_patterns,
    detect_sensitive_request
)

from risk_scoring import calculate_risk


# ------------------------------------------
# PAGE CONFIGURATION
# ------------------------------------------

st.set_page_config(
    page_title="ScamShield | Message Security",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# ------------------------------------------
# CUSTOM STYLING
# ------------------------------------------

st.markdown("""
<style>

.stApp {
    background-color: #F8FAFC;
    color: #1E293B;
}

.block-container {
    max-width: 1100px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

header[data-testid="stHeader"] {
    background: #F8FAFC;
}

h1, h2, h3 {
    color: #14263D !important;
    letter-spacing: -0.5px;
}

p, label {
    color: #475569;
}

.brand {
    font-size: 26px;
    font-weight: 750;
    color: #14263D;
    letter-spacing: -1px;
}

.brand span {
    color: #0F766E;
}

.brand-subtitle {
    font-size: 13px;
    color: #64748B;
    margin-top: 4px;
}

.top-divider {
    border-bottom: 1px solid #E2E8F0;
    margin: 22px 0 35px;
}

.page-title {
    font-size: 32px;
    font-weight: 750;
    color: #14263D;
    margin-bottom: 8px;
}

.page-description {
    font-size: 15px;
    color: #64748B;
    margin-bottom: 28px;
}

.section-title {
    font-size: 18px;
    font-weight: 700;
    color: #14263D;
    margin-bottom: 12px;
}

.panel {
    background: white;
    border: 1px solid #E2E8F0;
    border-radius: 12px;
    padding: 24px;
    margin-bottom: 22px;
}

.stTextArea textarea {
    background: #FFFFFF !important;
    color: #1E293B !important;
    border: 1px solid #CBD5E1 !important;
    border-radius: 8px !important;
    font-size: 15px !important;
    padding: 15px !important;
}

.stTextArea textarea::placeholder {
    color: #94A3B8 !important;
    opacity: 1 !important;
}

.stTextArea textarea:focus {
    border-color: #0F766E !important;
    box-shadow: 0 0 0 1px #0F766E !important;
}

.stButton > button {
    background: #14263D !important;
    color: white !important;
    border: none !important;
    border-radius: 8px !important;
    font-weight: 600 !important;
    min-height: 46px !important;
}

.stButton > button:hover {
    background: #203C5C !important;
    color: white !important;
}

.status-card {
    padding: 22px;
    border-radius: 10px;
    border: 1px solid;
    margin: 15px 0;
}

.status-spam {
    background: #FEF2F2;
    border-color: #FECACA;
}

.status-ham {
    background: #F0FDF4;
    border-color: #BBF7D0;
}

.status-label {
    font-size: 12px;
    color: #64748B;
    text-transform: uppercase;
    font-weight: 700;
    letter-spacing: 1px;
}

.status-value {
    font-size: 26px;
    font-weight: 750;
    margin-top: 8px;
}

.status-spam .status-value {
    color: #B91C1C;
}

.status-ham .status-value {
    color: #15803D;
}

.detail-label {
    font-size: 13px;
    color: #64748B;
}

.detail-value {
    font-size: 19px;
    color: #14263D;
    font-weight: 700;
    margin-top: 5px;
}

.risk-track {
    height: 9px;
    background: #E2E8F0;
    border-radius: 20px;
    overflow: hidden;
    margin: 18px 0;
}

.risk-fill {
    height: 100%;
    border-radius: 20px;
}

.warning-item {
    padding: 13px 16px;
    background: #FFFBEB;
    border: 1px solid #FDE68A;
    border-radius: 8px;
    color: #92400E;
    margin-bottom: 9px;
    font-size: 14px;
}

.footer {
    border-top: 1px solid #E2E8F0;
    padding-top: 20px;
    margin-top: 45px;
    color: #94A3B8;
    font-size: 12px;
    text-align: center;
}

@media (max-width: 600px) {
    .block-container {
        padding-left: 1rem;
        padding-right: 1rem;
    }

    .page-title {
        font-size: 26px;
    }

    .panel {
        padding: 16px;
    }
}

</style>
""", unsafe_allow_html=True)


# ------------------------------------------
# LOAD MODEL
# ------------------------------------------

@st.cache_resource
def load_model():
    model_path = Path(__file__).resolve().parent / "scamshield_model.pkl"
    return joblib.load(model_path)


try:
    model = load_model()
except Exception:
    st.error("Model could not be loaded. Check the model file.")
    st.stop()


# ------------------------------------------
# HEADER
# ------------------------------------------

st.markdown(
    '<div class="brand">Scam<span>Shield</span></div>'
    '<div class="brand-subtitle">MESSAGE SECURITY PLATFORM</div>'
    '<div class="top-divider"></div>',
    unsafe_allow_html=True
)


# ------------------------------------------
# PAGE INTRODUCTION
# ------------------------------------------

st.markdown(
    '<div class="page-title">Message Analysis</div>'
    '<div class="page-description">'
    'Analyze SMS messages for spam indicators and potential security risks.'
    '</div>',
    unsafe_allow_html=True
)


# ------------------------------------------
# MESSAGE INPUT
# ------------------------------------------

st.markdown(
    '<div class="section-title">Analyze a message</div>',
    unsafe_allow_html=True
)

message = st.text_area(
    "SMS message",
    height=160,
    placeholder="Paste the SMS message you want to analyze..."
)

analyze = st.button(
    "Analyze message",
    use_container_width=True
)


# ------------------------------------------
# ANALYSIS
# ------------------------------------------

if analyze:

    if not message.strip():
        st.warning("Please enter a message to analyze.")

    else:

        try:
            prediction = model.predict([message])[0]

            probabilities = model.predict_proba([message])[0]
            spam_index = list(model.classes_).index("spam")
            spam_probability = probabilities[spam_index]

            warnings = detect_suspicious_patterns(message)
            sensitive_request = detect_sensitive_request(message)

            risk_score, risk_level = calculate_risk(
                spam_probability,
                warnings,
                sensitive_request
            )

            final_prediction = prediction

            if sensitive_request:
                final_prediction = "spam"

            # ----------------------------------
            # ANALYSIS RESULT
            # ----------------------------------

            st.divider()

            st.markdown(
                '<div class="section-title">Analysis results</div>',
                unsafe_allow_html=True
            )

            if final_prediction == "spam":

                st.markdown(
                    '<div class="status-card status-spam">'
                    '<div class="status-label">Message classification</div>'
                    '<div class="status-value">Suspicious / Spam</div>'
                    '</div>',
                    unsafe_allow_html=True
                )

            else:

                st.markdown(
                    '<div class="status-card status-ham">'
                    '<div class="status-label">Message classification</div>'
                    '<div class="status-value">Likely normal</div>'
                    '</div>',
                    unsafe_allow_html=True
                )

            st.caption(
                f"Machine learning classification: {prediction.upper()}"
            )

            # ----------------------------------
            # RISK ASSESSMENT
            # ----------------------------------

            st.markdown(
                '<div class="section-title">Risk assessment</div>',
                unsafe_allow_html=True
            )

            col1, col2 = st.columns(2)

            with col1:
                st.metric("Risk score", f"{risk_score}/100")

            with col2:
                st.metric("Risk level", risk_level)

            if risk_level == "HIGH":
                risk_color = "#DC2626"
            elif risk_level == "MEDIUM":
                risk_color = "#D97706"
            else:
                risk_color = "#059669"

            st.markdown(
                f'<div class="risk-track">'
                f'<div class="risk-fill" style="width:{risk_score}%;'
                f'background:{risk_color};"></div>'
                f'</div>',
                unsafe_allow_html=True
            )

            st.caption(
                "Risk scores are estimates based on model output "
                "and predefined warning rules."
            )

            # ----------------------------------
            # SECURITY WARNINGS
            # ----------------------------------

            st.markdown(
                '<div class="section-title">Security indicators</div>',
                unsafe_allow_html=True
            )

            if sensitive_request:
                st.error(
                    "This message appears to request sensitive information. "
                    "Do not share OTPs, passwords, or PINs."
                )

            if warnings:
                for warning in warnings:
                    st.markdown(
                        '<div class="warning-item">'
                        + escape(warning)
                        + '</div>',
                        unsafe_allow_html=True
                    )
            else:
                st.info("No predefined warning indicators were found.")

            # ----------------------------------
            # SAFETY NOTE
            # ----------------------------------

            st.info(
                "A normal classification does not guarantee a message is safe. "
                "Always verify unexpected requests."
            )

        except Exception as error:
            st.error("Unable to complete the analysis.")
            st.exception(error)


# ------------------------------------------
# FOOTER
# ------------------------------------------

st.markdown(
    '<div class="footer">'
    'ScamShield | SMS Threat Detection & Risk Assessment'
    '</div>',
    unsafe_allow_html=True
)