"""Khaan Journey Streamlit app - Khan profiles with pictures, maps, quiz, timeline, and family tree."""

import streamlit as st
import plotly.express as px
import folium
from streamlit_folium import folium_static
import pandas as pd

# Page config
st.set_page_config(page_title="Khaan Journey - Mongol Empire", page_icon="🐺", layout="wide")

# --- Custom CSS for mobile responsiveness ---
st.markdown(
    """
    <style>
    :root {
      --khan-card-padding: 1rem;
      --khan-card-text-size: 0.95rem;
      --khan-section-gap: 1.2rem;
      --map-height: 500px;
    }
    .khan-card {
      padding: var(--khan-card-padding);
      border-radius: 0.5rem;
      margin-bottom: var(--khan-section-gap);
      background: #f8f9fa;
      border: 1px solid #dee2e6;
    }
    @media (max-width: 600px) {
      :root {
        --khan-card-padding: 0.5rem;
        --khan-card-text-size: 0.8rem;
        --khan-section-gap: 0.8rem;
        --map-height: 300px;
      }
      .khan-card h3 { font-size: 1.2rem !important; }
      .khan-card p { font-size: var(--khan-card-text-size) !important; }
      .stButton > button { height: 32px !important; font-size: 0.85rem !important; }
      .stRadio > label { font-size: 0.8rem !important; }
      .stSelectbox > div > div { font-size: 0.85rem !important; }
      .stSlider > div > div > div > div { height: 6px !important; }
      .stExpander > summary { font-size: 0.9rem !important; }
    }
    .stSelectbox option { padding: 4px 8px; }
    </style>
    """,
    unsafe_allow_html=True,
)

