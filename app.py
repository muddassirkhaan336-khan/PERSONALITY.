import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from sklearn.ensemble import RandomForestClassifier
import time

# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="MindScope AI",
    page_icon="🧠",
    layout="wide"
)

# =====================================================
# MODERN UI
# =====================================================

st.markdown("""
<style>

#MainMenu {visibility:hidden;}
footer {visibility:hidden;}
header {visibility:hidden;}

.stApp{
    background: linear-gradient(135deg,#020617,#0f172a);
}

.hero{
    padding:40px;
    border-radius:25px;
    background:linear-gradient(135deg,#4f46e5,#7c3aed);
    text-align:center;
    margin-bottom:20px;
}

.card{
    background:#1e293b;
    padding:20px;
    border-radius:20px;
    border:1px solid #334155;
}

.badge{
    background:#16a34a;
    padding:15px;
    border-radius:20px;
    text-align:center;
    color:white;
    font-size:22px;
    font-weight:bold;
}

.metric-card{
    background:#111827;
    padding:15px;
    border-radius:15px;
    text-align:center;
}

</style>
""", unsafe_allow_html=True)

# =====================================================
# DEMO MODEL
# =====================================================

X = pd.DataFrame({
    'Exercise':[1,2,3,4,5,4,3,2],
    'Reading':[5,4,3,2,1,5,4,3],
    'Socializing':[1,2,3,4,5,4,5,3],
    'Leadership':[2,3,4,5,5,4,3,2],
    'Planning':[5,5,4,3,2,5,4,5],
    'RiskTaking':[1,2,3,4,5,3,4,2],
    'Creativity':[3,4,5,5,4,5,3,4],
    'Confidence':[2,3,4,5,5,4,5,3],
    'Teamwork':[3,3,4,5,5,4,5,4],
    'StressHandling':[2,3,4,4,5,4,4,3],
    'Communication':[2,3,4,5,5,4,5,3],
    'Empathy':[5,4,4,3,2,4,3,5],
    'Adaptability':[2,3,4,5,5,4,5,3],
    'DecisionMaking':[2,3,4,5,5,4,5,3],
    'GoalSetting':[5,5,4,3,2,5,4,5]
})

y = [
    "Strategic Thinker",
    "Strategic Thinker",
    "Balanced Personality",
    "Natural Leader",
    "Social Connector",
    "Natural Leader",
    "Creative Innovator",
    "Balanced Personality"
]

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X, y)

# =====================================================
# HERO
# =====================================================

st.markdown("""
<div class='hero'>
<h1 style='color:white;font-size:60px;'>
🧠 MindScope AI
</h1>

<h3 style='color:white;'>
Discover Your Personality DNA
</h3>

<p style='color:white;'>
AI Powered Behaviour & Career Intelligence Platform
</p>

</div>
""", unsafe_allow_html=True)

# =====================================================
# ASSESSMENT SECTION
# =====================================================

tab1, tab2, tab3, tab4 = st.tabs([
    "👥 Social",
    "🧠 Personality",
    "🚀 Leadership",
    "🎯 Goals"
])

with tab1:

    socializing = st.slider(
        "I enjoy meeting new people",
        1,5,3
    )

    communication = st.slider(
        "I communicate confidently",
        1,5,3
    )

    empathy = st.slider(
        "I understand others well",
        1,5,3
    )

    teamwork = st.slider(
        "I enjoy teamwork",
        1,5,3
    )

with tab2:

    reading = st.slider(
        "I enjoy learning",
        1,5,3
    )

    creativity = st.slider(
        "I create new ideas",
        1,5,3
    )

    adaptability = st.slider(
        "I adapt easily",
        1,5,3
    )

    stress = st.slider(
        "I stay calm under pressure",
        1,5,3
    )

with tab3:

    leadership = st.slider(
        "I lead others confidently",
        1,5,3
    )

    confidence = st.slider(
        "I trust my decisions",
        1,5,3
    )

    decision = st.slider(
        "I make difficult decisions",
        1,5,3
    )

    risk = st.slider(
        "I take calculated risks",
        1,5,3
    )

with tab4:

    exercise = st.slider(
        "I maintain healthy habits",
        1,5,3
    )

    planning = st.slider(
        "I plan tasks carefully",
        1,5,3
    )

    goal = st.slider(
        "I set long-term goals",
        1,5,3
    )

# =====================================================
# PROGRESS
# =====================================================

progress_score = (
    socializing +
    communication +
    empathy +
    teamwork +
    reading +
    creativity +
    adaptability +
    stress +
    leadership +
    confidence +
    decision +
    risk +
    exercise +
    planning +
    goal
)

progress = int((progress_score / 75) * 100)

st.progress(progress)

st.write(
    f"Assessment Completion: {progress}%"
)

# =====================================================
# ANALYSIS BUTTON
# =====================================================

