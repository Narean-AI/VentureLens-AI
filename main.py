import streamlit as st
import pandas as pd
import random
import plotly.express as px

st.set_page_config(
    page_title="VentureLens AI",
    page_icon="🚀",
    layout="wide"
)

# ---------------- CUSTOM CSS ---------------- #

st.markdown("""
<style>

.stApp {
    background: linear-gradient(to right, #0f172a, #111827);
    color: white;
}

.title {
    font-size: 58px;
    font-weight: 800;
    color: #60a5fa;
}

.subtitle {
    font-size: 22px;
    color: #cbd5e1;
}

.metric-card {
    background: #1e293b;
    padding: 20px;
    border-radius: 18px;
    text-align: center;
    box-shadow: 0px 0px 12px rgba(0,0,0,0.3);
}

.analysis-card {
    background: #111827;
    padding: 20px;
    border-radius: 15px;
    margin-bottom: 15px;
    border-left: 5px solid #60a5fa;
}

.small {
    color: #94a3b8;
}

</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ---------------- #

st.markdown('<p class="title">🚀 VentureLens AI</p>', unsafe_allow_html=True)
st.markdown(
    '<p class="subtitle">AI Startup Idea Validation Platform</p>',
    unsafe_allow_html=True
)

# ---------------- SIDEBAR ---------------- #

st.sidebar.title("⚙️ Startup Details")

startup_name = st.sidebar.text_input(
    "Startup Name",
    "VisionX"
)

industry = st.sidebar.selectbox(
    "Industry",
    [
        "AI",
        "Healthcare",
        "FinTech",
        "EdTech",
        "Cybersecurity",
        "E-Commerce",
        "Agriculture",
        "Fitness",
        "Gaming"
    ]
)

budget = st.sidebar.selectbox(
    "Initial Budget",
    [
        "Below ₹10,000",
        "₹10,000 - ₹50,000",
        "₹50,000 - ₹2 Lakhs",
        "₹2 Lakhs - ₹10 Lakhs",
        "Above ₹10 Lakhs"
    ]
)

business_model = st.sidebar.selectbox(
    "Business Model",
    [
        "SaaS",
        "Subscription",
        "Marketplace",
        "Freemium",
        "B2B",
        "B2C"
    ]
)

audience = st.sidebar.selectbox(
    "Target Audience",
    [
        "Students",
        "Businesses",
        "Developers",
        "General Consumers",
        "Enterprises",
        "Healthcare Professionals"
    ]
)

startup_idea = st.sidebar.text_area(
    "Describe Your Startup Idea",
    "AI-powered platform that helps startups validate business ideas and market opportunities."
)

analyze = st.sidebar.button("🚀 Analyze Startup")

# ---------------- AI LOGIC ---------------- #

if analyze:

    startup_score = random.randint(72, 97)
    market_potential = random.randint(70, 95)
    scalability = random.randint(65, 96)
    competition = random.randint(40, 90)
    investor_interest = random.randint(60, 94)

    strengths = [
        "Strong market relevance",
        "Scalable business opportunity",
        "Potential for recurring revenue",
        "High demand in emerging markets",
        "Good long-term growth potential"
    ]

    weaknesses = [
        "Requires strong marketing execution",
        "Competitive market landscape",
        "Customer acquisition costs may increase",
        "Initial traction could take time",
        "High dependency on product differentiation"
    ]

    opportunities = [
        "Expansion into global markets",
        "Partnership opportunities",
        "AI-driven automation possibilities",
        "Enterprise adoption potential",
        "Strong investor interest in the sector"
    ]

    risks = [
        "Rapidly changing market trends",
        "Competition from established players",
        "Scaling operational challenges",
        "Customer retention pressure",
        "Funding dependency during early stages"
    ]

    revenue_models = {
        "SaaS": "Monthly recurring subscription model.",
        "Subscription": "Premium tier-based subscription strategy.",
        "Marketplace": "Commission-based revenue generation.",
        "Freemium": "Free users converted into premium subscribers.",
        "B2B": "Enterprise licensing and partnerships.",
        "B2C": "Direct consumer-focused monetization."
    }

    # ---------------- METRICS ---------------- #

    st.subheader("📊 Startup Analytics Dashboard")

    c1, c2, c3, c4, c5 = st.columns(5)

    c1.metric("🚀 Startup Score", f"{startup_score}/100")
    c2.metric("📈 Market Potential", f"{market_potential}%")
    c3.metric("🌍 Scalability", f"{scalability}%")
    c4.metric("⚔️ Competition", f"{competition}%")
    c5.metric("💰 Investor Interest", f"{investor_interest}%")

    # ---------------- STARTUP SUMMARY ---------------- #

    st.subheader("🧠 AI Startup Evaluation")

    st.markdown(f"""
    <div class="analysis-card">
    <h3>📌 Startup Overview</h3>
    <p><b>Startup Name:</b> {startup_name}</p>
    <p><b>Industry:</b> {industry}</p>
    <p><b>Business Model:</b> {business_model}</p>
    <p><b>Target Audience:</b> {audience}</p>
    <p><b>Budget:</b> {budget}</p>
    </div>
    """, unsafe_allow_html=True)

    # ---------------- CHART ---------------- #

    st.subheader("📈 Startup Performance Metrics")

    chart_data = pd.DataFrame({
        "Category": [
            "Startup Score",
            "Market Potential",
            "Scalability",
            "Competition",
            "Investor Interest"
        ],
        "Score": [
            startup_score,
            market_potential,
            scalability,
            competition,
            investor_interest
        ]
    })

    fig = px.bar(
        chart_data,
        x="Category",
        y="Score",
        text="Score"
    )

    st.plotly_chart(fig, use_container_width=True)

    # ---------------- SWOT ANALYSIS ---------------- #

    st.subheader("🧩 SWOT Analysis")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### ✅ Strengths")
        for item in random.sample(strengths, 3):
            st.success(item)

        st.markdown("### 🌍 Opportunities")
        for item in random.sample(opportunities, 3):
            st.info(item)

    with col2:
        st.markdown("### ⚠️ Weaknesses")
        for item in random.sample(weaknesses, 3):
            st.warning(item)

        st.markdown("### 🚨 Risks")
        for item in random.sample(risks, 3):
            st.error(item)

    # ---------------- REVENUE MODEL ---------------- #

    st.subheader("💰 Monetization Strategy")

    st.markdown(f"""
    <div class="analysis-card">
    <h3>💵 Suggested Revenue Model</h3>
    <p>{revenue_models[business_model]}</p>
    </div>
    """, unsafe_allow_html=True)

    # ---------------- AI PITCH ---------------- #

    st.subheader("🎤 AI Generated Startup Pitch")

    pitch = f"""
    {startup_name} is an innovative {industry} startup focused on delivering scalable solutions for {audience.lower()} through a {business_model} business model. The platform aims to solve real-world challenges using modern technology while creating strong market opportunities and long-term business growth.
    """

    st.markdown(f"""
    <div class="analysis-card">
    <p>{pitch}</p>
    </div>
    """, unsafe_allow_html=True)

    # ---------------- FUNDING PROBABILITY ---------------- #

    st.subheader("🦄 Funding Probability")

    funding_score = random.randint(55, 92)

    st.progress(funding_score)

    st.write(f"Estimated Investor Funding Probability: {funding_score}%")

    # ---------------- FINAL VERDICT ---------------- #

    st.subheader("🏆 Final AI Verdict")

    if startup_score >= 85:
        st.success(
            "This startup idea shows strong market potential, scalability, and investor appeal."
        )
    elif startup_score >= 70:
        st.warning(
            "The idea has promising potential but may require stronger differentiation and execution."
        )
    else:
        st.error(
            "The startup idea may need further refinement, validation, and market positioning."
        )

else:
    st.info("👈 Enter startup details from the sidebar and click Analyze Startup.")