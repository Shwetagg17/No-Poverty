import streamlit as st
import pandas as pd
import pickle
import plotly.express as px
from utils.recommender import get_recommendations
from utils.predictor import predict_poverty

# Load model
model = pickle.load(open("poverty_model.pkl", "rb"))

st.set_page_config(page_title="AI Agent - No Poverty", layout="wide")

# Navigation Tabs
tab1, tab2, tab3 = st.tabs(["🏠 Home", "🧠 Assessment", "📊 Upload & Analyze"])

# =======================================
# 🏠 HOME TAB
# =======================================
with tab1:
    st.markdown("<h1 style='text-align: center; color: #4CAF50;'>🌍 AI Agent for No Poverty</h1>", unsafe_allow_html=True)
    st.markdown("<h4 style='text-align: center;'>Solving <i>SDG Goal 1</i> with Data + AI</h4>", unsafe_allow_html=True)
    st.divider()

    # Metric Cards
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("🌐 Global Poverty Rate", "8.4%", "-0.7% this year")
    with col2:
        st.metric("📈 Assessments Completed", "1,275", "+125 today")
    with col3:
        st.metric("💡 AI Recommendations", "3,420", "+350 this week")

    st.divider()

    # Chart (simulated)
    st.markdown("### 🌎 Estimated Global Distribution")
    poverty_stats = pd.DataFrame({
        "Status": ["Poor", "Non-Poor"],
        "Percentage": [15, 85]
    })
    fig = px.pie(poverty_stats, names='Status', values='Percentage', title='Global Poverty Split')
    st.plotly_chart(fig, use_container_width=True)

    st.divider()

    # Optional User Info
    with st.expander("📝 Are you a community worker or student?"):
        name = st.text_input("Your Name")
        role = st.radio("You are a:", ["NGO worker", "Data Analyst", "Student", "Other"])
        if name:
            st.success(f"👋 Welcome {name}! Your role as a {role} is important in ending poverty.")

# =======================================
# 🧠 ASSESSMENT TAB
# =======================================
with tab2:
    st.header("🧠 Poverty Risk Assessment")
    st.markdown("Use this tool to predict poverty risk for an individual.")

    # Sidebar inputs
    st.sidebar.header("📋 Enter Individual Data")
    age = st.sidebar.slider("Age", 18, 100)
    education = st.sidebar.selectbox("Education Level", ["None", "Primary", "Secondary", "Higher"])
    income = st.sidebar.number_input("Monthly Income (USD)", 0, 10000)
    employment = st.sidebar.selectbox("Employment Status", ["Unemployed", "Part-time", "Full-time", "Self-employed"])
    family_size = st.sidebar.slider("Family Size", 1, 10)
    region = st.sidebar.selectbox("Region", ["Urban", "Rural"])

    input_df = pd.DataFrame({
        "age": [age],
        "education_level": [education],
        "income": [income],
        "employment_status": [employment],
        "family_size": [family_size],
        "region": [region]
    })

    if st.button("🔍 Assess Poverty Risk"):
        prob, risk = predict_poverty(model, input_df)
        st.subheader(f"📊 Risk Level: {risk}")
        st.write(f"🧮 Probability of Poverty: `{prob:.2f}`")

        st.subheader("💡 AI Recommendations:")
        for r in get_recommendations(input_df.iloc[0]):
            st.markdown(f"- {r}")

        st.success("✅ Assessment complete. Use the recommendations below for intervention.")


# =======================================
# 📊 UPLOAD & ANALYZE TAB
# =======================================
with tab3:
    st.header("📊 Upload & Analyze Community Data")
    uploaded_file = st.file_uploader("Upload your CSV", type=["csv"])

    if uploaded_file:
        df = pd.read_csv(uploaded_file)
        st.subheader("📌 Preview of Uploaded Data")
        st.dataframe(df.head())

        st.subheader("📊 Poverty by Region")
        fig = px.histogram(df, x="region", color="is_poor", barmode="group", title="Poverty Distribution by Region")
        st.plotly_chart(fig, use_container_width=True)

        st.subheader("📈 Income vs Poverty")
        fig2 = px.box(df, x="is_poor", y="income", color="is_poor", labels={"is_poor": "Poverty Status"}, title="Income Distribution by Poverty Status")
        st.plotly_chart(fig2, use_container_width=True)
    else:
        st.info("Upload a CSV file to begin visual analysis.")