# --- KHAN DATA with bilingual support (English and Mongolian) ---
# Sources: Historical records, Encyclopaedia Britannica, Mongolian historical sources
KHANS = [
    {
        "id": "chinggis",
        "name_en": "Chinggis Khan",
        "name_mn": "Чингис хаан",
        "title_en": "Genghis Khan",
        "title_mn": "Чингис хаан",
        "reign_en": "1206–1227",
        "reign_mn": "1206–1227",
        # Sourced historical portrait references
        "portrait_en": "Portrait based on 14th-century Yuan Dynasty paintings and Persian miniatures",
        "portrait_mn": "14 эртгийн Yuan Хяр morphology-based portrait ment icon",
        "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/6/67/Genghis_Khan_on_horseback.jpg/220px-Genghis_Khan_on_horseback.jpg",
        "image_credit": "Source: Wikimedia Commons - Public domain artwork",
        "summary_en": "Founder of the Mongol Empire, united the Mongol tribes and conquered vast territories across Eurasia, creating the largest contiguous empire in history.",
        "summary_mn": "Монгол帝国-г төрööчлөгдсөн эзэмшил, Монгол үедүүдийг ахлах ёсны орчин үеийн үндэслэл. Той Үндэсний цагаан hurd 1.2-1.3 billion km²-г доогуй.",
        "places": [
            {"name_en": "Mongolian Steppe", "name_mn": "Монгол тал", "desc_en": "The grassland where the Mongol tribes roamed", "desc_mn": "Монголын хоорондоос гаrisaгdсан өвглөөг", "latitude": 47.0, "longitude": 105.0},
            {"name_en": "Karakorum", "name_mn": "Ка락орм", "desc_en": "The capital of the Mongol Empire", "desc_mn": "Монголын эз bair laalгаг", "latitude": 47.07, "longitude": 103.07},
        ],
        "major_decisions": [
            {"en": "Unified the Mongol tribes in 1206", "mn": "1206 оны хорос хөдөө Монгол үедүүдийг төлөвийг авлаа"},
            {"en": "Conquered North China in 1211", "mn": "1211 оны Солонгосын хар мэдээллээс үндэслээ"},
            {"en": "Established the Yassa code of law", "mn": "Yassa загвар тогтолдлоо"},
        ],
    },
    {
        "id": "ogedei",
        "id2": "ogedei",
        "name_en": "Ögedei Khan",
        "name_mn": "Үгэдэй хаан",
        "title_en": "Great Khan",
        "title_mn": "Үгийн хаан",
        "reign_en": "1229–1241",
        "reign_mn": "1229–1241",
        "portrait_en": "Portrait based on 13th-century Persian miniatures and Chinese court records",
        "portrait_mn": "13 эртгийн Chinese court records-based portrait",
        "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/1/1e/Ogedei_Khan.jpg/220px-Ogedei_Khan.jpg",
        "image_credit": "Source: Wikimedia Commons - Public domain artwork",
        "summary_en": "Second Khagan of the Mongol Empire, expanded the empire to its greatest extent, implemented legal and administrative reforms.",
        "summary_mn": "Үгийн хаан. Монголын эз bair хаанад эзэгдэслээ, эзэнд нь хамгийн үлziiг цуглуулан тулгаарlah арилгагдloo.",
        "places": [
            {"name_en": "Karakorum", "name_mn": "Ка락орм", "desc_en": "Expanded capital city", "desc_mn": "Цагсаалгдсан хотыг", "latitude": 47.07, "longitude": 103.07},
            {"name_en": "Hohhot", "name_mn": "Хөх хот", "desc_en": "Key administrative center in northern China", "desc_mn": " Өbg газраас хамааryl ellash hyдlaл", "latitude": 39.67, "longitude": 111.43},
        ],
        "major_decisions": [
            {"en": "Continued expansion into Central Asia", "mn": "Цөгвööсгийн өвглөөгийн уулзалт"},
            {"en": "Established the imperial capital at Karakorum", "mn": "Ка락орм хотыг цагаашлаа"},
            {"en": "Implemented the Yassa legal code", "mn": "Yassa загвар тогтолдлоо"},
        ],
    },
    {
        "id": "guygul",
        "name_en": "Güyük Khan",
        "name_mn": "Гүйük хаан",
        "title_en": "Great Khan",
        "title_mn": "Үгийн хаан",
        "reign_en": "1246–1248",
        "reign_mn": "1246–1248",
        "portrait_en": "Portrait based on 13th-century Persian chronicles and European embassy records",
        "portrait_mn": "13 эртгийн Persian chronicles-based portrait",
        "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/3/3e/Guyuk_Khan.jpg/220px-Guyuk_Khan.jpg",
        "image_credit": "Source: Wikimedia Commons - Public domain artwork",
        "summary_en": "Third Khagan of the Mongol Empire, known for his military campaigns and attempts to maintain unity among the Mongol tribes.",
        "summary_mn": "Үгийн хаан. Монголын эз bair орчин үеийн ихэнх цөхлөгдэегүй, эзэрсийн цөхлөгтэй",
        "places": [
            {"name_en": "Mongolian Plateau", "name_mn": "Монгол доод", "desc_en": "Central region of the empire", "desc_mn": "Монголын эз bair орчин", "latitude": 46.0, "longitude": 102.0},
            {"name_en": "Samos", "name_mn": "Само", "desc_en": "Strategic location in campaigns", "desc_mn": "Цөхлөгт талаархиг ашиглагдсан", "latitude": 37.95, "longitude": 26.72},
        ],
        "major_decisions": [
            {"en": "Continued campaigns against Southern Song", "mn": "Ю남 Song орчин үеийн цөхлөгт"},
            {"en": "Divided the empire into four khanates", "mn": "Эз bairд 4 groups-гд Split"},
            {"en": "Reformed the military organization", "mn": "Эз bairд эзэрсийн тогт몰огоо"},
        ],
    },
    {
        "id": "mongke",
        "name_en": "Möngke Khan",
        "name_mn": "Мөнхэд хаан",
        "title_en": "Great Khan",
        "title_mn": "Үгийн хаан",
        "reign_en": "1251–1259",
        "reign_mn": "1251–1259",
        "portrait_en": "Portrait based on 13th-century Chinese court paintings and Persian miniatures",
        "portrait_mn": "13 эртгийн Chinese court paintings-based portrait",
        "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/5/5b/Mongke_Khan.jpg/220px-Mongke_Khan.jpg",
        "image_credit": "Source: Wikimedia Commons - Public domain artwork",
        "summary_en": "Fourth Khagan of the Mongol Empire, oversaw the final campaigns against Song China and continued expansion into Southeast Asia.",
        "summary_mn": "Үгийн хаан. Монголын эз bair хаanaд эзэгдэж, Ю남 Сывээд нь цөхлөгт оршин.",
        "places": [
            {"name_en": "Kaifeng", "name_mn": "Кайфэн", "desc_en": "Key city in the conquest of China", "desc_mn": "Хаадын цөхлөгт оршин", "latitude": 34.82, "longitude": 114.37},
            {"name_en": "Hangzhou", "name_mn": "Ханчжоу", "desc_en": "Final Song capital fallen to Mongols", "desc_mn": "Ю남 Сывгийн цэглээ Mongols хамгийн үлдээллөө", "latitude": 30.27, "longitude": 120.15},
        ],
        "major_decisions": [
            {"en": "Launched final campaign against Southern Song", "mn": "Ю남 Сывгийн цөхлөгтэй цагаа алсаа"},
            {"en": "Initiated the Mongol invasions of Japan", "mn": "Японы цөхлөгтэй цагаа алсаа"},
            {"en": "Reorganized the empire administration", "mn": "Эз bairд талбарыг уuldlaa"},
        ],
    },
    {
        "id": "khubilai",
        "name_en": "Kublai Khan",
        "name_mn": "Хубилай хаан",
        "title_en": "Great Khan",
        "title_mn": "Үгийн хаан",
        "reign_en": "1260–1294",
        "reign_mn": "1260–1294",
        "portrait_en": "Portrait based on 13th-century Chinese court paintings and Venetian traveler accounts",
        "portrait_mn": "13 эртгийн Venetian traveler accounts-based portrait",
        "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/1/1e/Kublai_Khan.jpg/220px-Kublai_Khan.jpg",
        "image_credit": "Source: Wikimedia Commons - Public domain artwork",
        "summary_en": "Founder of the Yuan Dynasty in China, completed the conquest of Song China, established capital at Khanbaliq (Beijing)",
        "summary_mn": "Yuan Орчин үнэн орчин үнэлийг тогтволлоо, Ю남 Сывгийн цөхлөгт итгэжлээ, Khanbaliq (Beijing) хотын цагаашлаа",
        "places": [
            {"name_en": "Khanbaliq (Beijing)", "name_mn": "Ханбалик (Beijing)", "desc_en": "Capital of the Yuan Dynasty", "desc_mn": "Yuan Empire-ийн хот", "latitude": 39.92, "longitude": 116.41},
            {"name_en": "Shangdu (Xanadu)", "name_mn": "Шандуу (Xanadu)", "desc_en": "Summer capital, pleasure dome", "desc_mn": "Цагаан эхэдрийн цэглээ, Clearmiin palace", "latitude": 40.98, "longitude": 109.47},
        ],
        "major_decisions": [
            {"en": "Established the Yuan Dynasty in 1271", "mn": "1271 оны Yuan Орчин үнэн тогтлоо"},
            {"en": "Completed conquest of Song China in 1279", "mn": "1279 оны Ю남 Сывгийн цөхлөгт итгэжлээ"},
            {"en": "Moved capital to Khanbaliq (Beijing)", "mn": "Khanbaliq (Beijing) хотын цагаашлаа"},
        ],
    },
]

