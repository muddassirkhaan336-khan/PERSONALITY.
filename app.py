# ==================================================
# 🧠 Insight360 – Big Five Personality Analyzer
# Data: 600,000+ people (IPIP Big Five, 50 items)  |  Models: archetype clusters + Quick Insight regression
# ==================================================
import datetime
import json
import math
import os
import time

import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

st.set_page_config(page_title="Insight360", page_icon="🧠", layout="wide")

GREEN, LIGHT_GREEN, BROWN, TAN, BG = "#2d6a4f", "#52b788", "#7f5539", "#b08968", "#2d2d2d"

st.markdown("""
<style>
@keyframes gradientMove {0%{background-position:0% 50%}50%{background-position:100% 50%}100%{background-position:0% 50%}}
@keyframes fadeUp {from{opacity:0;transform:translateY(24px)}to{opacity:1;transform:translateY(0)}}
@keyframes grow {from{width:0}to{width:var(--w)}}
@keyframes pop {0%{opacity:0;transform:scale(.3) rotate(-8deg)}70%{transform:scale(1.12) rotate(2deg)}100%{opacity:1;transform:scale(1) rotate(0)}}
@keyframes pulse {0%{box-shadow:0 0 0 0 rgba(82,183,136,.55)}70%{box-shadow:0 0 0 16px rgba(82,183,136,0)}100%{box-shadow:0 0 0 0 rgba(82,183,136,0)}}
@keyframes float {0%,100%{transform:translateY(0)}50%{transform:translateY(-6px)}}

.main-title{font-size:3rem;font-weight:800;text-align:center;margin:0;
  background:linear-gradient(90deg,#52b788,#b08968,#52b788,#b08968);background-size:300% 300%;
  -webkit-background-clip:text;-webkit-text-fill-color:transparent;animation:gradientMove 6s ease infinite;}
.sub-title{text-align:center;color:#bdbdbd;margin-bottom:1.2rem;animation:fadeUp .9s ease both;}
.brain{display:inline-block;animation:float 3s ease-in-out infinite;}

.hero{background:linear-gradient(135deg,#2d6a4f 0%,#1f1f1f 70%);border:1px solid #52b78855;border-radius:20px;
  padding:28px;text-align:center;animation:fadeUp .8s ease both;margin-bottom:18px;}
.letters{display:flex;gap:14px;justify-content:center;flex-wrap:wrap;margin:10px 0 6px;}
.letter{background:#1f1f1f;border:2px solid #52b788;border-radius:16px;padding:10px 22px;min-width:96px;opacity:0;
  animation:pop .7s cubic-bezier(.2,1.2,.3,1) forwards;}
.letter b{display:block;font-size:2.8rem;color:#52b788;line-height:1.1}
.letter span{font-size:.78rem;color:#cfcfcf;letter-spacing:.06em;text-transform:uppercase}
.archetype{font-size:1.5rem;font-weight:700;margin-top:10px}
.tagline{color:#d0d0d0;font-style:italic}

.card{background:#2d2d2d;border-radius:14px;padding:16px 18px;border:1px solid #3d3d3d;margin-bottom:12px;animation:fadeUp .7s ease both;}
.card h4{margin:0 0 6px 0}
.bar-row{margin:9px 0}
.bar-head{display:flex;justify-content:space-between;font-size:.92rem;margin-bottom:3px}
.bar-bg{background:#1f1f1f;border-radius:10px;height:14px;overflow:hidden}
.bar-fill{height:100%;border-radius:10px;width:0;animation:grow 1.3s cubic-bezier(.2,.8,.2,1) forwards;}
.badge{padding:2px 10px;border-radius:12px;font-size:.75rem;font-weight:700;color:#fff}
.b-elite{background:#2d6a4f}.b-avg{background:#b7791f}.b-low{background:#a4343a}
.career{display:flex;justify-content:space-between;align-items:center}
.pct{font-size:1.6rem;font-weight:800;color:#52b788}
.phase{border-left:4px solid #52b788;padding:6px 14px;margin:8px 0;background:#262626;border-radius:0 10px 10px 0;animation:fadeUp .7s ease both;}

div.stButton>button[kind="primary"]{background:linear-gradient(90deg,#2d6a4f,#52b788);border:none;font-weight:800;
  font-size:1.15rem;padding:.7rem 1rem;border-radius:14px;animation:pulse 2.2s infinite;transition:transform .2s;}
div.stButton>button[kind="primary"]:hover{transform:scale(1.03);}
[data-testid="stMetric"]{background:#2d2d2d;border:1px solid #3d3d3d;border-radius:14px;padding:12px 16px;animation:fadeUp .7s ease both;}

@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700;800&family=Poppins:wght@400;500;600&display=swap');
html, body, [class*="css"] {font-family:'Poppins',sans-serif;}
.main-title{font-family:'Playfair Display',Georgia,serif !important;font-size:3.4rem !important;letter-spacing:.5px;line-height:1.1;}
.sub-title{font-size:1rem !important;}
.sec{display:flex;align-items:center;gap:16px;margin:34px 0 14px;padding-bottom:12px;border-bottom:3px solid transparent;
  border-image:linear-gradient(90deg,#52b788,#b08968,transparent) 1;animation:fadeUp .7s ease both;}
.sec-ico{background:linear-gradient(135deg,#2d6a4f,#52b788);border-radius:16px;padding:7px 12px;font-size:1.5rem;line-height:1.1;box-shadow:0 6px 18px rgba(82,183,136,.25);}
.sec h2{font-family:'Playfair Display',Georgia,serif;font-size:1.9rem;font-weight:800;margin:0;padding:0;color:#f6f1e7;line-height:1.15;}
.sec p{margin:2px 0 0;color:#a9b8ae;font-size:.92rem;}
.job{background:linear-gradient(160deg,#2d6a4f 0%,#262626 75%);border:1px solid #52b78866;border-radius:18px;padding:20px 16px;text-align:center;animation:fadeUp .8s ease both;height:100%;}
.job-medal{font-size:2.4rem;animation:float 3s ease-in-out infinite}
.job-name{font-family:'Playfair Display',Georgia,serif;font-size:1.35rem;font-weight:700;margin:6px 0;min-height:3.4rem;display:flex;align-items:center;justify-content:center;}
.job .pct{font-size:2.6rem;line-height:1}
.job-why{margin-top:12px;font-size:.88rem;color:#d4e6da;background:#1f1f1f88;border-radius:10px;padding:8px 10px;}
.super{background:linear-gradient(90deg,#b0896833,#52b78833);border:1px solid #b0896866;border-radius:14px;padding:12px 18px;margin-bottom:14px;font-size:1.05rem;animation:fadeUp .7s ease both;}
.mission{background:#2d2d2d;border:1px solid #3d3d3d;border-top:5px solid #52b788;border-radius:16px;padding:18px 16px;animation:fadeUp .8s ease both;height:100%;}
.m-emoji{font-size:2.2rem}.m-title{font-family:'Playfair Display',Georgia,serif;font-size:1.3rem;font-weight:700;margin:2px 0 10px;}
.m-bar{position:relative;background:#1f1f1f;height:12px;border-radius:8px;margin:6px 0 4px;}
.m-now{height:100%;border-radius:8px;width:0;background:linear-gradient(90deg,#b08968,#52b788);animation:grow 1.4s ease forwards;}
.m-goal{position:absolute;top:-4px;width:4px;height:20px;background:#e9c46a;border-radius:3px;}
.m-score{font-weight:700;color:#52b788;margin-bottom:10px}.m-score span{color:#e9c46a;font-weight:500;font-size:.9rem}
.m-line{font-size:.92rem;margin:6px 0;color:#e8e8e8}
.m-badge{margin-top:12px;background:#52b78822;border:1px dashed #52b788;border-radius:10px;padding:6px 10px;font-size:.85rem;text-align:center;color:#b7e4c7;}

div[data-testid="stSlider"]{background:linear-gradient(135deg,#2d2d2d 0%,#262b28 100%);border:1px solid #3d3d3d;border-left:6px solid #52b788;
  border-radius:14px;padding:10px 18px 2px;margin-bottom:10px;box-shadow:0 4px 14px rgba(0,0,0,.25);transition:transform .2s,border-color .2s;}
div[data-testid="stSlider"]:hover{transform:translateX(4px);border-left-color:#e9c46a;}
div[data-testid="stSlider"] label p{font-size:1rem !important;font-weight:600 !important;color:#ffffff !important;line-height:1.5;
  background:linear-gradient(transparent 62%,rgba(82,183,136,.45) 62%);display:inline;padding:0 4px;}

/* ---------- TABS ---------- */
[data-testid="stTabs"] [role="tablist"]{gap:4px;border-bottom:2px solid #3a3a3a;}
[data-testid="stTab"]{height:auto !important;padding:8px 14px !important;border-radius:10px 10px 0 0;border:none !important;outline:none !important;box-shadow:none !important;transition:background .25s;}
[data-testid="stTab"]:focus,[data-testid="stTab"]:focus-visible{outline:none !important;box-shadow:none !important;}
[data-testid="stTab"] p{font-family:'Poppins',sans-serif !important;font-size:1.12rem !important;font-weight:600 !important;margin:0;}
[data-testid="stTab"] [data-testid="stMarkdownContainer"]{line-height:1.2;}
[data-testid="stTab"]:hover{background:#52b78814;}
[data-testid="stTab"]:hover p{color:#e9c46a;}
[data-testid="stTab"][aria-selected="true"]{background:linear-gradient(180deg,#52b78824,transparent);}
[data-testid="stTab"][aria-selected="true"] p{color:#52b788 !important;}
[data-testid="stTab"] > div[data-rac]{background-color:#52b788 !important;height:3px !important;border-radius:3px;}
[data-testid="stTabs"] [data-testid="stTabs"] [data-testid="stTab"]{padding:6px 9px !important;}
[data-testid="stTabs"] [data-testid="stTabs"] [data-testid="stTab"] p{font-size:.84rem !important;font-weight:600 !important;}

/* ---------- GLASS SLIDER (0 to 100) ---------- */
[data-testid="stSlider"] [role="group"]{padding-top:24px !important;padding-bottom:0 !important;}
[data-testid="stSlider"] [data-orientation="horizontal"][style]{height:22px !important;padding-top:8px !important;padding-bottom:8px !important;}
[data-testid="stSlider"] [data-orientation="horizontal"][style] > div:first-child{
  position:relative;overflow:visible !important;height:9px !important;border-radius:9px !important;background-image:none !important;
  background:linear-gradient(180deg,#252d41,#161b29) !important;box-shadow:inset 0 1px 3px rgba(0,0,0,.75),0 0 0 1px rgba(255,255,255,.07);}
[data-testid="stSlider"] [data-orientation="horizontal"][style] > div:first-child::before{
  content:"";position:absolute;left:0;top:0;bottom:0;width:0;border-radius:9px;
  background:linear-gradient(90deg,#5f78a6,#a9bde3 65%,#dfe8f9);box-shadow:0 0 9px rgba(185,201,232,.55);transition:width .1s ease;}
[data-testid="stSlider"] [data-orientation="horizontal"][style] > div:nth-child(2){
  width:19px !important;height:19px !important;box-sizing:border-box;border:none !important;
  background:radial-gradient(circle at 35% 30%,#ffffff,#d3ddf3 58%,#9fb1d8) !important;
  box-shadow:0 2px 8px rgba(0,0,0,.65),0 0 0 3px rgba(185,201,232,.25),0 0 14px rgba(185,201,232,.55) !important;transition:transform .15s,box-shadow .15s;cursor:grab;}
[data-testid="stSlider"] [data-orientation="horizontal"][style] > div:nth-child(2):hover{transform:translate(-50%,-50%) scale(1.14) !important;
  box-shadow:0 2px 8px rgba(0,0,0,.65),0 0 0 5px rgba(185,201,232,.3),0 0 20px rgba(185,201,232,.7) !important;}
[data-testid="stSliderThumbValue"]{top:-28px !important;left:50% !important;transform:translateX(-50%) !important;bottom:auto !important;
  background:rgba(14,18,30,.88);border:1px solid rgba(255,255,255,.8);border-radius:12px;padding:0 10px !important;box-shadow:0 3px 9px rgba(0,0,0,.5);white-space:nowrap;}
[data-testid="stSliderThumbValue"] p{font-size:.8rem !important;font-weight:600 !important;color:#ffffff !important;margin:0 !important;}
[data-testid="stSliderTickBar"]{display:none !important;}
[data-testid="stSlider"]::after{content:"0 100";display:block;text-align:justify;text-align-last:justify;padding:0 0 4px 1px;font-size:.68rem;font-weight:600;color:#aab5cc;}

/* ---------- COMPACT LAYOUT ---------- */
.block-container{padding-top:2.2rem !important;}
.main-title{font-size:2.5rem !important;}
.sub-title{margin-bottom:.3rem !important;font-size:.9rem !important;}
[data-testid="stTabs"] [data-testid="stVerticalBlock"]{gap:.4rem !important;}
div[data-testid="stSlider"]{padding:4px 14px 0 !important;margin-bottom:0 !important;border-left-width:4px !important;border-radius:10px !important;box-shadow:none !important;}
div[data-testid="stSlider"]:hover{transform:none !important;}
div[data-testid="stSlider"] label{min-height:0 !important;margin:0 !important;padding:0 !important;}
div[data-testid="stSlider"] label p{font-size:.86rem !important;line-height:1.25 !important;}
[data-testid="stTabs"] [data-testid="stTabs"] [data-testid="stTab"]{padding:5px 5px !important;}
[data-testid="stTabs"] [data-testid="stTabs"] [data-testid="stTab"] p{font-size:.74rem !important;font-weight:600 !important;}
</style>



""", unsafe_allow_html=True)