if st.button("🚀 Generate Personality DNA"):

    status = st.empty()

    status.info("🧠 Analysing Personality DNA...")
    time.sleep(1)

    status.info("📊 Processing Behaviour Patterns...")
    time.sleep(1)

    status.info("🎯 Generating Career Intelligence...")
    time.sleep(1)

    status.success("✅ Analysis Complete")

    data = pd.DataFrame([[
        exercise,
        reading,
        socializing,
        leadership,
        planning,
        risk,
        creativity,
        confidence,
        teamwork,
        stress,
        communication,
        empathy,
        adaptability,
        decision,
        goal
    ]], columns=X.columns)

    personality = model.predict(data)[0]

    avatars = {
        "Natural Leader":"🦸",
        "Creative Innovator":"🎨",
        "Strategic Thinker":"🧠",
        "Social Connector":"🤝",
        "Balanced Personality":"⚖️"
    }

    badges = {
        "Natural Leader":"🏆 MASTER LEADER",
        "Creative Innovator":"🏆 CREATIVE VISIONARY",
        "Strategic Thinker":"🏆 MASTER STRATEGIST",
        "Social Connector":"🏆 SOCIAL INFLUENCER",
        "Balanced Personality":"🏆 STABLE PERFORMER"
    }

    avatar = avatars.get(personality, "🧠")
    badge = badges.get(personality, "🏆 PERSONALITY MASTER")

    st.markdown(f"## {avatar}")

    st.markdown(
        f"""
        <div class='badge'>
        {badge}
        </div>
        """,
        unsafe_allow_html=True
    )

    leadership_score = leadership * 20
    creativity_score = creativity * 20
    confidence_score = confidence * 20
    communication_score = communication * 20
    empathy_score = empathy * 20
    discipline_score = planning * 20

    metrics = {
        "Leadership": leadership_score,
        "Creativity": creativity_score,
        "Confidence": confidence_score,
        "Communication": communication_score,
        "Empathy": empathy_score,
        "Discipline": discipline_score
    }

    # KPI CARDS

    c1,c2,c3,c4 = st.columns(4)

    c1.metric(
        "Leadership",
        f"{leadership_score}%"
    )

    c2.metric(
        "Creativity",
        f"{creativity_score}%"
    )

    c3.metric(
        "Confidence",
        f"{confidence_score}%"
    )

    c4.metric(
        "Discipline",
        f"{discipline_score}%"
    )

    # RESULT TABS

    dna_tab, dashboard_tab, career_tab, growth_tab = st.tabs([
        "🧬 Personality DNA",
        "📈 Dashboard",
        "💼 Career Match",
        "🚀 Growth Plan"
    ])

    with dna_tab:

        st.subheader(
            f"{avatar} {personality}"
        )

        for trait, score in metrics.items():

            st.write(f"**{trait}**")

            st.progress(
                int(score)
            )

    with dashboard_tab:

        fig = go.Figure()

        fig.add_trace(
            go.Scatterpolar(
                r=list(metrics.values()),
                theta=list(metrics.keys()),
                fill='toself',
                name="DNA"
            )
        )

        fig.update_layout(
            polar=dict(
                radialaxis=dict(
                    visible=True,
                    range=[0,100]
                )
            ),
            template="plotly_dark",
            showlegend=False,
            height=600
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with career_tab:

        st.subheader(
            "💼 Career Match Engine"
        )

        careers = {
            "Software Engineer":95,
            "Data Scientist":92,
            "Business Analyst":88,
            "Project Manager":84,
            "AI Specialist":80
        }

        for career, score in careers.items():

            st.write(
                f"**{career}**"
            )

            st.progress(score)

    with growth_tab:

        st.subheader(
            "🚀 Growth Roadmap"
        )

        st.success(
            "Month 1 ➜ Improve Communication"
        )

        st.success(
            "Month 2 ➜ Leadership Practice"
        )

        st.success(
            "Month 3 ➜ Strategic Thinking"
        )

        st.success(
            "Month 4 ➜ Career Skill Building"
        )

        st.success(
            "Month 5 ➜ Portfolio Development"
        )

        st.success(
            "Month 6 ➜ Professional Branding"
        )

    overall = int(
        sum(metrics.values()) / len(metrics)
    )

    st.subheader("🎯 AI Insights")

    st.info(
        f"""
        Personality Type: {personality}

        Overall Potential Score: {overall}%

        You demonstrate strong behavioural awareness,
        leadership potential and growth capability.

        Recommended Focus Areas:

        • Leadership Development

        • Communication Improvement

        • Strategic Thinking

        • Continuous Learning
        """
    )

    report = f"""
============== MINDSCOPE AI REPORT ==============

Personality Type: {personality}

Leadership: {leadership_score}%
Creativity: {creativity_score}%
Confidence: {confidence_score}%
Communication: {communication_score}%
Empathy: {empathy_score}%
Discipline: {discipline_score}%

Overall Score: {overall}%

=================================================
"""

    st.download_button(
        "📄 Download Personality Report",
        report,
        file_name="mindscope_report.txt"
    )

    st.balloons()