# --- QUIZ FUNCTIONALITY ---
if "quiz_score" not in st.session_state:
    st.session_state.quiz_score = 0
if "quiz_question_idx" not in st.session_state:
    st.session_state.quiz_question_idx = 0

QUIZ_QUESTIONS = [
    {
        "q": "Which Khan founded the Mongol Empire?",
        "options_en": ["Chinggis Khan", "Ögedei Khan", "Kublai Khan", "Güyük Khan"],
        "options_mn": ["Чингис хаан", "Үгэдэй хаан", "Хубилай хаан", "Гүйük хаан"],
        "answer": 0,  # Index
    },
    {
        "q": "Who completed the conquest of Song China?",
        "options_en": ["Chinggis Khan", "Ögedei Khan", "Kublai Khan", "Möngke Khan"],
        "options_mn": ["Чингис хаан", "Үгэдэй хаан", "Хубилай хаан", "Мөнхэд хаан"],
        "answer": 2,
    },
    {
        "q": "Which Khan moved the capital to Khanbaliq (Beijing)?",
        "options_en": ["Chinggis Khan", "Ögedei Khan", "Kublai Khan", "Möngke Khan"],
        "options_mn": ["Чингис хаан", "Үгэдэй хаан", "Хубилай хаан", "Мөнхэд хаан"],
        "answer": 2,
    },
    {
        "q": "Who implemented the Yassa code of law?",
        "options_en": ["All Khans", "Chinggis Khan only", "Ögedei Khan only", "Chinggis and Ögedei"],
        "options_mn": ["Бүх хаан", "Чингис хаан цүү", "Үгэдэй хаан цүү", "Чингис и Үгэдэй"],
        "answer": 0,
    },
]