def _slider_fill_css():
    """Glass fill that follows the handle (pure CSS): the handle's inline style 'left: N%' is matched for N = 0..100."""
    return "\n".join(
        '[data-testid="stSlider"] [data-orientation="horizontal"][style]:has(> div[style*="left: %d%%"]) > div:first-child::before{width:%d%%;}' % (v, v)
        for v in range(101))


st.markdown(f"<style>{_slider_fill_css()}</style>", unsafe_allow_html=True)

N_PEOPLE = "600,000"
st.markdown('<h1 class="main-title"><span class="brain">🧠</span> Insight360</h1>', unsafe_allow_html=True)
st.markdown(f'<p class="sub-title">Compare yourself with {N_PEOPLE}+ people · AI archetype · Career match · Growth missions</p>', unsafe_allow_html=True)

# ==================================================
# MODEL FILES (made by train_model.py from the Big Five dataset)
# ==================================================
DOM = ["E", "S", "A", "C", "O"]
DNAME = {"E": "Extraversion", "S": "Emotional Stability", "A": "Agreeableness", "C": "Conscientiousness", "O": "Openness"}
DPOLES = {"E": ("Reserved", "Outgoing"), "S": ("Sensitive", "Calm"), "A": ("Candid", "Warm"), "C": ("Spontaneous", "Organised"), "O": ("Grounded", "Curious")}
DLETTER = {"O": "O", "C": "C", "E": "E", "A": "A", "S": "S"}
WATCH = {"E": "You may hold back in groups – practise speaking up once a day.", "S": "Stress can build up – add short calming routines.",
         "A": "You can come across as blunt – add a little warmth.", "C": "Deadlines may slip – use a simple weekly plan.",
         "O": "You may resist change – try one new thing each month."}
NEG = {"E": [2, 4, 6, 8, 10], "S": [1, 3, 5, 6, 7, 8, 9, 10], "A": [1, 3, 5, 7], "C": [2, 4, 6, 8], "O": [2, 4, 6]}   # reverse-keyed items
PREFIX = {"E": "EXT", "S": "EST", "A": "AGR", "C": "CSN", "O": "OPN"}


@st.cache_resource
def load_model():
    try:
        with open("insight360_model.json") as f:
            return json.load(f)
    except Exception:
        return None


