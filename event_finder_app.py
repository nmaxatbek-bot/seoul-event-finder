# ============================================================
#  Seoul Event Finder  (version with a user interface)
#
#  How to run (VS Code terminal, with your .venv active):
#     pip install streamlit streamlit-folium folium
#     streamlit run event_finder_app.py
#  The app opens in your browser. Stop it with Ctrl + C in the terminal.
#  (Don't use the VS Code "Run" button for this file. Use the command above.)
#
#  NOTE: all events are SAMPLE (made-up) data for the class project.
#  Venue coordinates are approximate.
# ============================================================

from datetime import date, datetime

import folium
import streamlit as st
from streamlit_folium import st_folium

# ---- Settings ----------------------------------------------
CITY_NAME = "Seoul"
CITY_CENTER = [37.5665, 126.9780]

# "Today" decides whether a registration deadline has passed.
# For a demo you can fix it, e.g. TODAY = date(2026, 12, 1)
TODAY = date.today()

THEMES = ["music", "exhibition", "festival", "sports", "food", "education", "market"]

# Must be the first Streamlit command in the file
st.set_page_config(page_title=f"{CITY_NAME} Event Finder", layout="wide")

# ---- 1. Sample event data ----------------------------------
# registration: "none"     -> anyone can just come
#               "required" -> sign up before reg_deadline; spots_left places remain
SAMPLE_EVENTS = [
    {"name": "Winter Lights Festival", "organizer_type": "government",
     "host": "City cultural office", "theme": "festival",
     "start": "2026-12-12", "end": "2027-01-04", "price": 0,
     "capacity": 5000, "spots_left": 5000, "registration": "none", "reg_deadline": "",
     "place": "Gwanghwamun Square", "lat": 37.5720, "lon": 126.9769},
    {"name": "Hangang Winter Fun Run (5 km)", "organizer_type": "government",
     "host": "District sports center", "theme": "sports",
     "start": "2026-12-19", "end": "2026-12-19", "price": 10000,
     "capacity": 800, "spots_left": 120, "registration": "required", "reg_deadline": "2026-12-15",
     "place": "Yeouido Hangang Park", "lat": 37.5284, "lon": 126.9327},
    {"name": "Free Jazz Night", "organizer_type": "private",
     "host": "Hongdae Live Club", "theme": "music",
     "start": "2026-12-05", "end": "2026-12-05", "price": 0,
     "capacity": 150, "spots_left": 150, "registration": "none", "reg_deadline": "",
     "place": "Hongdae", "lat": 37.5563, "lon": 126.9236},
    {"name": "Indie Band Showcase", "organizer_type": "private",
     "host": "Mapo Music Collective", "theme": "music",
     "start": "2026-12-20", "end": "2026-12-20", "price": 35000,
     "capacity": 300, "spots_left": 8, "registration": "required", "reg_deadline": "2026-12-18",
     "place": "Hongdae", "lat": 37.5550, "lon": 126.9220},
    {"name": "Media Art Exhibition", "organizer_type": "private",
     "host": "Design Studio Seoul", "theme": "exhibition",
     "start": "2026-12-01", "end": "2027-02-28", "price": 15000,
     "capacity": 400, "spots_left": 400, "registration": "none", "reg_deadline": "",
     "place": "Dongdaemun Design Plaza (DDP)", "lat": 37.5665, "lon": 127.0092},
    {"name": "Korean History Special Exhibit", "organizer_type": "government",
     "host": "Public museum", "theme": "exhibition",
     "start": "2026-11-20", "end": "2027-03-01", "price": 0,
     "capacity": 1000, "spots_left": 1000, "registration": "none", "reg_deadline": "",
     "place": "National Museum of Korea area", "lat": 37.5239, "lon": 126.9803},
    {"name": "Seongsu Pop-up Flea Market", "organizer_type": "private",
     "host": "Seongsu Makers", "theme": "market",
     "start": "2026-12-12", "end": "2026-12-13", "price": 0,
     "capacity": 2000, "spots_left": 2000, "registration": "none", "reg_deadline": "",
     "place": "Seongsu-dong", "lat": 37.5445, "lon": 127.0560},
    {"name": "Christmas Market", "organizer_type": "government",
     "host": "City tourism office", "theme": "market",
     "start": "2026-12-18", "end": "2026-12-25", "price": 0,
     "capacity": 3000, "spots_left": 3000, "registration": "none", "reg_deadline": "",
     "place": "Seoul Plaza", "lat": 37.5663, "lon": 126.9779},
    {"name": "Kimchi Making Class", "organizer_type": "government",
     "host": "District community center", "theme": "food",
     "start": "2026-12-10", "end": "2026-12-10", "price": 5000,
     "capacity": 30, "spots_left": 0, "registration": "required", "reg_deadline": "2026-12-08",
     "place": "Bukchon", "lat": 37.5826, "lon": 126.9836},
    {"name": "Street Food Night", "organizer_type": "private",
     "host": "Itaewon Food Club", "theme": "food",
     "start": "2026-12-04", "end": "2026-12-06", "price": 20000,
     "capacity": 500, "spots_left": 500, "registration": "none", "reg_deadline": "",
     "place": "Itaewon", "lat": 37.5345, "lon": 126.9946},
    {"name": "Coding Bootcamp Day for Beginners", "organizer_type": "government",
     "host": "City youth center", "theme": "education",
     "start": "2026-12-13", "end": "2026-12-13", "price": 0,
     "capacity": 60, "spots_left": 25, "registration": "required", "reg_deadline": "2026-12-09",
     "place": "Seoul Forest area", "lat": 37.5444, "lon": 127.0374},
    {"name": "Startup Career Fair", "organizer_type": "private",
     "host": "Startup Network Korea", "theme": "education",
     "start": "2026-12-03", "end": "2026-12-03", "price": 0,
     "capacity": 1500, "spots_left": 300, "registration": "required", "reg_deadline": "2026-11-20",
     "place": "COEX", "lat": 37.5116, "lon": 127.0595},
    {"name": "K-pop Dance Workshop", "organizer_type": "private",
     "host": "Gangnam Dance Studio", "theme": "music",
     "start": "2026-12-12", "end": "2026-12-12", "price": 45000,
     "capacity": 40, "spots_left": 12, "registration": "required", "reg_deadline": "2026-12-11",
     "place": "Gangnam", "lat": 37.4979, "lon": 127.0276},
    {"name": "Ice Skating Open Days", "organizer_type": "government",
     "host": "City sports office", "theme": "sports",
     "start": "2026-12-15", "end": "2027-02-10", "price": 1000,
     "capacity": 600, "spots_left": 600, "registration": "none", "reg_deadline": "",
     "place": "Seoul Plaza rink", "lat": 37.5658, "lon": 126.9785},
    {"name": "Olympic Park Light Walk", "organizer_type": "government",
     "host": "Park management office", "theme": "festival",
     "start": "2026-12-01", "end": "2026-12-31", "price": 0,
     "capacity": 4000, "spots_left": 4000, "registration": "none", "reg_deadline": "",
     "place": "Olympic Park", "lat": 37.5206, "lon": 127.1214},
    {"name": "Classical Year-End Concert", "organizer_type": "private",
     "host": "Seoul Chamber Players", "theme": "music",
     "start": "2026-12-28", "end": "2026-12-28", "price": 60000,
     "capacity": 1000, "spots_left": 210, "registration": "required", "reg_deadline": "2026-12-27",
     "place": "Gwanghwamun area concert hall", "lat": 37.5725, "lon": 126.9757},
    {"name": "Riverside Food Truck Fair", "organizer_type": "government",
     "host": "Hangang park office", "theme": "food",
     "start": "2026-12-19", "end": "2026-12-20", "price": 0,
     "capacity": 3000, "spots_left": 3000, "registration": "none", "reg_deadline": "",
     "place": "Ttukseom Hangang Park", "lat": 37.5294, "lon": 127.0699},
    {"name": "Photography Walk at Namsan", "organizer_type": "private",
     "host": "Seoul Photo Club", "theme": "education",
     "start": "2026-12-06", "end": "2026-12-06", "price": 12000,
     "capacity": 20, "spots_left": 6, "registration": "required", "reg_deadline": "2026-12-04",
     "place": "Namsan", "lat": 37.5512, "lon": 126.9882},

    # ---- more sample events ----
    {"name": "Cheonggyecheon Lantern Walk", "organizer_type": "government",
     "host": "City tourism office", "theme": "festival",
     "start": "2026-11-20", "end": "2026-12-21", "price": 0,
     "capacity": 5000, "spots_left": 5000, "registration": "none", "reg_deadline": "",
     "place": "Cheonggye Plaza", "lat": 37.5693, "lon": 126.9784},
    {"name": "Palace Night Opening", "organizer_type": "government",
     "host": "Heritage office", "theme": "festival",
     "start": "2026-11-25", "end": "2026-12-10", "price": 3000,
     "capacity": 1000, "spots_left": 200, "registration": "required", "reg_deadline": "2026-12-08",
     "place": "Gyeongbokgung Palace", "lat": 37.5796, "lon": 126.9770},
    {"name": "Traditional Craft Fair", "organizer_type": "private",
     "host": "Insadong Artisans Group", "theme": "market",
     "start": "2026-11-27", "end": "2026-11-29", "price": 0,
     "capacity": 2000, "spots_left": 2000, "registration": "none", "reg_deadline": "",
     "place": "Insadong", "lat": 37.5740, "lon": 126.9850},
    {"name": "Winter Shopping Festival", "organizer_type": "private",
     "host": "Myeongdong Merchants", "theme": "market",
     "start": "2026-11-28", "end": "2026-12-31", "price": 0,
     "capacity": 10000, "spots_left": 10000, "registration": "none", "reg_deadline": "",
     "place": "Myeongdong", "lat": 37.5636, "lon": 126.9850},
    {"name": "Modern Painting Exhibition", "organizer_type": "government",
     "host": "City art museum", "theme": "exhibition",
     "start": "2026-11-10", "end": "2027-01-31", "price": 0,
     "capacity": 800, "spots_left": 800, "registration": "none", "reg_deadline": "",
     "place": "Seoul Museum of Art area", "lat": 37.5641, "lon": 126.9738},
    {"name": "Musical Week", "organizer_type": "private",
     "host": "Daehangno Theater Company", "theme": "music",
     "start": "2026-11-26", "end": "2026-12-06", "price": 40000,
     "capacity": 300, "spots_left": 45, "registration": "required", "reg_deadline": "2026-12-05",
     "place": "Daehangno (Hyehwa)", "lat": 37.5822, "lon": 127.0019},
    {"name": "Christmas Village", "organizer_type": "private",
     "host": "Jamsil Shopping Mall", "theme": "festival",
     "start": "2026-11-27", "end": "2026-12-31", "price": 0,
     "capacity": 8000, "spots_left": 8000, "registration": "none", "reg_deadline": "",
     "place": "Lotte World Tower area", "lat": 37.5126, "lon": 127.1025},
    {"name": "Lake Morning Running Club", "organizer_type": "private",
     "host": "Songpa Runners", "theme": "sports",
     "start": "2026-11-29", "end": "2026-11-29", "price": 0,
     "capacity": 50, "spots_left": 18, "registration": "required", "reg_deadline": "2026-11-28",
     "place": "Seokchon Lake", "lat": 37.5093, "lon": 127.1040},
    {"name": "3x3 Basketball Tournament", "organizer_type": "government",
     "host": "City sports office", "theme": "sports",
     "start": "2026-12-05", "end": "2026-12-05", "price": 0,
     "capacity": 96, "spots_left": 24, "registration": "required", "reg_deadline": "2026-11-25",
     "place": "Jamsil Sports Complex", "lat": 37.5153, "lon": 127.0728},
    {"name": "Market Food Tour", "organizer_type": "private",
     "host": "Seoul Food Walks", "theme": "food",
     "start": "2026-11-26", "end": "2027-01-31", "price": 25000,
     "capacity": 20, "spots_left": 20, "registration": "none", "reg_deadline": "",
     "place": "Gwangjang Market", "lat": 37.5700, "lon": 126.9996},
    {"name": "Seafood Cooking Class", "organizer_type": "private",
     "host": "Fish Market Kitchen", "theme": "food",
     "start": "2026-12-07", "end": "2026-12-07", "price": 55000,
     "capacity": 16, "spots_left": 4, "registration": "required", "reg_deadline": "2026-12-05",
     "place": "Noryangjin Fish Market", "lat": 37.5133, "lon": 126.9408},
    {"name": "Book Street Fair", "organizer_type": "private",
     "host": "Yeonnam Book Club", "theme": "market",
     "start": "2026-12-05", "end": "2026-12-06", "price": 0,
     "capacity": 1500, "spots_left": 1500, "registration": "none", "reg_deadline": "",
     "place": "Gyeongui Line Forest Park (Yeonnam-dong)", "lat": 37.5600, "lon": 126.9230},
    {"name": "Busking Festival", "organizer_type": "private",
     "host": "Sinchon Street Music", "theme": "music",
     "start": "2026-11-28", "end": "2026-11-29", "price": 0,
     "capacity": 1000, "spots_left": 1000, "registration": "none", "reg_deadline": "",
     "place": "Sinchon", "lat": 37.5598, "lon": 126.9425},
    {"name": "Winter Orchestra Concert", "organizer_type": "private",
     "host": "Seoul Symphony Friends", "theme": "music",
     "start": "2026-12-21", "end": "2026-12-21", "price": 80000,
     "capacity": 2500, "spots_left": 400, "registration": "required", "reg_deadline": "2026-12-20",
     "place": "Seoul Arts Center", "lat": 37.4786, "lon": 127.0115},
    {"name": "Island Live Stage", "organizer_type": "government",
     "host": "City culture foundation", "theme": "music",
     "start": "2026-11-27", "end": "2026-12-27", "price": 0,
     "capacity": 500, "spots_left": 500, "registration": "none", "reg_deadline": "",
     "place": "Nodeul Island", "lat": 37.5175, "lon": 126.9590},
    {"name": "Children's Winter Festival", "organizer_type": "government",
     "host": "Park management office", "theme": "festival",
     "start": "2026-12-20", "end": "2027-02-15", "price": 0,
     "capacity": 6000, "spots_left": 6000, "registration": "none", "reg_deadline": "",
     "place": "Children's Grand Park", "lat": 37.5480, "lon": 127.0745},
    {"name": "Night Cycling by the River", "organizer_type": "government",
     "host": "Hangang park office", "theme": "sports",
     "start": "2026-12-12", "end": "2026-12-12", "price": 0,
     "capacity": 300, "spots_left": 90, "registration": "required", "reg_deadline": "2026-12-10",
     "place": "Banpo Hangang Park", "lat": 37.5100, "lon": 126.9960},
    {"name": "Winter Garden Exhibition", "organizer_type": "government",
     "host": "City botanic park", "theme": "exhibition",
     "start": "2026-11-01", "end": "2027-02-28", "price": 5000,
     "capacity": 1500, "spots_left": 1500, "registration": "none", "reg_deadline": "",
     "place": "Seoul Botanic Park", "lat": 37.5694, "lon": 126.8350},
    {"name": "Riverside Picnic Market", "organizer_type": "private",
     "host": "Mangwon Weekend Market", "theme": "market",
     "start": "2026-11-28", "end": "2026-11-28", "price": 0,
     "capacity": 1200, "spots_left": 1200, "registration": "none", "reg_deadline": "",
     "place": "Mangwon Hangang Park", "lat": 37.5550, "lon": 126.8950},
    {"name": "Young Designers Pop-up", "organizer_type": "private",
     "host": "Garosu Design Lab", "theme": "exhibition",
     "start": "2026-11-26", "end": "2026-12-13", "price": 0,
     "capacity": 300, "spots_left": 300, "registration": "none", "reg_deadline": "",
     "place": "Garosu-gil", "lat": 37.5206, "lon": 127.0230},
    {"name": "Free Korean Class for Foreigners", "organizer_type": "government",
     "host": "Global center", "theme": "education",
     "start": "2026-12-02", "end": "2026-12-02", "price": 0,
     "capacity": 40, "spots_left": 10, "registration": "required", "reg_deadline": "2026-11-30",
     "place": "Euljiro", "lat": 37.5660, "lon": 126.9910},
    {"name": "AI & Data Workshop for Students", "organizer_type": "private",
     "host": "Seongsu Tech Hub", "theme": "education",
     "start": "2026-11-30", "end": "2026-11-30", "price": 0,
     "capacity": 100, "spots_left": 0, "registration": "required", "reg_deadline": "2026-11-29",
     "place": "Seongsu-dong", "lat": 37.5430, "lon": 127.0500},
    {"name": "University Jazz Festival", "organizer_type": "private",
     "host": "Kondae Jazz Society", "theme": "music",
     "start": "2026-12-11", "end": "2026-12-12", "price": 15000,
     "capacity": 400, "spots_left": 400, "registration": "none", "reg_deadline": "",
     "place": "Konkuk University area", "lat": 37.5404, "lon": 127.0692},
    {"name": "Sky Park Winter Trekking", "organizer_type": "government",
     "host": "Mapo park office", "theme": "sports",
     "start": "2026-11-29", "end": "2026-11-29", "price": 0,
     "capacity": 500, "spots_left": 500, "registration": "none", "reg_deadline": "",
     "place": "World Cup Park (Haneul Park)", "lat": 37.5680, "lon": 126.8850},
    {"name": "Charity Baseball Game", "organizer_type": "private",
     "host": "Seoul Sports Charity", "theme": "sports",
     "start": "2026-12-13", "end": "2026-12-13", "price": 20000,
     "capacity": 16000, "spots_left": 3500, "registration": "required", "reg_deadline": "2026-12-12",
     "place": "Gocheok Sky Dome", "lat": 37.4982, "lon": 126.8671},
    {"name": "Guided Mountain Hike", "organizer_type": "government",
     "host": "National park office", "theme": "sports",
     "start": "2026-12-06", "end": "2026-12-06", "price": 0,
     "capacity": 30, "spots_left": 9, "registration": "required", "reg_deadline": "2026-12-03",
     "place": "Bukhansan (Ui-dong entrance)", "lat": 37.6580, "lon": 127.0110},
    {"name": "Street Art Exhibition", "organizer_type": "private",
     "host": "Hongdae Artists", "theme": "exhibition",
     "start": "2026-11-20", "end": "2026-12-20", "price": 8000,
     "capacity": 200, "spots_left": 200, "registration": "none", "reg_deadline": "",
     "place": "Hongdae", "lat": 37.5530, "lon": 126.9250},
    {"name": "New Year Countdown", "organizer_type": "government",
     "host": "City cultural office", "theme": "festival",
     "start": "2026-12-31", "end": "2026-12-31", "price": 0,
     "capacity": 100000, "spots_left": 100000, "registration": "none", "reg_deadline": "",
     "place": "Bosingak (Jongno)", "lat": 37.5701, "lon": 126.9834},
]

