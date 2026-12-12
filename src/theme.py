"""Shared visual theme for the main page and Streamlit dialog portals."""
import streamlit as st


def apply_theme():
    st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

:root {
  --ink: #262B55;
  --pink: #FADCFE;
  --aqua: #C7F3F6;
  --cream: #FEFDF9;
  --sky: #A4C6E9;
  --peri: #838BCC;
  --lavender: #B8AEE3;
  --primary: #5A63B8;
  --gradient: linear-gradient(115deg, var(--primary), #7D6FD6);
  --line: 1px solid #dfdef2;
  --shadow: 0 10px 32px #262b5510, 0 2px 5px #262b5506;
  --font-ui: 'Plus Jakarta Sans', sans-serif;
}
[data-testid="stAppViewContainer"] {
  background: radial-gradient(ellipse at 8% 0%, #c7f3f6aa, transparent 48%),
              radial-gradient(ellipse at 96% 14%, #fadcfeaa, transparent 48%), var(--cream);
}
[data-testid="stHeader"] {background: transparent}
[data-testid="stMainBlockContainer"] {
  max-width: 62rem;
  padding: 4.5rem 2rem 2rem;
}
[data-testid="stMainBlockContainer"]:has(.brand) {
  margin: 4.5rem auto 2rem;
  width: min(94%, 60rem);
  padding: clamp(1rem, 4vw, 2.5rem);
  background: #ffffffed;
  border: var(--line);
  border-radius: 16px;
  box-shadow: var(--shadow);
}
[data-testid="stMainBlockContainer"]:has(.brand):has([data-testid="stTextInput"], [data-testid="stCameraInput"]) {
  max-width: 42rem;
}
body, [data-testid="stApp"], [role="dialog"], :is(h1,h2,h3,h4,p,label,input,textarea,button) {
  font-family: var(--font-ui);
}
:is([data-testid="stMain"], [role="dialog"]) :is(h2,h3) {
  color: var(--ink);
  font-weight: 800;
  letter-spacing: -.035em;
  padding-block: .35rem;
}
[data-testid="stMain"] h2 {font-size: clamp(1.35rem, 3vw, 1.75rem)}
[data-testid="stMain"] h3 {font-size: 1.15rem}
.hero {text-align: center; margin: .75rem auto 1.25rem}
.hero h1, .brand {
  display: flex;
  justify-content: center;
  align-items: center;
  gap: .3em;
  padding: 0;
  font-size: clamp(2.65rem, 7vw, 4.6rem);
  font-weight: 800;
  line-height: 1.2;
  letter-spacing: -.06em;
  background: var(--gradient);
  background-clip: text;
  color: transparent;
}
.brand {font-size: 2rem; justify-content: flex-start}
.brand-mark {
  display: grid;
  place-items: center;
  width: 1em;
  height: 1em;
  border-radius: 30%;
  background: var(--gradient);
  box-shadow: 0 5px 14px #5a63b834;
}
.brand-mark::before {
  content: "";
  width: .48em;
  height: .26em;
  border: solid var(--aqua);
  border-width: 0 0 .095em .095em;
  transform: translateY(-.05em) rotate(-45deg);
}
.hero p {font-size: clamp(1rem, 2vw, 1.2rem); margin: .8rem 0 0; font-weight: 600}
[data-testid="stVerticalBlock"][data-border="true"], .subject, [data-testid="stMetric"] {
  background: white;
  border: var(--line);
  box-shadow: var(--shadow);
  border-radius: 16px;
  padding: 1.25rem;
}
[data-testid="stColumn"]:has(.role-copy) {
  --tint: var(--aqua);
  background: linear-gradient(160deg, color-mix(in srgb, var(--tint) 55%, white), white 65%);
  border-radius: 16px;
  border: var(--line);
  box-shadow: var(--shadow);
  padding: .6rem;
}
[data-testid="stColumn"]:has(.role-copy):last-child {--tint: var(--pink)}
[data-testid="stColumn"]:has(.role-copy) [data-testid="stVerticalBlock"] {
  border: none;
  background: transparent;
  box-shadow: none;
}
[data-testid="stColumn"]:has(.role-copy) [data-testid="stElementContainer"]:has([data-testid="stImage"]) {
  margin-inline: auto;
}
[data-testid="stColumn"]:has(.role-copy) img {height: 130px; object-fit: contain}
.role-copy {text-align: center; font-size: .94rem; margin: 0; min-height: 3em}
.features, .credit, .stats {display: flex; align-items: center; justify-content: center; flex-wrap: wrap; gap: .65rem}
.features {margin-top: 1rem; gap: 1.5rem; font-size: .9rem; font-weight: 700}
.features span::before {content: "✓"; margin-right: .5rem; background: var(--aqua); padding: .12rem .36rem; border-radius: 50%}
.features span:nth-child(2)::before {background: var(--pink)}
.features span:last-child::before {background: var(--sky)}
.credit {margin-top: 1.5rem}
.credit p {font-size: .82rem; margin: 0}
.credit img {max-height: 22px}
.subject {border-left: 5px solid var(--peri); overflow-wrap: anywhere}
.subject p {margin: .5rem 0}
.stats {justify-content: flex-start}
.subject span, .stat {background: #f3f1fb; padding: .25rem .65rem; border-radius: 10px; font-size: .9rem}
.subject span {background: var(--aqua); font-weight: 700}

[data-testid="stButton"] button, [data-testid="stDownloadButton"] button {
  border-radius: 12px;
  padding: .65rem 1rem;
  min-height: 2.9rem;
  color: var(--ink);
  border: 1px solid var(--peri);
  background: white;
  transition: transform .18s, box-shadow .18s, background-color .18s;
}
[data-testid="stButton"] button p {font-weight: 700}
[data-testid="stButton"] button[kind="tertiary"] {background: transparent; border-color: transparent}
[data-testid="stButton"] button:not(:disabled):hover {
  transform: translateY(-2px);
  box-shadow: var(--shadow);
  background-color: var(--aqua);
  color: var(--ink);
}
[data-testid="stButton"] button[kind="primary"], [data-testid="stButton"] button[kind="primary"]:hover,
[role="tab"][aria-selected="true"] {
  color: white;
  background: linear-gradient(#262b551a, #262b551a), var(--gradient);
  border-color: transparent;
  box-shadow: 0 5px 12px #5a63b82b;
}
[data-testid="stButton"] button:disabled {opacity: .6}
[role="tablist"], [data-testid="stHorizontalBlock"]:has([data-testid="stBaseButton-tertiary"]):has([data-testid="stBaseButton-primary"]) {
  border-radius: 24px;
  background: #f3f1fb;
  padding: .35rem;
}
[role="tab"], [data-testid="stHorizontalBlock"]:has([data-testid="stBaseButton-tertiary"]) [data-testid="stButton"] button {
  border-radius: 999px;
  padding-inline: .8rem;
}
[data-baseweb="tab-highlight"] {display: none}
[data-baseweb="input"], [data-baseweb="select"] > div, [data-baseweb="textarea"] {
  border: 1px solid var(--sky);
  border-radius: 12px;
  background: var(--cream);
}
:is([data-baseweb="input"], [data-baseweb="select"], [data-baseweb="textarea"]):focus-within,
button:focus-visible {outline: 2px solid var(--primary); outline-offset: 2px; box-shadow: 0 0 0 5px #b8aee350}
[role="dialog"] {border: 1px solid var(--lavender); border-radius: 16px; background: var(--cream); box-shadow: 0 24px 80px #262b5538}
[data-testid="stAlert"] [role="alert"] {border-radius: 12px; color: var(--ink)}
:is([data-testid="stAlertContentSuccess"], [data-testid="stAlertContentInfo"]) {color: var(--ink)}
[role="alert"]:has([data-testid="stAlertContentSuccess"], [data-testid="stAlertContentInfo"]) {background: #c7f3f680}
[data-testid="stDataFrame"], [data-testid="stDataEditor"] {border: var(--line); border-radius: 12px; overflow: hidden}
[data-testid="stCameraInput"], [data-testid="stFileUploaderDropzone"], [data-testid="stAudioInput"] {
  border: 2px dashed var(--lavender);
  border-radius: 16px;
  padding: 1rem;
  background: #f3f1fb;
}
[data-testid="stFileUploaderDropzone"]:hover {background: var(--aqua)}
@media (max-width: 640px) {
  [data-testid="stMainBlockContainer"] {padding: 3.8rem 1rem 1rem}
  .features {gap: .8rem; flex-direction: column; align-items: flex-start; width: fit-content; margin-inline: auto}
  .brand {justify-content: center}
  .role-copy {min-height: 0}
  [data-testid="stColumn"]:has(.role-copy) img {height: 96px}
}
@media (prefers-reduced-motion: reduce) {
  [data-testid="stButton"] button:not(:disabled):hover {transform: none; transition: none}
}
</style>
""", unsafe_allow_html=True)