MODEL = load_model()
if MODEL is None:
    st.error("insight360_model.json not found. Put it next to app.py (or run `python train_model.py data-final.csv`).")
    st.stop()


@st.cache_resource
def load_quick():
    try:
        import joblib
        return joblib.load("insight360_quick.joblib")
    except Exception:
        return None


# ==================================================
# QUESTION BANK  – 80 questions in 8 categories (0 = Disagree, 100 = Agree)
# ==================================================
B5 = {
 "EXT1": "I am the life of the party.", "EXT2": "I don't talk a lot.", "EXT3": "I feel comfortable around people.", "EXT4": "I keep in the background.",
 "EXT5": "I start conversations.", "EXT6": "I have little to say.", "EXT7": "I talk to a lot of different people at parties.",
 "EXT8": "I don't like to draw attention to myself.", "EXT9": "I don't mind being the center of attention.", "EXT10": "I am quiet around strangers.",
 "EST1": "I get stressed out easily.", "EST2": "I am relaxed most of the time.", "EST3": "I worry about things.", "EST4": "I seldom feel blue.",
 "EST5": "I am easily disturbed.", "EST6": "I get upset easily.", "EST7": "I change my mood a lot.", "EST8": "I have frequent mood swings.",
 "EST9": "I get irritated easily.", "EST10": "I often feel blue.",
 "AGR1": "I feel little concern for others.", "AGR2": "I am interested in people.", "AGR3": "I insult people.", "AGR4": "I sympathize with others' feelings.",
 "AGR5": "I am not interested in other people's problems.", "AGR6": "I have a soft heart.", "AGR7": "I am not really interested in others.",
 "AGR8": "I take time out for others.", "AGR9": "I feel others' emotions.", "AGR10": "I make people feel at ease.",
 "CSN1": "I am always prepared.", "CSN2": "I leave my belongings around.", "CSN3": "I pay attention to details.", "CSN4": "I make a mess of things.",
 "CSN5": "I get chores done right away.", "CSN6": "I often forget to put things back in their proper place.", "CSN7": "I like order.",
 "CSN8": "I shirk my duties.", "CSN9": "I follow a schedule.", "CSN10": "I am exacting in my work.",
 "OPN1": "I have a rich vocabulary.", "OPN2": "I have difficulty understanding abstract ideas.", "OPN3": "I have a vivid imagination.",
 "OPN4": "I am not interested in abstract ideas.", "OPN5": "I have excellent ideas.", "OPN6": "I do not have a good imagination.",
 "OPN7": "I am quick to understand things.", "OPN8": "I use difficult words.", "OPN9": "I spend time reflecting on things.", "OPN10": "I am full of ideas.",
}
SIGN = {f"{PREFIX[d]}{i}": (-1 if i in NEG[d] else 1) for d in DOM for i in range(1, 11)}
EXTRA = {
 "🚀 Leadership": [("decisiveness", "I make decisions quickly and stick to them"), ("initiative", "I take the first step without waiting to be told"),
   ("vision", "I can picture where a team or project should be in 5 years"), ("responsibility", "I take ownership of results – good or bad"),
   ("influence", "People naturally listen to me and follow my lead"), ("delegation", "I trust others and hand over tasks easily"),
   ("motivate", "I can lift people's motivation when they feel low"), ("stand_up", "I speak up when I disagree, even with seniors"),
   ("deadline", "I finish my tasks before the deadline"), ("calm_leader", "I stay calm when I am responsible for a group")],
 "🛠️ Work Style": [("communication", "I explain my ideas clearly and confidently"), ("teamwork", "I enjoy working in a team more than alone"),
   ("analytical", "I enjoy analysing data and solving complex problems"), ("problem_solving", "When something breaks I enjoy finding the cause"),
   ("tools", "I enjoy learning new tools and technology"), ("pressure", "I perform well under tight deadlines"),
   ("adaptability", "I adapt quickly when plans suddenly change"), ("details", "I double-check my work for errors"),
   ("listening", "I listen carefully without interrupting"), ("planning", "I plan my steps before starting a big task")],
 "🎯 Growth": [("goal_clarity", "I have clear written goals for my future"), ("discipline", "I follow through on routines even when I'm not motivated"),
   ("learning", "I constantly learn new skills and concepts"), ("resilience", "I bounce back quickly after failure"),
   ("risk_taking", "I'm comfortable taking risks and trying the unknown"), ("curious_learn", "Every week I read, watch or practise something new"),
   ("feedback", "I accept feedback without getting defensive"), ("tracking", "I track my progress towards my goals"),
   ("time_mgmt", "I manage my time well and avoid procrastination"), ("comfort_zone", "I regularly step outside my comfort zone")],
}
CAT_LABEL = {"E": "🎉 Extraversion", "S": "🌊 Emotions", "A": "🤝 Agreeableness", "C": "📋 Conscientiousness", "O": "💡 Openness"}
QUESTIONS = {CAT_LABEL[d]: [(f"{PREFIX[d]}{i}", B5[f"{PREFIX[d]}{i}"]) for i in range(1, 11)] for d in DOM}
QUESTIONS.update(EXTRA)
ALL_KEYS = [k for qs in QUESTIONS.values() for k, _ in qs]

# Qualities = weighted blend of Big Five domain scores (E,S,A,C,O) and the extra questions
TRAIT_MAP = {
    "Social Intelligence": [("E", 2), ("A", 1), ("teamwork", 1)],
    "Empathy": [("A", 3), ("listening", 1)],
    "Communication": [("E", 1), ("communication", 2), ("influence", 1), ("stand_up", 1)],
    "Analytical Thinking": [("O", 1), ("C", 1), ("analytical", 2), ("problem_solving", 1), ("tools", 1)],
    "Creativity": [("O", 3), ("curious_learn", 1), ("learning", 1)],
    "Leadership": [("E", 1), ("C", 1), ("decisiveness", 1), ("initiative", 1), ("delegation", 1), ("motivate", 1), ("responsibility", 1)],
    "Discipline": [("C", 3), ("deadline", 1), ("time_mgmt", 1), ("tracking", 1), ("discipline", 1), ("details", 1), ("planning", 1)],
    "Adaptability": [("S", 1), ("O", 1), ("adaptability", 1), ("risk_taking", 1), ("comfort_zone", 1), ("feedback", 1)],
    "Resilience": [("S", 3), ("resilience", 1), ("calm_leader", 1), ("pressure", 1)],
    "Vision": [("O", 1), ("vision", 2), ("goal_clarity", 1)],
}
TRAIT_ORDER = list(TRAIT_MAP.keys())