# Streamlit re-runs the whole file after every click, so the event list
# is kept in "session_state" (otherwise added events would disappear).
if "events" not in st.session_state:
    st.session_state.events = list(SAMPLE_EVENTS)
if "results" not in st.session_state:
    st.session_state.results = None


# ---- 2. The rules (same as the text version) ---------------
def to_date(text):
    return datetime.strptime(text, "%Y-%m-%d").date()


def price_text(price):
    return "Free" if price == 0 else f"{price:,} won"


def registration_ok(event, group_size):
    """True if you can still go: no registration, or registration is open
    (deadline not passed) and there are enough spots for the group."""
    if event["registration"] == "none":
        return True
    deadline_passed = TODAY > to_date(event["reg_deadline"])
    enough_spots = event["spots_left"] >= group_size
    return (not deadline_passed) and enough_spots


def matches(event, prefs):
    on_that_day = to_date(event["start"]) <= prefs["date"] <= to_date(event["end"])
    in_budget = event["price"] <= prefs["budget"]
    right_theme = prefs["theme"] == "any" or event["theme"] == prefs["theme"]
    right_organizer = prefs["organizer"] == "any" or event["organizer_type"] == prefs["organizer"]
    fits_group = event["capacity"] >= prefs["group_size"]
    return (on_that_day and in_budget and right_theme and right_organizer
            and fits_group and registration_ok(event, prefs["group_size"]))


