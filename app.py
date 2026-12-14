import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from sklearn.ensemble import RandomForestClassifier
import time

st.set_page_config(
    page_title="MindScope AI",
    page_icon="🧠",
    layout="wide"
)

st.markdown("""
<style>

#MainMenu {visibility:hidden;}
footer {visibility:hidden;}
header {visibility:hidden;}

.stApp{
    background:#0a0a0a;
}

/* HERO */

.hero{
    padding:35px;
    border-radius:20px;
    background:linear-gradient(
        135deg,
        #2d6a4f,
        #7f5539
    );
    text-align:center;
    margin-bottom:20px;
}

/* CARDS */

.card{
    background:#2d2d2d;
    padding:20px;
    border-radius:20px;
    border:1px solid #7f5539;
}

/* BADGE */

.badge{
    background:#2d6a4f;
    color:white;
    padding:15px;
    border-radius:15px;
    text-align:center;
    font-size:20px;
    font-weight:bold;
}

/* BUTTONS */

.stButton > button{

    background:#2d6a4f;
    color:white;

    border:2px solid #7f5539;

    border-radius:15px;

    font-weight:bold;

    transition:all .35s ease;
}

.stButton > button:hover{

    transform:translateY(-4px);

    background:#14532d;

    box-shadow:
    0 0 15px rgba(45,106,79,.5);
}

/* DOWNLOAD BUTTON */

.stDownloadButton > button{

    background:#7f5539;
    color:white;

    border-radius:15px;
}

/* HEADINGS */

.section-title{

    font-size:30px;

    font-weight:900;

    color:#2d6a4f;

    border-left:6px solid #7f5539;

    padding-left:15px;

    margin-bottom:15px;

}

/* PROGRESS */

.stProgress > div > div > div > div{

    background-color:#2d6a4f;

}

</style>
""", unsafe_allow_html=True)


st.markdown("""
<div class='hero'>

<h1 style='
font-size:42px;
font-weight:900;
color:#14532d;
'>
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

st.markdown("""
<div class='section-title'>
📝 Personality Assessment
</div>
""", unsafe_allow_html=True)

tab1, tab2, tab3, tab4 = st.tabs([
    "👥 Social",
    "🧠 Personality",
    "🚀 Leadership",
    "🎯 Goals"
])

with tab1:

    socializing = st.slider(
        "I enjoy meeting new people",
        1,10,5
    )

    communication = st.slider(
        "I communicate confidently",
        1,10,5
    )

    empathy = st.slider(
        "I understand others well",
        1,10,5
    )

    teamwork = st.slider(
        "I enjoy teamwork",
        1,10,5
    )

with tab2:

    reading = st.slider(
        "I enjoy learning",
        1,10,5
    )

    creativity = st.slider(
        "I create new ideas",
        1,10,5
    )

    adaptability = st.slider(
        "I adapt easily",
        1,10,5
    )

    stress = st.slider(
        "I stay calm under pressure",
        1,10,5
    )

with tab3:

    leadership = st.slider(
        "I lead others confidently",
        1,10,5
    )

    confidence = st.slider(
        "I trust my decisions",
        1,10,5
    )

    decision = st.slider(
        "I make difficult decisions",
        1,10,5
    )

    risk = st.slider(
        "I take calculated risks",
        1,10,5
    )

with tab4:

    exercise = st.slider(
        "I maintain healthy habits",
        1,10,5
    )

    planning = st.slider(
        "I plan tasks carefully",
        1,10,5
    )

    goal = st.slider(
        "I set long-term goals",
        1,10,5
    )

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

progress = int(
    (progress_score / 150) * 100
)

st.progress(progress)

st.write(
    f"Assessment Completion: {progress}%"
)





if st.button("🚀 GENERATE PERSONALITY DNA"):

    status = st.empty()

    progress_bar = st.progress(0)

    steps = [
        "🔍 Scanning Behaviour Patterns...",
        "🧠 Analysing Personality DNA...",
        "📊 Evaluating Leadership Traits...",
        "🤝 Measuring Social Intelligence...",
        "🎨 Calculating Creativity Index...",
        "🎯 Predicting Career Matches...",
        "📈 Building Growth Roadmap...",
        "✅ Generating Final Report..."
    ]

    for i, step in enumerate(steps):

        status.info(step)

        progress_bar.progress(
            int((i + 1) / len(steps) * 100)
        )

        time.sleep(0.7)

    leadership_score = leadership * 10
    creativity_score = creativity * 10
    confidence_score = confidence * 10
    communication_score = communication * 10
    empathy_score = empathy * 10
    discipline_score = planning * 10

    metrics = {
        "Leadership": leadership_score,
        "Creativity": creativity_score,
        "Confidence": confidence_score,
        "Communication": communication_score,
        "Empathy": empathy_score,
        "Discipline": discipline_score
    }

    st.markdown("""
    <div class='badge'>
    🏆 MASTER STRATEGIST
    </div>
    """, unsafe_allow_html=True)

    dna_tab, dashboard_tab, career_tab, growth_tab = st.tabs([
        "🧬 Personality DNA",
        "📈 Dashboard",
        "💼 Career Match",
        "🚀 Growth Plan"
    ])

    with dna_tab:

        for trait, score in metrics.items():

            st.write(f"**{trait}**")

            st.progress(int(score))

    with dashboard_tab:

        fig = go.Figure()

        fig.add_trace(
            go.Scatterpolar(
                r=list(metrics.values()),
                theta=list(metrics.keys()),
                fill='toself'
            )
        )

        fig.update_layout(
            paper_bgcolor="#2d2d2d",
            plot_bgcolor="#2d2d2d",
            font_color="white",
            showlegend=False
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with career_tab:

        careers = {
            "Software Engineer":95,
            "Data Scientist":92,
            "Business Analyst":88,
            "Project Manager":84
        }

        for career, score in careers.items():

            st.write(f"**{career}**")

            st.progress(score)

    with growth_tab:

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

    overall = int(
        sum(metrics.values()) / len(metrics)
    )

    st.markdown("""
    <div class='section-title'>
    🎯 AI Personality Insights
    </div>
    """, unsafe_allow_html=True)

    st.info(f"""
Overall Score: {overall}%

Recommended Focus Areas:

• Leadership Development
• Communication Improvement
• Strategic Thinking
• Continuous Learning
""")

    report = f"""
MINDSCOPE AI REPORT

Overall Score: {overall}%

Leadership: {leadership_score}%
Creativity: {creativity_score}%
Confidence: {confidence_score}%
Communication: {communication_score}%
"""

    st.download_button(
        "📄 Download Personality Report",
        report,
        file_name="mindscope_report.txt"
    )

    st.success(
        "✅ Personality DNA Successfully Generated"
    )