# Career profiles: required level (0-100) for each trait in TRAIT_ORDER, 0 = not important
#            Social Empath Comm Analyt Creat Lead Disc Adapt Resil Vision
CAREERS = {
    "Software Engineer / Data Scientist": [0, 0, 0, 85, 65, 0, 70, 55, 0, 55],
    "Entrepreneur / Founder": [0, 0, 70, 0, 0, 85, 0, 75, 85, 85],
    "Psychologist / Counselor": [70, 90, 75, 55, 0, 0, 0, 0, 70, 0],
    "Teacher / Trainer": [75, 75, 85, 0, 0, 0, 70, 0, 0, 0],
    "Project / Operations Manager": [0, 0, 75, 65, 0, 80, 85, 65, 0, 0],
    "Marketing / Creative Director": [75, 0, 80, 0, 90, 0, 0, 75, 0, 70],
    "Researcher / Scientist": [0, 0, 0, 90, 75, 0, 75, 0, 65, 65],
    "Doctor / Healthcare Professional": [0, 80, 70, 75, 0, 0, 85, 0, 85, 0],
    "Sales / Business Development": [90, 0, 85, 0, 0, 60, 0, 70, 80, 0],
    "Writer / Content Writer": [0, 65, 0, 0, 90, 0, 60, 60, 0, 70],
    "Lawyer / Business Analyst": [0, 0, 85, 85, 0, 60, 80, 0, 70, 0],
    "HR / People Leader": [85, 85, 80, 0, 0, 70, 60, 0, 0, 0],
    "Nurse / Caregiver": [60, 90, 70, 55, 0, 0, 80, 0, 80, 0],
    "Pharmacist": [0, 50, 65, 80, 0, 0, 90, 0, 0, 0],
    "Dentist": [0, 60, 65, 70, 0, 0, 85, 0, 70, 0],
    "Physiotherapist": [60, 80, 70, 60, 0, 0, 70, 0, 65, 0],
    "Mechanical Engineer": [0, 0, 0, 85, 70, 0, 75, 0, 0, 60],
    "Civil Engineer": [0, 0, 65, 80, 0, 60, 80, 0, 0, 65],
    "Electrical / Electronics Engineer": [0, 0, 0, 88, 65, 0, 75, 0, 0, 0],
    "Architect": [0, 0, 70, 70, 90, 0, 70, 0, 0, 85],
    "Interior Designer": [65, 60, 70, 0, 90, 0, 65, 70, 0, 0],
    "Graphic / UI-UX Designer": [0, 60, 65, 0, 92, 0, 65, 70, 0, 0],
    "Cybersecurity Analyst": [0, 0, 0, 90, 60, 0, 80, 70, 70, 0],
    "AI / Machine Learning Engineer": [0, 0, 0, 92, 80, 0, 75, 65, 0, 70],
    "Web / Mobile App Developer": [0, 0, 0, 80, 75, 0, 75, 70, 0, 0],
    "Game Developer": [0, 0, 60, 75, 90, 0, 70, 0, 0, 70],
    "Data Analyst": [0, 0, 70, 90, 0, 0, 75, 0, 0, 0],
    "Accountant / Auditor": [0, 0, 60, 80, 0, 0, 92, 0, 0, 0],
    "Banker / Financial Analyst": [0, 0, 70, 88, 0, 0, 80, 0, 70, 0],
    "Economist": [0, 0, 70, 90, 60, 0, 70, 0, 0, 80],
    "Stock Trader / Investor": [0, 0, 0, 85, 0, 0, 80, 75, 90, 0],
    "Insurance / Risk Advisor": [60, 0, 75, 75, 0, 0, 75, 0, 0, 0],
    "Journalist / Reporter": [70, 0, 90, 65, 70, 0, 0, 80, 70, 0],
    "Public Relations Officer": [85, 0, 90, 0, 70, 0, 0, 80, 0, 0],
    "Social Media Manager": [75, 0, 80, 0, 85, 0, 0, 85, 0, 0],
    "Content Creator / YouTuber": [70, 0, 85, 0, 90, 0, 70, 0, 70, 0],
    "Film Director / Producer": [0, 0, 80, 0, 92, 85, 0, 0, 70, 90],
    "Photographer / Videographer": [60, 0, 0, 0, 90, 0, 0, 70, 0, 60],
    "Musician / Music Producer": [0, 0, 0, 0, 92, 0, 75, 0, 70, 0],
    "Actor / TV Presenter": [80, 0, 88, 0, 85, 0, 0, 80, 75, 0],
    "Fashion Designer": [60, 0, 65, 0, 92, 0, 60, 0, 0, 80],
    "Chef / Restaurant Owner": [60, 0, 0, 0, 80, 70, 75, 80, 80, 0],
    "Event Planner": [85, 0, 80, 0, 70, 70, 85, 85, 0, 0],
    "Hotel / Tourism Manager": [85, 70, 80, 0, 0, 70, 70, 80, 0, 0],
    "Pilot / Air Traffic Controller": [0, 0, 75, 80, 0, 0, 92, 0, 90, 0],
    "Army / Police Officer": [0, 0, 0, 0, 0, 75, 90, 0, 92, 0],
    "Civil Servant / Administrator": [0, 0, 80, 70, 0, 75, 80, 0, 0, 0],
    "Judge / Legal Advisor": [0, 0, 80, 92, 0, 0, 85, 0, 0, 0],
    "Politician / Policy Maker": [85, 0, 90, 0, 0, 85, 0, 0, 85, 80],
    "NGO Worker / Social Worker": [75, 92, 75, 0, 0, 0, 0, 0, 85, 0],
    "School Principal / Education Manager": [75, 70, 85, 0, 0, 85, 85, 0, 0, 70],
    "University Professor / Lecturer": [0, 0, 85, 85, 0, 0, 75, 0, 0, 70],
    "Career / Life Coach": [85, 85, 90, 0, 0, 0, 0, 0, 0, 70],
    "Librarian / Archivist": [0, 0, 0, 70, 0, 0, 90, 0, 0, 0],
    "Translator / Linguist": [0, 0, 85, 70, 0, 0, 80, 0, 0, 0],
    "Agricultural Scientist / Farm Manager": [0, 0, 0, 75, 0, 70, 80, 70, 0, 65],
    "Environmental Scientist": [0, 0, 60, 85, 70, 0, 0, 0, 0, 85],
    "Supply Chain / Logistics Manager": [0, 0, 70, 80, 0, 70, 85, 80, 0, 0],
    "Real Estate Agent": [85, 0, 85, 0, 0, 0, 0, 75, 80, 0],
    "Product Manager": [60, 0, 85, 75, 70, 80, 0, 75, 0, 80],
    "Business Consultant": [0, 0, 88, 88, 0, 0, 0, 80, 70, 0],
    "Quality / Compliance Officer": [0, 0, 0, 75, 0, 0, 92, 0, 0, 0],
}

# Mini-missions for the roadmap: emoji, daily habit, weekly challenge, badge
MISSIONS = {
    "Social Intelligence": ("🤝", "Say hello and ask one question to someone new", "Join one club, group or event", "Connector"),
    "Empathy": ("💚", "Listen to one person for 5 minutes without interrupting", "Ask 3 people how they really feel", "Heart Reader"),
    "Communication": ("🎤", "Explain one idea in 3 sentences, out loud", "Give a 2-minute talk to friends", "Clear Voice"),
    "Analytical Thinking": ("🔍", "Solve one puzzle or write pros and cons", "Split one news story into facts vs opinions", "Sharp Mind"),
    "Creativity": ("🎨", "Write 5 wild ideas every morning", "Make something new and share it", "Idea Spark"),
    "Leadership": ("🧭", "Take charge of one small task", "Lead a team activity from start to finish", "Captain"),
    "Discipline": ("⏱️", "Follow one 20-minute routine at the same time daily", "Plan your top 3 tasks every Sunday", "Iron Habit"),
    "Adaptability": ("🌊", "Change one small daily routine on purpose", "Try one thing outside your comfort zone", "Flow Master"),
    "Resilience": ("🛡️", "Breathe slowly for 2 minutes when stressed", "After a setback, write what you learned", "Unbreakable"),
    "Vision": ("🔭", "Write one future goal each morning", "Break your biggest goal into 4 monthly steps", "Future Seer"),
}

# ==================================================
# HELPERS
# ==================================================
def dark_layout(fig, height=380, **kw):
    fig.update_layout(paper_bgcolor=BG, plot_bgcolor=BG, font_color="white", height=height,
                      margin=dict(l=10, r=20, t=50, b=10), **kw)
    return fig


def bar_html(label, pct, color, delay=0.0, right=None, badge=None):
    right = right if right is not None else f"{pct:.0f}%"
    b = f' <span class="badge {badge[1]}">{badge[0]}</span>' if badge else ""
    return (f'<div class="bar-row"><div class="bar-head"><span>{label}{b}</span><b>{right}</b></div>'
            f'<div class="bar-bg"><div class="bar-fill" style="--w:{pct:.0f}%;background:{color};'
            f'animation-delay:{delay:.2f}s"></div></div></div>')


def level(score):
    if score >= 80:
        return "Elite", "b-elite", LIGHT_GREEN
    if score >= 60:
        return "Average", "b-avg", "#d9a441"
    return "Needs Improvement", "b-low", "#d2555c"