def find_events(prefs):
    return [e for e in st.session_state.events if matches(e, prefs)]


def registration_text(event):
    if event["registration"] == "none":
        return "No registration needed"
    return f"Register by {event['reg_deadline']} ({event['spots_left']} spots left)"


def make_map(results):
    m = folium.Map(location=CITY_CENTER, zoom_start=12)
    for e in results:
        color = "blue" if e["organizer_type"] == "government" else "red"
        popup_html = (
            f"<b>{e['name']}</b><br>{e['place']}<br>"
            f"Dates: {e['start']} to {e['end']}<br>"
            f"Price: {price_text(e['price'])}<br>"
            f"Theme: {e['theme']}<br>"
            f"Organizer: {e['host']} ({e['organizer_type']})<br>"
            f"{registration_text(e)}"
        )
        folium.Marker(
            location=[e["lat"], e["lon"]],
            popup=folium.Popup(popup_html, max_width=260),
            tooltip=e["name"],
            icon=folium.Icon(color=color),
        ).add_to(m)
    return m


# ---- 3. The page -------------------------------------------
st.title(f"{CITY_NAME} Event Finder")
st.caption("Find events that fit your date, budget and interests. "
           "Only events with no registration, or with registration still open, are shown. "
           "(Sample data for a class project.)")

