import streamlit as st
import pickle
import pandas as pd

# Load model files
model = pickle.load(open('model.pkl', 'rb'))
le = pickle.load(open('label_encoder.pkl', 'rb'))
all_symptoms = pickle.load(open('symptoms_list.pkl', 'rb'))

desc_df = pd.read_csv('symptom_Description.csv')
prec_df = pd.read_csv('symptom_precaution.csv')

st.set_page_config(
    page_title="MediScan AI",
    page_icon="🧬",
    layout="centered"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Sans:wght@300;400;500&display=swap');

* { font-family: 'DM Sans', sans-serif; }

.stApp {
    background: #070B14;
    color: #E8EDF5;
}

/* Animated background grid */
.stApp::before {
    content: '';
    position: fixed;
    top: 0; left: 0;
    width: 100%; height: 100%;
    background-image: 
        linear-gradient(rgba(0,210,255,0.03) 1px, transparent 1px),
        linear-gradient(90deg, rgba(0,210,255,0.03) 1px, transparent 1px);
    background-size: 40px 40px;
    pointer-events: none;
    z-index: 0;
}

.main .block-container {
    padding: 2rem 2rem 4rem;
    max-width: 780px;
    position: relative;
    z-index: 1;
}

/* Hero header */
.hero {
    text-align: center;
    padding: 3rem 0 2rem;
    position: relative;
}

.hero-badge {
    display: inline-block;
    background: linear-gradient(135deg, rgba(0,210,255,0.1), rgba(0,150,255,0.1));
    border: 1px solid rgba(0,210,255,0.25);
    color: #00D2FF;
    font-size: 0.7rem;
    font-weight: 600;
    letter-spacing: 0.2em;
    text-transform: uppercase;
    padding: 0.4rem 1rem;
    border-radius: 20px;
    margin-bottom: 1.2rem;
}

.hero h1 {
    font-family: 'Syne', sans-serif !important;
    font-size: 3.2rem !important;
    font-weight: 800 !important;
    background: linear-gradient(135deg, #FFFFFF 0%, #00D2FF 50%, #0096FF 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    line-height: 1.1 !important;
    margin: 0 0 1rem !important;
    letter-spacing: -0.02em;
}

.hero p {
    color: #6B7FA3;
    font-size: 1rem;
    font-weight: 300;
    letter-spacing: 0.02em;
    margin: 0;
}

/* Glow orb */
.glow-orb {
    position: absolute;
    top: -20px;
    left: 50%;
    transform: translateX(-50%);
    width: 300px;
    height: 300px;
    background: radial-gradient(circle, rgba(0,210,255,0.06) 0%, transparent 70%);
    pointer-events: none;
    border-radius: 50%;
}

/* Stats bar */
.stats-bar {
    display: flex;
    justify-content: center;
    gap: 2rem;
    padding: 1.2rem 2rem;
    background: rgba(255,255,255,0.02);
    border: 1px solid rgba(255,255,255,0.05);
    border-radius: 16px;
    margin-bottom: 2rem;
}

.stat-item {
    text-align: center;
}

.stat-number {
    font-family: 'Syne', sans-serif;
    font-size: 1.4rem;
    font-weight: 700;
    color: #00D2FF;
    line-height: 1;
}

.stat-label {
    font-size: 0.7rem;
    color: #4A5568;
    text-transform: uppercase;
    letter-spacing: 0.1em;
    margin-top: 0.2rem;
}

/* Selector card */
.selector-card {
    background: rgba(255,255,255,0.02);
    border: 1px solid rgba(255,255,255,0.07);
    border-radius: 20px;
    padding: 1.8rem;
    margin-bottom: 1.5rem;
    position: relative;
    overflow: hidden;
}

.selector-card::before {
    content: '';
    position: absolute;
    top: 0; left: 0;
    width: 100%; height: 2px;
    background: linear-gradient(90deg, transparent, #00D2FF, transparent);
    opacity: 0.5;
}

.card-label {
    font-size: 0.72rem;
    font-weight: 600;
    letter-spacing: 0.15em;
    text-transform: uppercase;
    color: #00D2FF;
    margin-bottom: 0.8rem;
}

/* Streamlit multiselect override */
.stMultiSelect > div > div {
    background: rgba(0,0,0,0.3) !important;
    border: 1px solid rgba(0,210,255,0.2) !important;
    border-radius: 12px !important;
    color: #E8EDF5 !important;
}

.stMultiSelect > div > div:focus-within {
    border-color: rgba(0,210,255,0.5) !important;
    box-shadow: 0 0 0 3px rgba(0,210,255,0.08) !important;
}

/* Tag pills */
span[data-baseweb="tag"] {
    background: linear-gradient(135deg, rgba(0,210,255,0.15), rgba(0,150,255,0.15)) !important;
    border: 1px solid rgba(0,210,255,0.3) !important;
    border-radius: 8px !important;
    color: #00D2FF !important;
}

/* Button */
.stButton > button {
    width: 100%;
    background: linear-gradient(135deg, #00D2FF, #0096FF) !important;
    color: #070B14 !important;
    font-family: 'Syne', sans-serif !important;
    font-weight: 700 !important;
    font-size: 0.95rem !important;
    letter-spacing: 0.05em !important;
    border: none !important;
    border-radius: 14px !important;
    padding: 0.85rem 2rem !important;
    transition: all 0.3s ease !important;
    text-transform: uppercase !important;
}

.stButton > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 8px 30px rgba(0,210,255,0.3) !important;
}

/* Result cards */
.result-main {
    background: linear-gradient(135deg, rgba(0,210,255,0.06), rgba(0,150,255,0.04));
    border: 1px solid rgba(0,210,255,0.2);
    border-radius: 20px;
    padding: 2rem;
    margin: 1.5rem 0;
    position: relative;
    overflow: hidden;
}

.result-main::after {
    content: '🧬';
    position: absolute;
    right: 1.5rem;
    top: 1.5rem;
    font-size: 2.5rem;
    opacity: 0.15;
}

.result-disease-label {
    font-size: 0.7rem;
    font-weight: 600;
    letter-spacing: 0.2em;
    text-transform: uppercase;
    color: #00D2FF;
    margin-bottom: 0.5rem;
}

.result-disease-name {
    font-family: 'Syne', sans-serif;
    font-size: 2rem;
    font-weight: 800;
    color: #FFFFFF;
    line-height: 1.1;
    margin-bottom: 1rem;
}

.confidence-bar-wrap {
    background: rgba(255,255,255,0.05);
    border-radius: 100px;
    height: 6px;
    overflow: hidden;
    margin-top: 0.5rem;
}

.confidence-bar-fill {
    height: 100%;
    border-radius: 100px;
    background: linear-gradient(90deg, #00D2FF, #0096FF);
}

.confidence-text {
    display: flex;
    justify-content: space-between;
    font-size: 0.78rem;
    color: #6B7FA3;
    margin-bottom: 0.3rem;
}

/* Info sections */
.info-section {
    background: rgba(255,255,255,0.02);
    border: 1px solid rgba(255,255,255,0.06);
    border-radius: 16px;
    padding: 1.5rem;
    margin: 1rem 0;
}

.info-section-title {
    font-family: 'Syne', sans-serif;
    font-size: 0.8rem;
    font-weight: 700;
    letter-spacing: 0.15em;
    text-transform: uppercase;
    color: #4A90E2;
    margin-bottom: 0.8rem;
    display: flex;
    align-items: center;
    gap: 0.5rem;
}

.info-section p {
    color: #8A99B3;
    font-size: 0.9rem;
    line-height: 1.7;
    margin: 0;
}

.prec-item {
    display: flex;
    align-items: flex-start;
    gap: 0.8rem;
    padding: 0.6rem 0;
    border-bottom: 1px solid rgba(255,255,255,0.04);
    color: #8A99B3;
    font-size: 0.9rem;
}

.prec-item:last-child { border-bottom: none; }

.prec-dot {
    width: 6px;
    height: 6px;
    background: #00D2FF;
    border-radius: 50%;
    margin-top: 0.45rem;
    flex-shrink: 0;
}

/* Warning */
.warning-strip {
    background: rgba(255,180,0,0.05);
    border: 1px solid rgba(255,180,0,0.15);
    border-radius: 12px;
    padding: 0.8rem 1.2rem;
    color: #B8860B;
    font-size: 0.82rem;
    text-align: center;
    margin-top: 1.5rem;
    letter-spacing: 0.02em;
}

/* Hide streamlit defaults */
#MainMenu, footer, header { visibility: hidden; }
.stDeployButton { display: none; }
</style>
""", unsafe_allow_html=True)

# Hero Section
st.markdown("""
<div class="hero">
    <div class="glow-orb"></div>
    <div class="hero-badge">⚡ AI-Powered Diagnosis</div>
    <h1>MediScan AI</h1>
    <p>Intelligent symptom analysis powered by machine learning</p>
</div>
""", unsafe_allow_html=True)

# Stats Bar
st.markdown("""
<div class="stats-bar">
    <div class="stat-item">
        <div class="stat-number">41</div>
        <div class="stat-label">Diseases</div>
    </div>
    <div class="stat-item">
        <div class="stat-number">132</div>
        <div class="stat-label">Symptoms</div>
    </div>
    <div class="stat-item">
        <div class="stat-number">100%</div>
        <div class="stat-label">Accuracy</div>
    </div>
    <div class="stat-item">
        <div class="stat-number">4920</div>
        <div class="stat-label">Records</div>
    </div>
</div>
""", unsafe_allow_html=True)

# Selector Card
st.markdown('<div class="selector-card"><div class="card-label">🔍 Symptom Input</div>', unsafe_allow_html=True)

selected_symptoms = st.multiselect(
    "Select all symptoms you are experiencing:",
    options=sorted(all_symptoms),
    placeholder="Search and select symptoms...",
    label_visibility="collapsed"
)

st.markdown('</div>', unsafe_allow_html=True)

# Predict Button
predict_clicked = st.button("🧬 Analyze Symptoms", use_container_width=True)

if predict_clicked:
    if len(selected_symptoms) < 2:
        st.markdown("""
        <div style="background:rgba(255,80,80,0.06);border:1px solid rgba(255,80,80,0.2);
        border-radius:12px;padding:1rem 1.5rem;color:#FF6B6B;font-size:0.9rem;text-align:center;margin-top:1rem;">
            ⚠️ Please select at least 2 symptoms for accurate analysis.
        </div>
        """, unsafe_allow_html=True)
    else:
        input_vector = [1 if s in selected_symptoms else 0 for s in all_symptoms]
        input_df = pd.DataFrame([input_vector], columns=all_symptoms)
        prediction = model.predict(input_df)
        disease = le.inverse_transform(prediction)[0]
        confidence = model.predict_proba(input_df).max() * 100

        # Result Card
        st.markdown(f"""
        <div class="result-main">
            <div class="result-disease-label">Diagnosis Result</div>
            <div class="result-disease-name">{disease}</div>
            <div class="confidence-text">
                <span>Confidence Score</span>
                <span style="color:#00D2FF;font-weight:600;">{confidence:.1f}%</span>
            </div>
            <div class="confidence-bar-wrap">
                <div class="confidence-bar-fill" style="width:{min(confidence,100):.1f}%"></div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        # Description
        desc = desc_df[desc_df['Disease'] == disease]['Description']
        if not desc.empty:
            st.markdown(f"""
            <div class="info-section">
                <div class="info-section-title">📋 About this Condition</div>
                <p>{desc.values[0]}</p>
            </div>
            """, unsafe_allow_html=True)

        # Precautions
        prec = prec_df[prec_df['Disease'] == disease]
        if not prec.empty:
            prec_html = '<div class="info-section"><div class="info-section-title">🛡️ Recommended Precautions</div>'
            for i in range(1, 5):
                col = f'Precaution_{i}'
                if col in prec.columns and pd.notna(prec[col].values[0]):
                    prec_html += f'<div class="prec-item"><div class="prec-dot"></div><span>{prec[col].values[0].strip()}</span></div>'
            prec_html += '</div>'
            st.markdown(prec_html, unsafe_allow_html=True)

        # Warning
        st.markdown("""
        <div class="warning-strip">
            ⚕️ This tool is for informational purposes only. Always consult a qualified medical professional for diagnosis and treatment.
        </div>
        """, unsafe_allow_html=True)