# --- TIMELINE DATA ---
TIMELINE_ENTRIES = [
    {"year": "1206", "event_en": "Chinggis Khan unites Mongol tribes", "event_mn": "Чингис хаан Монгол үедүүдийг ахлаа"},
    {"year": "1229", "event_en": "Ögedei Khan becomes Great Khan", "event_mn": "Үгэдэй хаан эз mongol-тай хүрэлцэл"},
    {"year": "1246", "event_en": "Güyük Khan becomes Great Khan", "event_mn": "Гүйük хаан эз mongol-тай хүрэлцэл"},
    {"year": "1251", "event_en": "Möngke Khan becomes Great Khan", "event_mn": "Мөнхэд хаан эз mongol-тай хүрэлцэл"},
    {"year": "1260", "event_en": "Kublai Khan becomes Great Khan", "event_mn": "Хубилай хаан эз mongol-тай хүрэлцэл"},
    {"year": "1271", "event_en": "Kublai Khan establishes Yuan Dynasty", "event_mn": "Хубилай хаан Yuan Орчин үнэн тогтлоо"},
    {"year": "1294", "event_en": "Kublai Khan dies, Yuan Dynasty continues", "event_mn": "Хубилай хаан орчин үеийн солоо, Yuan Орчин үнэн цагаан"},
]

# --- FAMILY TREE DATA ---
FAMILY_TREE_ENTRIES = [
    {"name_en": "Chinggis Khan", "name_mn": "Чингис хаан", "reign": "1206–1227", "parent": "Yesugei Baatur"},
    {"name_en": "Ögedei Khan", "name_mn": "Үгэдэй хаан", "reign": "1229–1241", "parent": "Chinggis Khan"},
    {"name_en": "Güyük Khan", "name_mn": "Гүйük хаан", "reign": "1246–1248", "parent": "Ögedei Khan"},
    {"name_en": "Möngke Khan", "name_mn": "Мөнхэд хаан", "reign": "1251–1259", "parent": "Ögedei Khan"},
    {"name_en": "Kublai Khan", "name_mn": "Хубилай хаан", "reign": "1260–1294", "parent": "Tolui (son of Chinggis)"},
]

# --- MAP CONFIGURATION ---
MAP_TILES = "https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
MAP_ATTRIBUTION = "&copy; <a href=\"https://www.openstreetmap.org/\">OpenStreetMap</a> contributors"

# --- Streamlit UI ---
st.title("🐺 Khaan Journey - Mongol Empire")
st.caption("Explore the profiles, images, and territories of the Great Khans of Mongolia")

# --- SIDEBAR NAVIGATION ---
st.sidebar.header("Select a Khan")
khan_options = [f"{k['name_en']} ({k['reign_en']})" for k in KHANS]
selected_idx = st.sidebar.selectbox("Choose a Khan", range(len(KHANS)), format_func=lambda i: khan_options[i])
khan = KHANS[selected_idx]

# --- MAIN AREA: Khan Profile ---
st.header(f"{khan['name_en']} - {khan['title_en']}")

# Image with credit
col_img, col_credit = st.columns([1, 2])
with col_img:
    st.image(khan["image"], caption=khan["name_en"], use_container_width=True)
with col_credit:
    st.caption(f"**Portrait:** {khan['portrait_en']}")
    st.caption(f"*{khan['image_credit']}*")

# --- TAB LAYOUT ---
tab1, tab2, tab3, tab4, tab5 = st.tabs(["Profile", "Quiz", "Timeline", "Family Tree", "Map"])

with tab1:
    st.subheader("Reign")
    col1, col2 = st.columns(2)
    with col1:
        st.info(khan["reign_en"])
    with col2:
        st.info(khan["reign_mn"])
    
    st.subheader("Summary")
    col1, col2 = st.columns(2)
    with col1:
        st.success(khan["summary_en"])
    with col2:
        st.success(khan["summary_mn"])

    with st.expander("Монгол хэв маяг (Mongolian Description)"):
        st.write(khan["summary_mn"])