find_tab, add_tab = st.tabs(["Find events", "Add an event"])

# ---------- Tab 1: search ----------
with find_tab:
    with st.form("search_form"):
        col1, col2, col3 = st.columns(3)
        with col1:
            wanted_date = st.date_input("Date you want to go", value=TODAY)
            budget = st.number_input("Max budget per person (won)",
                                     min_value=0, value=20000, step=5000)
        with col2:
            theme = st.selectbox("Theme", ["any"] + THEMES)
            group_size = st.number_input("Number of people", min_value=1, value=1, step=1)
        with col3:
            organizer = st.radio("Organizer", ["any", "government", "private"])
        searched = st.form_submit_button("Search")

    if searched:
        prefs = {"date": wanted_date, "budget": budget, "theme": theme,
                 "group_size": group_size, "organizer": organizer}
        st.session_state.results = find_events(prefs)

    results = st.session_state.results
    if results is None:
        st.info("Fill in the form and press Search.")
    elif not results:
        st.warning("No events match. Try a higher budget, another date or theme 'any'.")
    else:
        st.success(f"Found {len(results)} event(s). "
                   "Blue pins = government, red pins = private. Click a pin for details.")
        st_folium(make_map(results), width=1000, height=500, returned_objects=[])
        st.dataframe(
            [{"Event": e["name"], "Place": e["place"],
              "Dates": f"{e['start']} to {e['end']}",
              "Price": price_text(e["price"]), "Theme": e["theme"],
              "Organizer": f"{e['host']} ({e['organizer_type']})",
              "Registration": registration_text(e)} for e in results],
            hide_index=True,
        )

