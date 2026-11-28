"""Khaan Journey Streamlit app - Khan profiles with pictures and maps."""

import streamlit as st
import folium
from streamlit_folium import st_folium

# Khan data with bilingual support (English and Mongolian)
KHANS = [
    {
        "id": "chinggis",
        "name_en": "Chinggis Khan",
        "name_mn": "Чингис хаан",
        "title_en": "Genghis Khan",
        "title_mn": "Чингис хаан",
        "reign_en": "1206–1227",
        "reign_mn": "1206–1227",
        "summary_en": "Founder of the Mongol Empire, united the Mongol tribes and conquered vast territories across Eurasia.",
        "summary_mn": "Монгол帝国-г төрööчлөгдсөн эзэмшил, Монгол үедүүдийг ахлах ёсны орчин үеийн үндэслэл.",
        "image": "https://example.com/images/chinggis.jpg",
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
        "name_en": "Ögedei Khan",
        "name_mn": "Үгэдэй хаан",
        "title_en": "Great Khan",
        "title_mn": "Үгийн хаан",
        "reign_en": "1229–1241",
        "reign_mn": "1229–1241",
        "summary_en": "Second Khagan of the Mongol Empire, expanded the empire to its greatest extent, implemented legal and administrative reforms.",
        "summary_mn": "Үгийн хаан. Монголын эз bair хаанад эзрагдсан, эзэнд нь хамгийн үлziiг цуглуулан тулгаарlah арилгагдloo.",
        "image": "https://example.com/images/ogedei.jpg",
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
        "summary_en": "Third Khagan of the Mongol Empire, known for his military campaigns and attempts to maintain unity",
        "summary_mn": "Үгийн хаан. Монголын эз bair орчин үеийн ихэнх цөхлөгдэегүй, эзэрсийн цөхлөгтэй",
        "image": "https://example.com/images/guygul.jpg",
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
        "summary_en": "Fourth Khagan of the Mongol Empire, oversaw the final campaigns against Song China and continued expansion",
        "summary_mn": "Үгийн хаан. Монголын эз bair хаанад эзэгдэж, Ю남 Сывээд нь цөхлөгт оршин.",
        "image": "https://example.com/images/mongke.jpg",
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
        "summary_en": "Founder of the Yuan Dynasty in China, completed the conquest of Song China, established capital at Khanbaliq (Beijing)",
        "summary_mn": "Yuan Орчин үнэн орчин үнэлийг тогтволлоо, Ю남 Сывгийн цөхлөгт итгэжлээ, Khanbaliq (Beijing) хотын цагаашлаа",
        "image": "https://example.com/images/khubilai.jpg",
        "places": [
            {"name_en": "Khanbaliq (Beijing)", "name_mn": "Ханбалик (Beijing)", "desc_en": "Capital of the Yuan Dynasty", "desc_mn": "Yuan Empire-ийн хот", "latitude": 39.92, "longitude": 116.41},
            {"name_en": "Shangdu (Xanadu)", "name_mn": "Шандуу (Xanadu)", "desc_en": "Summer capital, pleasure dome", "desc_mn": "Цагаан эхэдрийн цэглээ, Clearmiin palace", "latitude": 40.98, "longitude": 109.47},
        ],
        "major_decisions": [
            {"en": "Established the Yuan Dynasty in 1271", "mn": "1271 оны Yuan Орчин үнэн тогтлоо"},
            {"en": "Completed conquest of Song China in 1279", "mn": "1279 оны Ю남 Сывгий цөхлөгт итгэжлээ"},
            {"en": "Moved capital to Khanbaliq (Beijing)", "mn": "Khanbaliq (Beijing) хотын цагаашлаа"},
        ],
    },
]

# Map configuration
MAP_TILES = "https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
MAP_ATTRIBUTION = "&copy; <a href=\"https://www.openstreetmap.org/\">OpenStreetMap</a> contributors"

# Streamlit page config
st.set_page_config(page_title="Khaan Journey - Mongol Empire", page_icon="🐺", layout="wide")

# Custom CSS for mobile responsiveness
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
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("🐺 Khaan Journey - Mongol Empire")
st.caption("Explore the profiles, images, and territories of the Great Khans of Mongolia")

st.sidebar.header("Select a Khan")
khan_options = [f"{k['name_en']} ({k['reign_en']})" for k in KHANS]
selected_idx = st.sidebar.selectbox("Choose a Khan", range(len(KHANS)), format_func=lambda i: khan_options[i])
khan = KHANS[selected_idx]

st.header(f"{khan['name_en']} - {khan['title_en']}")
if khan.get("image") and not khan["image"].startswith("https://example.com/"):
    st.image(khan["image"], caption=khan["name_en"], use_container_width=True)
else:
    st.caption("A sourced portrait has not been supplied for this profile yet.")

col1, col2 = st.columns(2)
with col1:
    st.subheader("Reign")
    st.write(khan["reign_en"])
with col2:
    st.subheader("Summary")
    st.write(khan["summary_en"])

with st.expander("Монгол хэлний хавсралт"):
    st.write(khan["summary_mn"])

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
st_folium(
    m,
    use_container_width=True,
    height=500,
    returned_objects=[],
    key=f"khan_map_{khan['id']}",
)

st.subheader("Major Decisions")
for i, d in enumerate(khan["major_decisions"]):
    cols = st.columns([0.8, 4.2])
    with cols[0]:
        st.write(f"**{i+1}**")
    with cols[1]:
        st.write(d["en"])

with st.expander("Монгол хэв маяг"):
    for i, d in enumerate(khan["major_decisions"]):
        st.write(f"{i+1}. {d['mn']}")

with st.expander("Full Profile Details"):
    st.write(f"**Title:** {khan['title_en']}")
    st.write(f"**Reign Period:** {khan['reign_en']}")
    st.write(f"**Summary:** {khan['summary_en']}")
    st.write(f"**Image:** {khan['image']}")
    st.write(f"**Key Places:** {len(khan['places'])}")
    st.write(f"**Major Decisions:** {len(khan['major_decisions'])}")

st.subheader("Khan Lineage")
st.caption("Relationship between the five core Khans")
lineage = [
    ("Chinggis Khan", "1206–1227", "Ögedei Khan"),
    ("Ögedei Khan", "1229–1241", "Güyük Khan"),
    ("Güyük Khan", "1246–1248", "Möngke Khan"),
    ("Möngke Khan", "1251–1259", "Kublai Khan"),
    ("Kublai Khan", "1260–1294", "Emperor Yuan Wuzong"),
]
for name, reign, successor in lineage:
    if successor:
        st.write(f"{name} ({reign}) → {successor}")
    else:
        st.write(f"{name} ({reign}) → Empire's final era")

st.caption("All five Khans ruled consecutively, expanding the Mongol Empire to its greatest extent across Eurasia.")
st.caption("Project remains fully self-contained - no external APIs or data collectors required.")