def section_title(icon, title, sub=""):
    st.markdown(f'<div class="sec"><div class="sec-ico">{icon}</div><div><h2>{title}</h2>'
                f'<p>{sub}</p></div></div>', unsafe_allow_html=True)


def quality_rings(scores):
    """Dashboard of 10 progress rings - one ring per quality, colour shows the level."""
    names = list(scores.keys()); cols = 5
    fig = go.Figure()
    for i, name in enumerate(names):
        sc = float(scores[name]); col = level(sc)[2]
        row, c = divmod(i, cols)
        x0, x1 = c / cols + 0.012, (c + 1) / cols - 0.012
        y0, y1 = (0.54, 0.97) if row == 0 else (0.06, 0.49)
        fig.add_trace(go.Pie(values=[sc, 100 - sc], hole=0.74, sort=False, direction="clockwise", rotation=0,
                             marker=dict(colors=[col, "#3a3a3a"], line=dict(color=BG, width=2)), textinfo="none",
                             hovertemplate=f"<b>{name}</b><br>{sc:.0f}%<extra></extra>", showlegend=False,
                             domain=dict(x=[x0, x1], y=[y0, y1])))
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        fig.add_annotation(x=cx, y=cy, text=f"<b>{sc:.0f}%</b>", showarrow=False, font=dict(size=20, color=col), xref="paper", yref="paper", xanchor="center", yanchor="middle")
        fig.add_annotation(x=cx, y=y0 + 0.01, text=name, showarrow=False, font=dict(size=12, color="#e6e6e6"), xref="paper", yref="paper", xanchor="center", yanchor="top")
    return dark_layout(fig, 430)




def flag(code):
    return "".join(chr(0x1F1E6 + ord(ch) - 65) for ch in code.upper()) if code and len(code) == 2 and code.isalpha() else "🌍"


def pctile(score, arr):
    return float(np.interp(score, arr, np.arange(len(arr))))


def domain_scores(vals):
    """vals: dict item -> slider value 0-100.  Returns {E,S,A,C,O} on a 0-100 scale (reverse-keyed items flipped)."""
    out = {}
    for d in DOM:
        xs = []
        for i in range(1, 11):
            k = f"{PREFIX[d]}{i}"
            v = float(vals[k]); xs.append(v if SIGN[k] > 0 else 100 - v)
        out[d] = float(np.mean(xs))
    return out


def find_archetype(scores):
    cl = MODEL["clusters"]; mu, sd = np.array(cl["mu"]), np.array(cl["sd"])
    z = (np.array([scores[d] for d in DOM]) - mu) / sd
    cents = np.array([a["center_z"] for a in cl["archetypes"]]); dist = np.linalg.norm(cents - z, axis=1); o = np.argsort(dist)
    d1, d2 = dist[o[0]], dist[o[1]]
    conf = float(55 + 43 * np.clip((d2 - d1) / (d2 + d1 + 1e-9) * 2.2, 0, 1))
    return cl["archetypes"][o[0]], conf, cl["archetypes"][o[1]]


def reference(compare):
    """(label, {domain: percentile array}) for the world or the chosen country."""
    if compare and compare in MODEL["country"]:
        c = MODEL["country"][compare]; return c["name"], c["pct"]
    return "the world", {d: MODEL["norm"][d]["pct"] for d in DOM}


def analyse(name, vals, compare):
    sc = domain_scores(vals)
    arche, conf, second = find_archetype(sc)
    ref_label, ref_pct = reference(compare)
    world = {d: pctile(sc[d], MODEL["norm"][d]["pct"]) for d in DOM}
    local = {d: pctile(sc[d], ref_pct[d]) for d in DOM}
    comp = {**sc, **{k: float(vals[k]) for k in ALL_KEYS if k not in B5}}
    traits = {t: float(sum(comp[k] * w for k, w in parts) / sum(w for _, w in parts)) for t, parts in TRAIT_MAP.items()}
    cats = {CAT_LABEL[d]: sc[d] for d in DOM}
    scored = []
    for c, req in CAREERS.items():
        need = {t: q for t, q in zip(TRAIT_ORDER, req) if q > 0}
        gaps = [max(0, q - traits[t]) + 0.25 * max(0, traits[t] - q) for t, q in need.items()]
        why = sorted(need, key=lambda t: -(traits[t] - need[t]))[:2]
        scored.append((c, float(np.clip(100 - np.mean(gaps), 0, 100)), why))
    scored.sort(key=lambda x: -x[1])
    careers = {c: {"fit": f, "why": w} for c, f, w in scored[:3]}
    country = None
    if compare and compare in MODEL["country"]:
        c = MODEL["country"][compare]; idx = MODEL["clusters"]["archetypes"].index(arche)
        country = dict(code=compare, name=c["name"], n=c["n"], flag=flag(compare), share=(c.get("arch_share") or [None] * 9)[idx])
    return dict(name=name or "Explorer", scores=sc, world=world, local=local, ref=ref_label, country=country, arche=arche, second=second, confidence=conf,
                traits=traits, cats=cats, careers=careers, date=datetime.date.today().isoformat())


def build_report(r):
    low = sorted(r["traits"].items(), key=lambda x: x[1])[:3]
    a = r["arche"]
    L = ["=" * 58, "           INSIGHT360 – PERSONALITY REPORT", "=" * 58, f"Name : {r['name']}", f"Date : {r['date']}",
         f"Compared with : {r['country']['name']} ({r['country']['n']:,} people in the dataset)" if r.get("country") else "Compared with : the whole world", "",
         f"YOUR ARCHETYPE : {a['name']}  ({a['share'] * 100:.0f}% of people)", f"AI CONFIDENCE  : {r['confidence']:.0f}%", f"Summary        : {a['tagline']}",
         *([f"In {r['country']['name']} : {r['country']['share'] * 100:.0f}% share this archetype"] if r.get("country") and r["country"].get("share") is not None else []), "",
         "BIG FIVE SCORES (0-100)  and percentile vs the world / " + r["ref"]]
    L += [f"  {DNAME[d]:<22}{r['scores'][d]:5.0f}   world P{r['world'][d]:.0f}   {r['ref']} P{r['local'][d]:.0f}" for d in DOM]
    L += ["", "10 QUALITIES"] + [f"  {t:<22}{s:5.0f}%  [{level(s)[0]}]" for t, s in sorted(r["traits"].items(), key=lambda x: -x[1])]
    L += ["", "TOP 3 CAREER MATCHES"] + [f"  {i + 1}. {c:<38}{v['fit']:5.0f}%   (fits: {', '.join(v['why'])})" for i, (c, v) in enumerate(r["careers"].items())]
    L += ["", "YOUR 3 POWER-UP MISSIONS"]
    for t, sc in low:
        e, daily, weekly, badge = MISSIONS[t]
        L += [f"  * {t} ({sc:.0f}% -> goal {min(100, sc + 15):.0f}%)", f"      Daily  : {daily}", f"      Weekly : {weekly}", f"      Badge  : {badge}"]
    L += ["", "Note: self-assessment for reflection and learning – not a clinical or hiring tool.", "=" * 58]
    return "\n".join(L)


def predict_quick(vals):
    """vals: {item: slider 0-100} for the 10 Quick Insight questions -> {E,S,A,C,O} 0-100."""
    items = MODEL["quick"]["items"]; x = np.array([[1 + 4 * float(vals[k]) / 100 for k in items]])
    bundle = load_quick(); name = MODEL["quick"]["best"]
    try:
        y = bundle["model"].predict(x)[0]
    except Exception:
        lin = MODEL["quick"]["linear"]; y = np.array(lin["coef"]) @ x[0] + np.array(lin["intercept"]); name = "Ridge (fallback)"
    return {d: float(np.clip(v, 0, 100)) for d, v in zip(DOM, y)}, name