# ---------- Tab 2: organizers add an event ----------
with add_tab:
    st.write("Organizers can add their event here. It will show up in searches right away.")
    with st.form("add_form", clear_on_submit=True):
        col1, col2 = st.columns(2)
        with col1:
            name = st.text_input("Event name")
            host = st.text_input("Organizer name")
            organizer_type = st.radio("Organizer type", ["government", "private"])
            new_theme = st.selectbox("Theme ", THEMES)
            place = st.text_input("Place name")
            lat = st.number_input("Latitude", value=37.5665, format="%.4f")
            lon = st.number_input("Longitude", value=126.9780, format="%.4f")
        with col2:
            start = st.date_input("Start date", value=TODAY)
            end = st.date_input("End date", value=TODAY)
            price = st.number_input("Price per person (won, 0 = free)", min_value=0, step=1000)
            capacity = st.number_input("Total capacity", min_value=1, value=50, step=1)
            registration = st.radio("Registration", ["none", "required"])
            reg_deadline = st.date_input("Registration deadline (only if required)", value=TODAY)
            spots_left = st.number_input("Spots still available (only if required)",
                                         min_value=0, value=50, step=1)
        added = st.form_submit_button("Add event")

    if added:
        if not name.strip() or not place.strip():
            st.error("Please fill in the event name and place.")
        elif end < start:
            st.error("End date can't be before the start date.")
        elif registration == "required" and spots_left > capacity:
            st.error("Spots available can't be more than the total capacity.")
        else:
            st.session_state.events.append({
                "name": name.strip(), "organizer_type": organizer_type,
                "host": host.strip() or "Unknown", "theme": new_theme,
                "start": start.isoformat(), "end": end.isoformat(),
                "price": int(price), "capacity": int(capacity),
                "spots_left": int(spots_left) if registration == "required" else int(capacity),
                "registration": registration,
                "reg_deadline": reg_deadline.isoformat() if registration == "required" else "",
                "place": place.strip(), "lat": lat, "lon": lon,
            })
            st.success(f"'{name.strip()}' was added. Search for it in the 'Find events' tab.")

    st.caption(f"Events in the list: {len(st.session_state.events)}")