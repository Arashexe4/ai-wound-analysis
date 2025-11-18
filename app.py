import streamlit as st
import base64
from io import BytesIO
from PIL import Image
import os
import json

# Page configuration (no emoji)
st.set_page_config(
    page_title="Wound Analysis Prototype",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Custom CSS (keeps your minimal black aesthetic)
st.markdown("""
    <style>
    :root { color-scheme: dark; }
    .main {
        padding: 2rem 4rem;
        max-width: 1200px;
        margin: 0 auto;
        color: #FFFFFF;
        background-color: #000000;
    }
    .block-container {
        padding-top: 3rem;
        padding-bottom: 3rem;
        padding-left: 5rem;
        padding-right: 5rem;
        max-width: 960px;
    }
    h1 {
        text-align: center;
        font-weight: 600;
        letter-spacing: -0.02em;
        margin-bottom: 0.25rem;
        color: #FFFFFF;
    }
    .subtitle {
        text-align: center;
        color: #CFCFCF;
        font-size: 1.05rem;
        margin-bottom: 2.2rem;
        font-weight: 300;
    }
    [data-testid="stFileUploader"] {
        background-color: #111111;
        border: 2px dashed #222222;
        border-radius: 12px;
        padding: 1.25rem;
    }
    [data-testid="stFileUploader"]:hover {
        border-color: #444444;
        background-color: #151515;
    }
    .stButton > button {
        width: 100%;
        background-color: #1E1E1E;
        color: #FFFFFF;
        border: 1px solid #333333;
        border-radius: 8px;
        padding: 0.65rem 1rem;
        font-size: 1rem;
        font-weight: 500;
        transition: all 0.18s ease;
        cursor: pointer;
    }
    .stButton > button:hover {
        background-color: #2a2a2a;
        border-color: #555555;
        transform: translateY(-2px);
    }
    .image-container {
        border: 1px solid #222222;
        border-radius: 12px;
        padding: 1rem;
        background-color: #0a0a0a;
        margin: 1.25rem 0;
    }
    .results-container {
        background-color: #070707;
        border: 1px solid #1a1a1a;
        border-radius: 12px;
        padding: 1.5rem;
        margin-top: 1rem;
    }
    .section-header {
        font-size: 1.15rem;
        font-weight: 600;
        margin-bottom: 0.75rem;
        color: #FFFFFF;
    }
    .info-box {
        background-color: #0f0f0f;
        border-left: 4px solid #222222;
        padding: 0.85rem 1.25rem;
        border-radius: 4px;
        margin: 0.75rem 0;
        color: #d7d7d7;
    }
    .severity-badge {
        display: inline-block;
        padding: 0.4rem 0.9rem;
        border-radius: 20px;
        font-weight: 600;
        font-size: 0.85rem;
        margin: 0.6rem 0;
    }
    .severity-minor {
        background-color: #112a11;
        color: #9ae6b4;
        border: 1px solid #254a25;
    }
    .severity-moderate {
        background-color: #2b1e12;
        color: #f6d365;
        border: 1px solid #5a3f2b;
    }
    .severity-severe {
        background-color: #2a1111;
        color: #feb2b2;
        border: 1px solid #5a2b2b;
    }
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    .stSpinner > div { border-top-color: #FFFFFF !important; }
    </style>
""", unsafe_allow_html=True)

# Analysis prompt (embedded; used for the external model)
ANALYSIS_PROMPT = """Analyze this wound image.

Your tasks:
1. Determine the wound severity level (minor, moderate, severe).
2. Identify visible signs of infection or potential sepsis.
3. Provide short, practical first-aid recommendations:
   - Cleaning
   - Dressing
   - When to seek urgent medical care

Return the output as a clear, structured medical-style report.
"""

def image_to_base64(pil_image):
    """Convert PIL Image to base64 string (PNG)"""
    buf = BytesIO()
    pil_image.save(buf, format="PNG")
    return base64.b64encode(buf.getvalue()).decode("utf-8")

def analyze_wound_stub(image_bytes, prompt):
    """
    Local stub for demonstration. Replace this with your API integration later.
    Keep the return keys: 'severity' and 'analysis'.
    """
    # NOTE: This is deterministic simulated output just for POC
    report = (
        "**WOUND ASSESSMENT REPORT**\n\n"
        "**Severity Level:** Moderate\n\n"
        "**Visual Findings:**\n"
        "The wound shows partial-thickness skin loss with moderate surrounding erythema. "
        "No obvious purulent drainage in the provided image. Moderate swelling present.\n\n"
        "**Infection Risk Assessment:**\n"
        "- Mild erythema around margins\n"
        "- No visible pus in photo\n"
        "- Recommend monitoring for systemic signs (fever, increased pain)\n\n"
        "**First-Aid Recommendations:**\n"
        "- Cleaning: Irrigate gently with sterile saline.\n"
        "- Dressing: Apply sterile non-adherent dressing; change daily or if soiled.\n"
        "- Seek urgent care if: fever >38°C, increasing redness, red streaks, pus, or worsening pain.\n\n"
        "**Follow-up:** Reassess in 24-48 hours. This is a preliminary assessment and not a replacement for clinical evaluation."
    )
    return {"severity": "moderate", "analysis": report}

# Main UI
def main():
    st.markdown("<h1>Wound Analysis Prototype</h1>", unsafe_allow_html=True)
    st.markdown(
        '<p class="subtitle">Early-stage proof-of-concept for AI-assisted wound assessment. This is for demonstration only and not a replacement for medical advice.</p>',
        unsafe_allow_html=True
    )

    st.markdown('<div class="section-header">Upload Wound Image</div>', unsafe_allow_html=True)
    uploaded_file = st.file_uploader("Choose an image file", type=["jpg", "jpeg", "png"], help="Upload a clear image of the wound for analysis")

    if uploaded_file is not None:
        try:
            image = Image.open(uploaded_file).convert("RGB")
        except Exception as e:
            st.error(f"Unable to open image: {e}")
            return

        st.markdown('<div class="image-container">', unsafe_allow_html=True)
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            st.image(image, caption="Uploaded Wound Image", use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("Analyze Wound", type="primary"):
            with st.spinner("Analyzing wound image..."):
                # Convert image to bytes (PNG) for API or stub
                img_buf = BytesIO()
                image.save(img_buf, format="PNG")
                img_bytes = img_buf.getvalue()

                # Currently using stub. Replace analyze_wound_stub with your API call function.
                result = analyze_wound_stub(img_bytes, ANALYSIS_PROMPT)

                # Display results
                st.markdown('<div class="results-container">', unsafe_allow_html=True)
                severity = result.get("severity", "unknown").lower()
                badge_class = f"severity-{severity}"
                st.markdown(f'<div class="severity-badge {badge_class}">Severity: {severity.upper()}</div>', unsafe_allow_html=True)
                st.markdown(result.get("analysis", "No analysis available"), unsafe_allow_html=True)
                st.markdown('</div>', unsafe_allow_html=True)

                st.markdown(
                    '<div class="info-box"><strong>Medical Disclaimer:</strong> This output is an automated, preliminary assessment. It is not a substitute for professional medical evaluation.</div>',
                    unsafe_allow_html=True
                )
    else:
        st.markdown(
            '<div class="info-box">Please upload a clear, well-lit image of the wound area to begin analysis.</div>',
            unsafe_allow_html=True
        )

if __name__ == "__main__":
    main()