EXTRA_CSS = '''<style>
.letter{min-width:128px !important;padding:10px 14px !important;}
.letter span{font-size:.68rem !important;}
.letter small{display:block;font-size:.8rem;color:#52b788;margin-top:3px;font-weight:600;}
.arch{background:linear-gradient(160deg,#2d6a4f 0%,#262626 70%);border:1px solid #52b78866;border-radius:18px;padding:18px 20px;animation:fadeUp .8s ease both;}
.arch h3{font-family:'Playfair Display',Georgia,serif;font-size:1.7rem;margin:0 0 4px 0;color:#f6f1e7;}
.arch .share{color:#e9c46a;font-weight:600;font-size:.9rem;margin-bottom:8px;}
.arch p{margin:6px 0;color:#dfe9e3;font-size:.95rem;}
.chip{display:inline-block;background:#1f1f1f;border:1px solid #e9c46a;color:#e9c46a;border-radius:20px;padding:3px 16px;margin-top:10px;font-weight:600;font-size:.9rem;}
</style>
'''


# ==================================================
# SIDEBAR
# ==================================================
QUICK_ITEMS = MODEL["quick"]["items"]
with st.sidebar:
    st.header("👤 Profile")
    user_name = st.text_input("Your name (for the report)", placeholder="e.g. Hamza Ali", key="user_name")
    _opts = [""] + sorted(MODEL["country"], key=lambda c: MODEL["country"][c]["name"])
    compare = st.selectbox("Compare me with", _opts, key="compare",
                           format_func=lambda c: "🌍 The whole world" if c == "" else f"{MODEL['country'][c]['name']} ({MODEL['country'][c]['n']:,} people)")
    st.caption("Tip: answer honestly – how you ARE, not how you want to be.")

    def reset_all():
        # put every widget back to its default and drop old results -> ready for the next person
        for k in ALL_KEYS:
            st.session_state[k] = 50
        for k in QUICK_ITEMS:
            st.session_state["q_" + k] = 50
        st.session_state["user_name"] = ""
        st.session_state["compare"] = ""
        for k in ("result", "celebrate", "quick"):
            st.session_state.pop(k, None)

    def fill_demo():
        # a realistic sample profile so you can try the app in one click
        rng = np.random.RandomState(7); tgt = {"E": 86, "S": 36, "A": 88, "C": 50, "O": 93}
        for d in DOM:
            for i in range(1, 11):
                k = f"{PREFIX[d]}{i}"; t = tgt[d] if SIGN[k] > 0 else 100 - tgt[d]
                st.session_state[k] = int(np.clip(rng.normal(t, 14), 3, 97))
        for k in ALL_KEYS:
            if k not in B5:
                st.session_state[k] = int(np.clip(rng.normal(64, 24), 5, 97))
        for k in QUICK_ITEMS:
            st.session_state["q_" + k] = st.session_state[k]

    st.button("🎲 Fill demo answers", on_click=fill_demo, width="stretch")
    st.button("🔄 New person / Reset", on_click=reset_all, width="stretch")

st.markdown(EXTRA_CSS, unsafe_allow_html=True)
tab_assess, tab_quick = st.tabs(["🧭 Personality Assessment", "⚡ Quick Insight (ML)"])


def archetype_card(a, conf, second, scores, country=None):
    low_d = min(DOM, key=lambda d: scores[d])
    cline = (f'<p>{country["flag"]} <b>In {country["name"]}:</b> {country["share"] * 100:.0f}% of people share this archetype '
             f'<span style="color:#9fb0a6">({country["n"]:,} people in the dataset)</span></p>') if country and country.get("share") is not None else ""
    st.markdown(f'<div class="arch"><h3>{a["name"]}</h3><div class="share">{a["share"] * 100:.0f}% of all people share this archetype · confidence {conf:.0f}%</div>'
                f'{cline}<p>💪 {a["tagline"]}</p><p>✨ {a["second"]}</p><p>⚠️ <b>Watch-out:</b> {WATCH[low_d]}</p>'
                f'<p style="color:#9fb0a6">Also close to: {second["name"]}</p></div>', unsafe_allow_html=True)


def confidence_bullet(conf):
    fig = go.Figure(go.Indicator(mode="number+gauge", value=conf, number={"suffix": "%", "valueformat": ".0f", "font": {"size": 34}}, title={"text": "AI confidence", "font": {"size": 15}},
                                 gauge={"shape": "bullet", "axis": {"range": [0, 100]}, "bar": {"color": LIGHT_GREEN, "thickness": 0.65},
                                        "steps": [{"range": [0, 60], "color": "#4a3a2e"}, {"range": [60, 80], "color": "#3d4f3f"}, {"range": [80, 100], "color": "#2d6a4f"}],
                                        "threshold": {"line": {"color": "#e9c46a", "width": 3}, "value": 80}}))
    fig = dark_layout(fig, 150); fig.update_layout(margin=dict(l=120, r=30, t=30, b=20)); return fig


def domain_dumbbell(scores, pct, height=340):
    """You (coloured dot) versus the typical person (hollow dot) for each of the 5 domains."""
    fig = go.Figure(); names = [DNAME[d] for d in DOM]
    meds = [MODEL["norm"][d]["pct"][50] for d in DOM]; vals = [scores[d] for d in DOM]; cols = [LIGHT_GREEN if v >= m else TAN for v, m in zip(vals, meds)]
    for n, m, v, c in zip(names, meds, vals, cols):
        fig.add_trace(go.Scatter(x=[m, v], y=[n, n], mode="lines", line=dict(color=c, width=6), hoverinfo="skip", showlegend=False))
    fig.add_trace(go.Scatter(x=meds, y=names, mode="markers", name="typical person", marker=dict(size=15, color=BG, line=dict(color="#bdbdbd", width=2.5)), hovertemplate="typical: %{x:.0f}<extra></extra>"))
    fig.add_trace(go.Scatter(x=vals, y=names, mode="markers", name="you", marker=dict(size=21, color=cols, line=dict(color="white", width=2)), hovertemplate="you: %{x:.0f}<extra></extra>"))
    fig.add_trace(go.Scatter(x=[max(m, v) + 6 for m, v in zip(meds, vals)], y=names, mode="text", text=[f"<b>{v:.0f}</b>  ·  P{pct[d]:.0f}" for v, d in zip(vals, DOM)],
                             textposition="middle right", textfont=dict(color="white", size=13), showlegend=False, hoverinfo="skip"))
    fig.update_layout(xaxis=dict(range=[0, 125], title="Score (0-100)", showgrid=True, gridcolor="#3a3a3a"), yaxis=dict(autorange="reversed"), legend=dict(orientation="h", y=1.12))
    return dark_layout(fig, height)


def _curve(h):
    h = np.array(h, float); n = len(h); centers = (np.arange(n) + .5) * 100 / n
    ker = np.exp(-0.5 * (np.arange(-3, 4) / 1.1) ** 2); ker /= ker.sum()
    hs = np.convolve(np.pad(h, 3, mode="edge"), ker, mode="valid")
    xs = np.linspace(0, 100, 201); y = np.interp(xs, centers, hs, left=hs[0], right=hs[-1])
    return xs, np.convolve(np.pad(y, 6, mode="edge"), np.ones(13) / 13, mode="valid")