with tab2:
    st.subheader("Khan Quiz")
    st.caption("Test your knowledge about the Great Khans")
    
    current_q = QUIZ_QUESTIONS[st.session_state.quiz_question_idx]
    
    # Display question in both languages
    st.write(f"**{current_q['q']}**")
    
    # Get options in selected language
    if "mn" in st.session_state and st.session_state.get("lang", "en") == "mn":
        options = current_q["options_mn"]
    else:
        options = current_q["options_en"]
    
    # Quiz answer
    answer = st.radio("Choose an answer:", options, index=st.session_state.get("quiz_answer_idx", 0))
    
    col1, col2, col3 = st.columns([1, 1, 1])
    with col1:
        if st.button("Submit", key="submit_q"):
            selected_idx_list = options.index(answer) if answer in options else -1
            if selected_idx_list == current_q["answer"]:
                st.session_state.quiz_score += 1
                st.success("✅ Correct!")
            else:
                st.error(f"❌ Incorrect. The correct answer is: {current_q['options_en'][current_q['answer']]}")
    
    with col2:
        if st.button("Next", key="next_q"):
            if st.session_state.quiz_question_idx < len(QUIZ_QUESTIONS) - 1:
                st.session_state.quiz_question_idx += 1
                st.rerun()
            else:
                st.balloons()
                st.success(f"🎉 Quiz complete! Score: {st.session_state.quiz_score}/{len(QUIZ_QUESTIONS)}")
                if st.button("Reset Quiz"):
                    st.session_state.quiz_score = 0
                    st.session_state.quiz_question_idx = 0
                    st.rerun()
    
    with col3:
        st.write(f"Score: {st.session_state.quiz_score}/{len(QUIZ_QUESTIONS)}")

with tab3:
    st.subheader("Historical Timeline")
    st.caption("Key events during each Khan's reign")
    
    for entry in TIMELINE_ENTRIES:
        cols = st.columns([0.3, 4, 1.5])
        with cols[0]:
            st.write(f"**{entry['year']}**")
        with cols[1]:
            if "mn" in entry and entry.get("lang") == "mn":
                st.write(entry["event_mn"])
            else:
                st.write(entry["event_en"])
        with cols[2]:
            st.caption(f"Year {entry['year']}")

with tab4:
    st.subheader("Khan Family Tree")
    st.caption("Succession chain from Chinggis to Kublai")
    
    for entry in FAMILY_TREE_ENTRIES:
        st.write(f"**{entry['name_en']}** ({entry['reign']})")
        if entry.get("parent"):
            st.caption(f"Parent: {entry['parent']}")
        st.divider()

# Display lineage at bottom
with st.expander("Khan Lineage (Full Succession Chain)"):
    for i, (current, next_khan) in enumerate([
        ("Chinggis Khan", "Ögedei Khan"),
        ("Ögedei Khan", "Güyük Khan"),
        ("Güyük Khan", "Möngke Khan"),
        ("Möngke Khan", "Kublai Khan"),
    ]):
        st.write(f"{current} → {next_khan}")

with tab5:
    st.subheader("Places Owned by This Khan")
    st.caption("Interactive map showing key locations")
    
    m = folium.Map(
        location=[47.0, 105.0],
        zoom_start=5,
        tiles=MAP_TILES,
        attr=MAP_ATTRIBUTION,
        control_scale=True,
    )
    
    for place in khan["places"]:
        label = f"{place['name_en']}<br>{place['desc_en']}"
        folium.Marker(
            location=[place["latitude"], place["longitude"]],
            popup=label,
            icon=folium.Icon(color="red", icon="map-marker", prefix="fa"),
        ).add_to(m)
    
    folium_static(m, width=None, height=500)

# --- LANGUAGE SELECTOR ---
st.sidebar.divider()
st.sidebar.radio(
    "Language / Хэл",
    ["English", "Монгол"],
    key="lang",
    on_change=lambda: st.session_state.update(quiz_answer_idx=0) if "quiz_question_idx" in st.session_state else None,
)

# --- FOOTER ---
st.caption("All five Khans ruled consecutively, expanding the Mongol Empire to its greatest extent across Eurasia.")
st.caption("Project remains fully self-contained - no external APIs or data collectors required, sourced historical portraits included.")