def bell_curves(r):
    """Where you stand on the population distribution of each domain (grey = everyone, green = people you outscore, gold line = you)."""
    from plotly.subplots import make_subplots
    fig = make_subplots(rows=2, cols=3, subplot_titles=[f"{DNAME[d]} · P{r['local'][d]:.0f}" for d in DOM] + [""], vertical_spacing=0.2, horizontal_spacing=0.05)
    ref_code = r["country"]["code"] if r.get("country") else None
    for i, d in enumerate(DOM):
        row, col = i // 3 + 1, i % 3 + 1
        hist = MODEL["country"][ref_code]["hist"][d] if ref_code else MODEL["norm"][d]["hist"]
        xs, y = _curve(hist); sc = r["scores"][d]; m = xs <= sc
        fig.add_trace(go.Scatter(x=xs, y=y, mode="lines", line=dict(color="#8d9a93", width=2), hoverinfo="skip", showlegend=False), row=row, col=col)
        fig.add_trace(go.Scatter(x=xs[m], y=y[m], mode="lines", fill="tozeroy", line=dict(width=0), fillcolor="rgba(82,183,136,.5)", hoverinfo="skip", showlegend=False), row=row, col=col)
        top = float(np.interp(sc, xs, y))
        fig.add_trace(go.Scatter(x=[sc, sc], y=[0, top * 1.12], mode="lines+markers", line=dict(color="#e9c46a", width=3), marker=dict(size=[0, 9], color="#e9c46a"),
                                 hovertemplate=f"you: {sc:.0f}<extra></extra>", showlegend=False), row=row, col=col)
    fig.update_xaxes(range=[0, 100], showgrid=False, tickvals=[0, 50, 100], tickfont=dict(size=10)); fig.update_yaxes(showticklabels=False, showgrid=False, zeroline=False)
    fig.update_xaxes(visible=False, row=2, col=3); fig.update_yaxes(visible=False, row=2, col=3)
    fig.update_annotations(font_size=13)
    who = f"people in {r['country']['name']}" if r.get("country") else "all people"
    fig.add_annotation(x=0.86, y=0.2, xref="paper", yref="paper", showarrow=False, align="left", font=dict(size=12, color="#dcdcdc"),
                       text=f"<b>How to read</b><br>⬜ grey curve = {who}<br>🟩 green = people you outscore<br>🟨 gold line = you")
    return dark_layout(fig, 470)


GROUPS = {"People": ["Social Intelligence", "Empathy", "Communication", "Leadership"], "Mind": ["Analytical Thinking", "Creativity", "Vision"],
          "Drive": ["Discipline", "Adaptability", "Resilience"]}


def quality_sunburst(traits):
    ids, labels, parents, values, colors = [], [], [], [], []
    for g, ts in GROUPS.items():
        ids.append(g); labels.append(f"<b>{g}</b>"); parents.append(""); values.append(sum(traits[t] for t in ts)); colors.append(sum(traits[t] for t in ts) / len(ts))
        for t in ts:
            ids.append(t); labels.append(f"{t}<br><b>{traits[t]:.0f}%</b>"); parents.append(g); values.append(traits[t]); colors.append(traits[t])
    fig = go.Figure(go.Sunburst(ids=ids, labels=labels, parents=parents, values=values, branchvalues="total",
                                marker=dict(colors=colors, colorscale=[[0, "#d2555c"], [0.45, "#d9a441"], [1, "#52b788"]], cmin=30, cmax=95, line=dict(color=BG, width=3)),
                                insidetextorientation="radial", hovertemplate="%{label}<extra></extra>", textfont=dict(color="#1f1f1f", size=13)))
    return dark_layout(fig, 540)


def strength_lollipop(traits):
    items = sorted(traits.items(), key=lambda x: x[1]); names = [t for t, _ in items]; vals = [v for _, v in items]
    fig = go.Figure()
    for x0, x1, c in [(0, 60, "rgba(210,85,92,.12)"), (60, 80, "rgba(217,164,65,.12)"), (80, 100, "rgba(82,183,136,.16)")]:
        fig.add_vrect(x0=x0, x1=x1, fillcolor=c, line_width=0)
    for t, v in items:
        fig.add_trace(go.Scatter(x=[0, v], y=[t, t], mode="lines", line=dict(color=level(v)[2], width=4), hoverinfo="skip", showlegend=False))
    fig.add_trace(go.Scatter(x=vals, y=names, mode="markers+text", marker=dict(size=20, color=[level(v)[2] for v in vals], line=dict(color="white", width=2)),
                             text=[f"<b>{v:.0f}%</b>" for v in vals], textposition="middle right", textfont=dict(color="white", size=12), showlegend=False,
                             hovertemplate="%{y}: %{x:.0f}%<extra></extra>"))
    for x, t in [(30, "Needs Improvement"), (70, "Average"), (90, "Elite")]:
        fig.add_annotation(x=x, y=1.06, yref="paper", text=t, showarrow=False, font=dict(size=11, color="#cfcfcf"))
    fig.update_layout(xaxis=dict(range=[0, 112], showgrid=False, title="Score (%)"), yaxis=dict(showgrid=False))
    return dark_layout(fig, 430)


def two_cols(qs, prefix=""):
    """5 questions on the left, 5 on the right."""
    cl, cr = st.columns(2, gap="medium")
    for col, part in zip((cl, cr), (qs[:5], qs[5:])):
        with col:
            for key, label in part:
                st.slider(label, 0, 100, 50, step=1, key=prefix + key)


# ==================================================
# TAB 1 – ASSESSMENT
# ==================================================
with tab_assess:
    cat_tabs = st.tabs(list(QUESTIONS.keys()))
    for ct, (cat, qs) in zip(cat_tabs, QUESTIONS.items()):
        with ct:
            st.caption("0 = Disagree   ·   50 = Neutral   ·   100 = Agree")
            two_cols(qs)

    st.write("")
    go_btn = st.button("🚀 GENERATE MY PERSONALITY PROFILE", type="primary", width="stretch")

    if go_btn:
        box = st.empty(); prog = st.progress(0)
        steps = ["🔍 Scoring your 5 personality domains…", "🌍 Comparing you with 600,000 people…", "🧩 Finding your archetype…",
                 "💼 Matching 62 careers…", "🎯 Building your growth missions…"]
        for i, s in enumerate(steps):
            box.info(s)
            for p in range(i * 20, (i + 1) * 20 + 1, 5):
                prog.progress(min(p, 100)); time.sleep(0.05)
        box.empty(); prog.empty()
        st.session_state["result"] = analyse(user_name, {k: st.session_state[k] for k in ALL_KEYS}, compare)
        st.session_state["celebrate"] = True

    r = st.session_state.get("result")
    if r:
        if st.session_state.pop("celebrate", False) and r["confidence"] >= 70:
            st.balloons()
        a = r["arche"]
        st.markdown("---")

        # ---------- HERO ----------
        tiles = ""
        for i, d in enumerate(["O", "C", "E", "A", "S"]):
            s = r["scores"][d]; lvl = "High" if s >= 60 else "Low" if s < 40 else "Balanced"
            tiles += (f'<div class="letter" style="animation-delay:{i * 0.25:.2f}s"><b>{d}</b><span>{DNAME[d].replace("Emotional ", "")}</span>'
                      f'<small>{lvl} · {s:.0f}</small></div>')
        st.markdown(f"""
        <div class="hero">
          <div style="color:#bdbdbd">{r['name']}, your personality archetype is</div>
          <div class="letters">{tiles}</div>
          <div class="archetype">{a['name']}</div>
          <div class="tagline">“{a['tagline']}”</div>
          <div class="chip">{(r['country']['flag'] + ' Compared with ' + r['country']['name']) if r.get('country') else '🌍 Compared with the whole world'}</div>
        </div>""", unsafe_allow_html=True)

        # ---------- KPI CARDS ----------
        section_title("📌", "Your Key Scores", f"Your Big Five scores · arrows show percentile points above or below the typical person in {r['ref']}")
        k = st.columns(6)
        k[0].metric("🎯 AI Confidence", f"{r['confidence']:.0f}%")
        for col, d in zip(k[1:], DOM):
            col.metric(DNAME[d].replace("Emotional ", "").replace("Conscientiousness", "Conscient."), f"{r['scores'][d]:.0f}", delta=f"{r['local'][d] - 50:+.0f} pts")

        c1, c2 = st.columns([1, 1.3])
        with c1:
            st.plotly_chart(confidence_bullet(r["confidence"]), width="stretch")
            st.caption("How clearly your scores match one archetype (self-assessment, not a clinical measure).")
            archetype_card(a, r["confidence"], r["second"], r["scores"], r.get("country"))
        with c2:
            st.markdown("##### ⚖️ You versus the typical person")
            st.plotly_chart(domain_dumbbell(r["scores"], r["local"]), width="stretch")
            st.caption(f"P = percentile among {r['ref']}. P70 means you score higher than 70% of people.")

        # ---------- COMPARISON ----------
        section_title("🌍", "How You Compare", f"Where you stand among {N_PEOPLE}+ people" + ("" if not r.get("country") else f" – curves show people in {r['country']['name']} {r['country']['flag']}"))
        st.plotly_chart(bell_curves(r), width="stretch")

        # ---------- PERSONALITY PROFILE ----------
        section_title("🎯", "Your Personality Profile", "Your 10 qualities in three groups – bigger, greener wedges are your stronger qualities")
        st.plotly_chart(quality_sunburst(r["traits"]), width="stretch")
        st.caption("🟢 Elite (80%+)    🟡 Average (60–79%)    🔴 Needs Improvement (below 60%)")

        # ---------- STRENGTH METER ----------
        section_title("🏅", "Strength Meter", "Elite, Average or Needs Improvement for every quality")
        st.plotly_chart(strength_lollipop(r["traits"]), width="stretch")

        # ---------- TOP 3 CAREERS ----------
        section_title("💼", "Your Top 3 Careers", "Picked from 62 careers – the ones that fit your quality profile best")
        medals = ["🥇", "🥈", "🥉"]
        cc = st.columns(3)
        for i, (cname, v) in enumerate(r["careers"].items()):
            cc[i].markdown(
                f'<div class="job" style="animation-delay:{i * .25}s"><div class="job-medal">{medals[i]}</div>'
                f'<div class="job-name">{cname}</div><div class="pct">{v["fit"]:.0f}%</div><small>match</small>'
                f'<div class="job-why">Why it fits: <b>{v["why"][0]}</b> &amp; <b>{v["why"][1]}</b></div></div>', unsafe_allow_html=True)

        # ---------- POWER-UP MISSIONS ----------
        best = max(r["traits"].items(), key=lambda x: x[1])
        section_title("🚀", "Your 3 Power-Up Missions", "Small daily steps for your 3 weakest qualities – about 15 minutes a day")
        st.markdown(f'<div class="super">⭐ Your superpower is <b>{best[0]}</b> ({best[1]:.0f}%). Use it to power every mission below.</div>', unsafe_allow_html=True)
        mc = st.columns(3)
        for i, (t, sc) in enumerate(sorted(r["traits"].items(), key=lambda x: x[1])[:3]):
            emo, daily, weekly, badge = MISSIONS[t]; goal = min(100, sc + 15)
            mc[i].markdown(
                f'<div class="mission" style="animation-delay:{i * .25}s"><div class="m-emoji">{emo}</div><div class="m-title">{t}</div>'
                f'<div class="m-bar"><div class="m-now" style="--w:{sc:.0f}%"></div><div class="m-goal" style="left:{goal:.0f}%"></div></div>'
                f'<div class="m-score">{sc:.0f}% <span>→ goal {goal:.0f}%</span></div>'
                f'<div class="m-line">🔥 <b>Daily:</b> {daily}</div><div class="m-line">🏆 <b>Weekly:</b> {weekly}</div>'
                f'<div class="m-badge">🎖️ Unlock the “{badge}” badge</div></div>', unsafe_allow_html=True)
        st.caption("After 30 days, retake the test and see how far your bars moved.")

        # ---------- DOWNLOAD ----------
        section_title("📄", "Take It With You", "Download your report or your scores")
        d1, d2 = st.columns(2)
        d1.download_button("📄 Download Personality Report", build_report(r), file_name=f"Insight360_Report_{r['name']}.txt", mime="text/plain", width="stretch")
        csv = pd.DataFrame({"Quality": list(r["traits"]), "Score": [round(v, 1) for v in r["traits"].values()]}).to_csv(index=False)
        d2.download_button("📊 Download Scores (CSV)", csv, file_name=f"Insight360_Scores_{r['name']}.csv", mime="text/csv", width="stretch")

# ==================================================
# TAB 2 – QUICK INSIGHT (ML)
# ==================================================
with tab_quick:
    tbl = pd.DataFrame(MODEL["quick"]["table"]); best_row = tbl[tbl.model == MODEL["quick"]["best"]].iloc[0]
    section_title("⚡", "Quick Insight", f"Answer only 10 questions – a machine learning model predicts all 5 scores (R² {best_row.R2:.2f})")
    st.caption("0 = Disagree   ·   50 = Neutral   ·   100 = Agree")
    two_cols([(k, B5[k]) for k in QUICK_ITEMS], prefix="q_")
    st.write("")
    if st.button("🔮 PREDICT MY PROFILE", type="primary", width="stretch", key="quick_btn"):
        with st.spinner("The model is reading your answers…"):
            time.sleep(0.7)
            sc, mname = predict_quick({k: st.session_state["q_" + k] for k in QUICK_ITEMS})
            ar, cf, sec = find_archetype(sc)
            st.session_state["quick"] = dict(scores=sc, model=mname, arche=ar, conf=cf, second=sec,
                                             pct={d: pctile(sc[d], reference(compare)[1][d]) for d in DOM}, ref=reference(compare)[0])
    q = st.session_state.get("quick")
    if q:
        st.markdown(f'<div class="hero"><div style="color:#bdbdbd">The model predicts your archetype is</div><div class="archetype" style="font-size:2.2rem;color:#52b788">{q["arche"]["name"]}</div>'
                    f'<div class="tagline">“{q["arche"]["tagline"]}”</div></div>', unsafe_allow_html=True)
        c1, c2 = st.columns([1, 1.25])
        with c1:
            archetype_card(q["arche"], q["conf"], q["second"], q["scores"])
        with c2:
            st.plotly_chart(domain_dumbbell(q["scores"], q["pct"], 300), width="stretch")
        full = st.session_state.get("result")
        if full:
            gap = np.mean([abs(q["scores"][d] - full["scores"][d]) for d in DOM])
            st.info(f"Compared with your full 50-question result, the quick prediction is off by {gap:.0f} points on average.")
        st.caption(f"Model used: {q['model']} · trained on {MODEL['n_clean']:,} clean answers.")
    with st.expander("📊 How good is the model? (4 models compared)"):
        st.dataframe(tbl.rename(columns={"model": "Model", "R2": "R² (higher is better)", "MAE_points": "Average error (points)", "seconds": "Training seconds"}), hide_index=True)
        st.caption(f"Predicting 5 scores from 10 of the 50 questions on {MODEL['n_clean']:,} responses (25% held out for testing).")

# ==================================================
# HOW TO USE
# ==================================================
st.markdown("---")

with st.expander("📖 How To Use Insight360"):
    st.subheader("Step 1")
    st.write("Type your name in the sidebar and (optionally) choose a country to compare with.")
    st.subheader("Step 2")
    st.write("Answer the statements in all 8 categories. Slide towards 100 if it describes you, towards 0 if it does not:")
    st.markdown("""
    - 🎉 Extraversion · 🌊 Emotions · 🤝 Agreeableness · 📋 Conscientiousness · 💡 Openness
    - 🚀 Leadership · 🛠️ Work Style · 🎯 Growth & Goals
    """)
    st.subheader("Step 3")
    st.write("Click **🚀 GENERATE MY PERSONALITY PROFILE**")
    st.subheader("Step 4")
    st.write("View your results:")
    st.markdown("""
    - 🧩 Your archetype and AI confidence
    - 🌍 How you compare with 600,000+ people
    - 🎯 Personality profile rings + strength meter
    - 💼 Your top 3 careers (from 62)
    - 🚀 3 power-up missions
    """)
    st.subheader("Step 5")
    st.write("Download your report, or press **🔄 New person / Reset** for the next person.")
    st.subheader("Short on time?")
    st.write("Open **⚡ Quick Insight (ML)** and answer just 10 questions – the model predicts the rest.")
    st.subheader("Score Guide")
    st.table(pd.DataFrame({"Score": ["0-20", "21-40", "41-60", "61-80", "81-100"], "Meaning": ["Very Low", "Low", "Average", "High", "Very High"]}))
    st.subheader("Required Libraries")
    st.code("streamlit\npandas\nnumpy\nplotly\nscikit-learn\njoblib", language="text")
    st.subheader("Run Application")
    st.code("streamlit run app.py", language="bash")

st.caption("Insight360 · for self-reflection and learning – not a clinical, hiring or diagnostic tool.")
