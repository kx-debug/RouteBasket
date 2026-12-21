
from __future__ import annotations

import math
from datetime import datetime
from pathlib import Path
from typing import Any

import folium
import streamlit as st
import streamlit.components.v1 as components
from streamlit_autorefresh import st_autorefresh
from streamlit_folium import st_folium


# ============================================================
# ROUTEBASKET | STREAMLIT APP + HTML INTEGRATION
# ============================================================

st.set_page_config(
    page_title="RouteBasket | Food, Your Way",
    page_icon="ℛ",
    layout="wide",
    initial_sidebar_state="collapsed",
)

BASE_DIR = Path(__file__).resolve().parent
HTML_FILE = BASE_DIR / "index.html"

DEFAULT_DESTINATION = (25.5330, 84.8510)
MAP_START = (25.60, 85.10)

ROUTE_THRESHOLD_KM = 0.35
BASE_DELIVERY_FEE = 25.0
ADDITIONAL_STOP_FEE = 8.0
DETOUR_RATE_PER_KM = 10.0
SIMULATION_REFRESH_MS = 5000


# ============================================================
# GLOBAL STYLING
# ============================================================

st.markdown(
    """
    <style>

    :root {
        --rb-orange: #fc8019;
        --rb-orange-dark: #e66f0e;
        --rb-ink: #282c3f;
        --rb-muted: #686b78;
        --rb-line: #eeeeee;
        --rb-soft: #fff7f0;
    }

    .stApp,
    [data-testid="stAppViewContainer"] {
        background: #ffffff !important;
        color: var(--rb-ink) !important;
    }

    .stApp p,
    .stApp label,
    .stApp li,
    .stApp h1,
    .stApp h2,
    .stApp h3,
    .stApp h4,
    .stApp h5,
    .stApp h6 {
        color: var(--rb-ink);
    }

    header[data-testid="stHeader"] {
        background: rgba(255,255,255,.92) !important;
    }

    [data-testid="stSidebar"] {
        background: var(--rb-soft) !important;
    }

    .stTextInput input,
    .stNumberInput input,
    .stTextArea textarea {
        background: #ffffff !important;
        color: var(--rb-ink) !important;
        -webkit-text-fill-color: var(--rb-ink) !important;
        border: 1px solid #dedede !important;
        border-radius: 10px !important;
    }

    [data-baseweb="select"] > div {
        background: #ffffff !important;
        color: var(--rb-ink) !important;
        border-color: #dedede !important;
        border-radius: 10px !important;
    }

    [data-baseweb="select"] span {
        color: var(--rb-ink) !important;
    }

    .stButton button,
    .stDownloadButton button {
        border-radius: 10px !important;
        font-weight: 700 !important;
        transition: transform .15s ease, background .15s ease;
    }

    .stButton button[kind="primary"] {
        background: var(--rb-orange) !important;
        color: #ffffff !important;
        border: 1px solid var(--rb-orange) !important;
    }

    .stButton button[kind="primary"]:hover {
        background: var(--rb-orange-dark) !important;
        border-color: var(--rb-orange-dark) !important;
        transform: translateY(-1px);
    }

    .stButton button p {
        font-weight: 700 !important;
    }

    [data-testid="stVerticalBlockBorderWrapper"] {
        background: #ffffff !important;
        border: 1px solid var(--rb-line) !important;
        border-radius: 15px !important;
    }

    [data-testid="stExpander"] {
        background: #ffffff !important;
        border: 1px solid var(--rb-line) !important;
        border-radius: 12px !important;
    }

    [data-testid="stMetricValue"],
    [data-testid="stMetricLabel"] {
        color: var(--rb-ink) !important;
    }

    .stCaption {
        color: var(--rb-muted) !important;
    }

    .stProgress > div > div > div > div {
        background: var(--rb-orange) !important;
    }

    hr {
        border-color: var(--rb-line) !important;
    }

    .rb-brand {
        font-size: 27px;
        line-height: 1.2;
        color: var(--rb-ink);
        font-weight: 850;
        letter-spacing: -.045em;
    }

    .rb-tagline {
        color: var(--rb-muted);
        font-size: 12px;
        margin-top: 3px;
    }

    .rb-section-title {
        font-size: 23px;
        line-height: 1.2;
        color: var(--rb-ink);
        font-weight: 800;
        letter-spacing: -.035em;
        margin: 8px 0 13px;
    }

    .rb-route-on,
    .rb-route-detour {
        display: inline-block;
        border-radius: 7px;
        padding: 5px 8px;
        font-size: 10px;
        font-weight: 800;
        letter-spacing: .035em;
    }

    .rb-route-on {
        color: #14734e;
        background: #e8f5ef;
    }

    .rb-route-detour {
        color: #a85b10;
        background: #fff1df;
    }

    .rb-note {
        background: #fff5ec;
        border: 1px solid #ffd9bd;
        border-left: 4px solid var(--rb-orange);
        border-radius: 10px;
        padding: 13px 15px;
        color: #5d4635;
        font-size: 12px;
        line-height: 1.6;
    }

    .rb-total {
        color: var(--rb-ink);
        font-size: 27px;
        font-weight: 850;
        letter-spacing: -.04em;
    }

    .rb-muted {
        color: var(--rb-muted);
        font-size: 12px;
    }

    @media (max-width: 700px) {
        .rb-brand {
            font-size: 23px;
        }

        .rb-section-title {
            font-size: 20px;
        }
    }

    </style>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# LOAD HTML HERO FROM index.html
# ============================================================

def render_routebasket_hero() -> None:
    """
    Loads index.html from the same folder as app.py.

    The HTML is rendered in an isolated iframe.
    Only the hero section is displayed.
    The rest of the application remains native Streamlit.
    """

    if not HTML_FILE.is_file():
        st.warning(
            "index.html was not found. "
            "Place index.html in the same folder as app.py."
        )
        return

    try:
        html_content = HTML_FILE.read_text(encoding="utf-8")

    except OSError as exc:
        st.error(f"Could not read index.html: {exc}")
        return

    integration_css = """
    <style>

    html, body {
        margin: 0 !important;
        padding: 0 !important;
        overflow: hidden !important;
        background: transparent !important;
    }

    .site-header,
    .thesis-strip,
    main > section:not(.hero),
    .build-section,
    .cta-section,
    .site-footer {
        display: none !important;
    }

    .hero {
        padding: 25px 0 28px !important;
        min-height: 0 !important;
        border-radius: 17px !important;
    }

    .hero-grid {
        grid-template-columns: 1.03fr .97fr !important;
        gap: 25px !important;
    }

    .hero h1 {
        font-size: clamp(34px, 4.8vw, 59px) !important;
        margin-top: 15px !important;
    }

    .hero-copy {
        font-size: 14px !important;
        line-height: 1.65 !important;
    }

    .hero-buttons {
        display: none !important;
    }

    .hero-note {
        margin-top: 14px !important;
    }

    .product-window {
        transform: none !important;
    }

    .floating-tag {
        display: none !important;
    }

    @media (max-width: 760px) {

        .hero {
            padding: 25px 0 !important;
        }

        .hero-grid {
            grid-template-columns: 1fr !important;
        }

        .product-window {
            display: none !important;
        }

        .hero h1 {
            font-size: 39px !important;
        }
    }

    </style>
    """

    if "</head>" in html_content:
        html_content = html_content.replace(
            "</head>",
            integration_css + "</head>",
            1,
        )
    else:
        html_content = integration_css + html_content

    components.html(
        html_content,
        height=440,
        scrolling=False,
    )


# ============================================================
# RESTAURANT AND MENU DATA
# ============================================================

restaurants = [

    {
        "id": "R1",
        "name": "Pizza Corner",
        "cuisine": "Italian",
        "rating": 4.3,
        "time": "15-20 min",
        "route": "On your route",
        "route_type": "on",
        "distance_from_customer_km": 5.2,
        "icon": "🍕",
        "description": "Pizza, pasta and cheesy favourites",
        "menu": [
            ("I1", "Margherita Pizza", 149, "🍕", "Classic cheese and tomato"),
            ("I2", "Farmhouse Pizza", 219, "🍕", "Loaded with fresh vegetables"),
            ("I3", "Garlic Bread", 89, "🥖", "Toasted garlic bread"),
        ],
    },

    {
        "id": "R2",
        "name": "Burger Junction",
        "cuisine": "Fast Food",
        "rating": 4.2,
        "time": "12-18 min",
        "route": "On your route",
        "route_type": "on",
        "distance_from_customer_km": 1.6,
        "icon": "🍔",
        "description": "Burgers, fries and crispy snacks",
        "menu": [
            ("I4", "Classic Veg Burger", 99, "🍔", "Crispy patty with fresh veggies"),
            ("I5", "Double Cheese Burger", 159, "🍔", "Double patty and extra cheese"),
            ("I6", "French Fries", 79, "🍟", "Golden and crispy"),
        ],
    },

    {
        "id": "R3",
        "name": "The Chai House",
        "cuisine": "Indian",
        "rating": 4.5,
        "time": "8-12 min",
        "route": "Small detour",
        "route_type": "off",
        "distance_from_customer_km": 2.8,
        "icon": "☕",
        "description": "Chai, rolls and Indian snacks",
        "menu": [
            ("I7", "Masala Chai", 20, "☕", "Freshly brewed Indian tea"),
            ("I8", "Paneer Roll", 89, "🌯", "Spiced paneer filling"),
            ("I9", "Samosa", 20, "🥟", "Classic crispy samosa"),
        ],
    },

    {
        "id": "R4",
        "name": "Fried Chicken Hub",
        "cuisine": "Fast Food",
        "rating": 4.4,
        "time": "15-22 min",
        "route": "On your route",
        "route_type": "on",
        "distance_from_customer_km": 4.1,
        "icon": "🍗",
        "description": "Crispy chicken and tasty snacks",
        "menu": [
            ("I10", "Crispy Chicken Burger", 139, "🍔", "Crispy chicken fillet"),
            ("I11", "Chicken Wings", 129, "🍗", "Spicy chicken wings"),
            ("I12", "Popcorn Chicken", 109, "🍗", "Bite-sized crispy chicken"),
        ],
    },

]

restaurant_by_id = {
    restaurant["id"]: restaurant
    for restaurant in restaurants
}


# Estimated product preparation times (minutes)

product_prep_times = {
    "I1": 12,
    "I2": 15,
    "I3": 7,
    "I4": 8,
    "I5": 10,
    "I6": 7,
    "I7": 4,
    "I8": 10,
    "I9": 5,
    "I10": 12,
    "I11": 14,
    "I12": 10,
}


# Restaurant photographs

restaurant_images = {
    "R1": "https://images.unsplash.com/photo-1513104890138-7c749659a591?w=600",
    "R2": "https://images.unsplash.com/photo-1568901346375-23c9450c58cd?w=600",
    "R3": "https://images.unsplash.com/photo-1571934811356-5cc061b6821f?w=600",
    "R4": "https://images.unsplash.com/photo-1626082927389-6cd097cdc6ec?w=600",
}


# Individual food photographs

food_images = {
    "I1": "images/I1.jpg",
    "I2": "images/I2.jpg",
    "I3": "images/I3.jpg",
    "I4": "images/I4.jpg",
    "I5": "images/I5.jpg",
    "I6": "images/I6.jpg",
    "I7": "images/I7.jpg",
    "I8": "images/I8.jpg",
    "I9": "images/I9.jpg",
    "I10": "images/I10.jpg",
    "I11": "images/I11.jpg",
    "I12": "images/I12.jpg",
}


item_by_id: dict[str, dict[str, Any]] = {}

for restaurant in restaurants:

    for item_id, name, price, icon, description in restaurant["menu"]:

        item_by_id[item_id] = {
            "id": item_id,
            "name": name,
            "price": price,
            "icon": icon,
            "description": description,
            "restaurant_id": restaurant["id"],
        }


# ============================================================
# ROUTE INTELLIGENCE
# ============================================================

DEMO_OFFSETS = {
    "R1": (0.045, 0.000),
    "R2": (0.008, 0.000),
    "R3": (0.018, 0.012),
    "R4": (0.030, 0.000),
}


def get_destination_point() -> tuple[float, float]:

    lat = st.session_state.get("destination_lat")
    lon = st.session_state.get("destination_lon")

    if lat is not None and lon is not None:
        return float(lat), float(lon)

    return DEFAULT_DESTINATION


def get_restaurant_coordinates(
    destination_point: tuple[float, float],
) -> dict[str, tuple[float, float]]:

    return {
        restaurant_id: (
            destination_point[0] + offset[0],
            destination_point[1] + offset[1],
        )
        for restaurant_id, offset in DEMO_OFFSETS.items()
    }


def straight_distance_km(
    point1: tuple[float, float],
    point2: tuple[float, float],
) -> float:
    """Great-circle distance using the Haversine formula."""

    lat1, lon1 = map(math.radians, point1)
    lat2, lon2 = map(math.radians, point2)

    dlat = lat2 - lat1
    dlon = lon2 - lon1

    a = (
        math.sin(dlat / 2) ** 2
        + math.cos(lat1)
        * math.cos(lat2)
        * math.sin(dlon / 2) ** 2
    )

    a = min(1.0, max(0.0, a))

    return 6371.0 * 2.0 * math.atan2(
        math.sqrt(a),
        math.sqrt(1.0 - a),
    )


def distance_from_direct_route(
    point: tuple[float, float],
    start: tuple[float, float],
    end: tuple[float, float],
) -> tuple[float, float]:
    """Return projected position and perpendicular distance in km."""

    reference_lat = (start[0] + end[0]) / 2.0

    end_x = (
        (end[1] - start[1])
        * 111.32
        * math.cos(math.radians(reference_lat))
    )

    end_y = (end[0] - start[0]) * 111.32

    point_x = (
        (point[1] - start[1])
        * 111.32
        * math.cos(math.radians(reference_lat))
    )

    point_y = (point[0] - start[0]) * 111.32

    line_length_squared = end_x**2 + end_y**2

    if line_length_squared == 0:
        return 0.0, math.hypot(point_x, point_y)

    position = (
        point_x * end_x + point_y * end_y
    ) / line_length_squared

    position = max(0.0, min(1.0, position))

    nearest_x = position * end_x
    nearest_y = position * end_y

    distance = math.hypot(
        point_x - nearest_x,
        point_y - nearest_y,
    )

    return position, distance


def calculate_route_distance(
    route_ids: list[str],
    restaurant_coords: dict[str, tuple[float, float]],
    destination_point: tuple[float, float],
) -> float:

    points = [
        restaurant_coords[rid]
        for rid in route_ids
    ]

    points.append(destination_point)

    return sum(
        straight_distance_km(
            points[index],
            points[index + 1],
        )
        for index in range(len(points) - 1)
    )


def get_route_legs(
    route_ids: list[str],
    restaurant_coords: dict[str, tuple[float, float]],
    destination_point: tuple[float, float],
) -> list[tuple[str, str, float]]:

    points = route_ids + ["DESTINATION"]
    legs = []

    for index in range(len(points) - 1):

        start_id = points[index]
        end_id = points[index + 1]

        start_point = (
            destination_point
            if start_id == "DESTINATION"
            else restaurant_coords[start_id]
        )

        end_point = (
            destination_point
            if end_id == "DESTINATION"
            else restaurant_coords[end_id]
        )

        start_name = (
            "Selected destination"
            if start_id == "DESTINATION"
            else restaurant_by_id[start_id]["name"]
        )

        end_name = (
            "Selected destination"
            if end_id == "DESTINATION"
            else restaurant_by_id[end_id]["name"]
        )

        legs.append(
            (
                start_name,
                end_name,
                straight_distance_km(start_point, end_point),
            )
        )

    return legs


def build_route_plan(
    selected_restaurant_ids: set[str],
    destination_point: tuple[float, float],
) -> dict[str, Any]:

    restaurant_coords = get_restaurant_coordinates(
        destination_point
    )

    if not selected_restaurant_ids:

        return {
            "starting_id": None,
            "on_route_ids": [],
            "off_route_ids": [],
            "route_with_detours": [],
            "route_without_detours": [],
            "detour_km": 0.0,
            "detour_fee": 0.0,
            "distance_with_detours": 0.0,
            "distance_without_detours": 0.0,
            "restaurant_coords": restaurant_coords,
            "destination_point": destination_point,
            "route_with_detours_legs": [],
            "route_without_detours_legs": [],
        }

    # Select the farthest restaurant using the current destination.

    starting_id = max(
        selected_restaurant_ids,
        key=lambda rid: straight_distance_km(
            restaurant_coords[rid],
            destination_point,
        ),
    )

    starting_point = restaurant_coords[starting_id]

    on_route_ids = []
    off_route_ids = []
    projected_positions = {}

    for restaurant_id in selected_restaurant_ids:

        if restaurant_id == starting_id:
            continue

        position, perpendicular_distance = distance_from_direct_route(
            restaurant_coords[restaurant_id],
            starting_point,
            destination_point,
        )

        projected_positions[restaurant_id] = position

        if perpendicular_distance <= ROUTE_THRESHOLD_KM:
            on_route_ids.append(restaurant_id)
        else:
            off_route_ids.append(restaurant_id)

    on_route_ids.sort(
        key=lambda rid: projected_positions[rid]
    )

    off_route_ids.sort(
        key=lambda rid: projected_positions[rid]
    )

    remaining_ids = sorted(
        on_route_ids + off_route_ids,
        key=lambda rid: projected_positions[rid],
    )

    route_with_detours = [starting_id] + remaining_ids

    route_without_detours = [starting_id] + on_route_ids

    distance_with_detours = calculate_route_distance(
        route_with_detours,
        restaurant_coords,
        destination_point,
    )

    distance_without_detours = calculate_route_distance(
        route_without_detours,
        restaurant_coords,
        destination_point,
    )

    detour_km = max(
        0.0,
        distance_with_detours - distance_without_detours,
    )

    detour_fee = round(
        detour_km * DETOUR_RATE_PER_KM,
        2,
    )

    return {
        "starting_id": starting_id,
        "on_route_ids": on_route_ids,
        "off_route_ids": off_route_ids,
        "route_with_detours": route_with_detours,
        "route_without_detours": route_without_detours,
        "detour_km": detour_km,
        "detour_fee": detour_fee,
        "distance_with_detours": distance_with_detours,
        "distance_without_detours": distance_without_detours,
        "restaurant_coords": restaurant_coords,
        "destination_point": destination_point,
        "route_with_detours_legs": get_route_legs(
            route_with_detours,
            restaurant_coords,
            destination_point,
        ),
        "route_without_detours_legs": get_route_legs(
            route_without_detours,
            restaurant_coords,
            destination_point,
        ),
    }


# ============================================================
# FOOD MENU HELPERS
# ============================================================

def get_food_category(food_name: str) -> str:

    food = food_name.lower()

    if "pizza" in food:
        return "Pizza"

    if "burger" in food:
        return "Burgers"

    if any(
        word in food
        for word in ["drink", "chai", "tea", "coffee", "juice"]
    ):
        return "Beverages"

    if any(
        word in food
        for word in ["fries", "garlic bread", "sides"]
    ):
        return "Sides"

    if any(
        word in food
        for word in ["roll", "wrap"]
    ):
        return "Rolls & Wraps"

    if any(
        word in food
        for word in ["chicken", "wings", "strips"]
    ):
        return "Chicken"

    if any(
        word in food
        for word in ["samosa", "snack"]
    ):
        return "Snacks"

    return "Other"


def get_food_image(
    item_id: str,
    fallback_url: str,
) -> str:

    local_image = BASE_DIR / food_images[item_id]

    if local_image.is_file():
        return str(local_image)

    return fallback_url


# ============================================================
# BUILD ORDER AND PREPARATION TIMELINE
# ============================================================

def build_order_stops(
    cart_items: list[tuple[dict[str, Any], int]],
    route_plan: dict[str, Any],
) -> list[dict[str, Any]]:

    grouped: dict[str, dict[str, Any]] = {}

    for item, quantity in cart_items:

        restaurant_id = item["restaurant_id"]
        restaurant = restaurant_by_id[restaurant_id]

        if restaurant_id not in grouped:

            grouped[restaurant_id] = {
                "restaurant_id": restaurant_id,
                "restaurant_name": restaurant["name"],
                "items": [],
                "prep_minutes": 0,
                "rider_eta_minutes": 0,
                "prep_start_after_minutes": 0,
                "stoppage_minutes": 2,
                "distance_from_customer_km": straight_distance_km(
                    route_plan["restaurant_coords"][restaurant_id],
                    route_plan["destination_point"],
                ),
                "detour_km": 0.0,
                "travel_from_previous_km": 0.0,
                "travel_from_previous_minutes": 0,
                "status": "Scheduled",
                "collected": False,
            }

        grouped[restaurant_id]["items"].append(
            {
                "name": item["name"],
                "quantity": quantity,
                "prep_minutes": product_prep_times[item["id"]],
            }
        )

    ordered_ids = route_plan["route_with_detours"]

    stops = [
        grouped[rid]
        for rid in ordered_ids
        if rid in grouped
    ]

    first_off_route_id = next(
        (
            rid
            for rid in ordered_ids
            if rid in route_plan["off_route_ids"]
        ),
        None,
    )

    for stop in stops:

        item_times = [
            food["prep_minutes"]
            for food in stop["items"]
        ]

        # Products are assumed to be prepared in parallel.
        # Add two minutes for every additional product type.

        stop["prep_minutes"] = (
            max(item_times, default=8)
            + max(0, len(item_times) - 1) * 2
        )

        # Display the route-level detour once.

        if stop["restaurant_id"] == first_off_route_id:
            stop["detour_km"] = route_plan["detour_km"]

    previous_stop = None
    previous_point = None

    restaurant_coords = route_plan["restaurant_coords"]

    for index, stop in enumerate(stops):

        current_point = restaurant_coords[
            stop["restaurant_id"]
        ]

        if index == 0:

            travel_distance = stop["distance_from_customer_km"]

            travel_minutes = max(
                12,
                round(travel_distance * 3),
            )

            rider_eta = max(
                travel_minutes,
                stop["prep_minutes"] + 2,
            )

        else:

            travel_distance = straight_distance_km(
                previous_point,
                current_point,
            )

            travel_minutes = max(
                2,
                round(travel_distance * 3),
            )

            rider_eta = (
                previous_stop["rider_eta_minutes"]
                + previous_stop["stoppage_minutes"]
                + travel_minutes
            )

        stop["rider_eta_minutes"] = rider_eta

        stop["travel_from_previous_km"] = round(
            travel_distance,
            2,
        )

        stop["travel_from_previous_minutes"] = travel_minutes

        stop["prep_start_after_minutes"] = max(
            0,
            rider_eta - stop["prep_minutes"] - 2,
        )

        previous_stop = stop
        previous_point = current_point

    return stops


# ============================================================
# SESSION STATE
# ============================================================

DEFAULT_STATE = {
    "cart": {},
    "selected_restaurant": "R1",
    "delivery_location": "IIT Patna - Hostel Collection Point",
    "search_query": "",
    "cuisine_filter": "All",
    "order_confirmation": None,
    "active_order": None,
    "app_view": "Customer",
    "show_restaurant_menu": False,
    "checkout_open": False,
    "destination_lat": None,
    "destination_lon": None,
}

for key, value in DEFAULT_STATE.items():

    if key not in st.session_state:
        st.session_state[key] = value


# ============================================================
# TOP NAVIGATION
# ============================================================

nav_left, nav_right = st.columns(
    [1.15, 2.0],
    vertical_alignment="center",
)

with nav_left:

    st.markdown(
        '<div class="rb-brand">🍔 RouteBasket</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="rb-tagline">'
        'Different cravings. Different restaurants. '
        'One delivery journey.<br>'
        '<em>Note: If you are not able to see text properly, try changing theme to dark/light by clicking three dots (⋮) at upper right corner.<em>'
        '</div>',
        unsafe_allow_html=True,
    )

with nav_right:

    view_options = [
        "Customer",
        "Restaurant",
        "Delivery Partner",
    ]

    current_view = st.session_state.get(
        "app_view",
        "Customer",
    )

    current_index = (
        view_options.index(current_view)
        if current_view in view_options
        else 0
    )

    selected_view = st.radio(
        "Choose dashboard",
        view_options,
        horizontal=True,
        index=current_index,
        key="main_app_navigation",
        label_visibility="collapsed",
    )

    st.session_state.app_view = selected_view

st.divider()


# ============================================================
# CUSTOMER VIEW: HTML HERO + DESTINATION PICKER
# ============================================================

if st.session_state.app_view == "Customer":

    render_routebasket_hero()

    st.markdown(
        '<div class="rb-section-title">'
        '📍 Delivery destination'
        '</div>',
        unsafe_allow_html=True,
    )

    if "pending_delivery_location" in st.session_state:

        st.session_state.delivery_location = (
            st.session_state.pending_delivery_location
        )

        del st.session_state.pending_delivery_location

    location_col, map_col = st.columns(
        [2.0, 1.0],
        vertical_alignment="bottom",
    )

    with location_col:

        st.text_input(
            "Deliver to",
            key="delivery_location",
            placeholder="Enter hostel, building or collection point",
        )

    with map_col:

        with st.expander("📍 Pin destination on map"):

            current_destination = (
                (
                    st.session_state.destination_lat,
                    st.session_state.destination_lon,
                )
                if st.session_state.destination_lat is not None
                and st.session_state.destination_lon is not None
                else MAP_START
            )

            destination_map = folium.Map(
                location=current_destination,
                zoom_start=(
                    14
                    if st.session_state.destination_lat is not None
                    else 11
                ),
                tiles="CartoDB positron",
            )

            if st.session_state.destination_lat is not None:

                folium.Marker(
                    current_destination,
                    tooltip="Your delivery destination",
                    icon=folium.Icon(
                        color="orange",
                        icon="home",
                    ),
                ).add_to(destination_map)

            map_result = st_folium(
                destination_map,
                height=330,
                width=None,
                key="routebasket_destination_map",
            )

            if map_result and map_result.get("last_clicked"):

                clicked = map_result["last_clicked"]

                new_lat = float(clicked["lat"])
                new_lon = float(clicked["lng"])

                if (
                    new_lat != st.session_state.destination_lat
                    or new_lon != st.session_state.destination_lon
                ):

                    st.session_state.destination_lat = new_lat
                    st.session_state.destination_lon = new_lon

                    st.session_state.pending_delivery_location = (
                        f"Pinned location ({new_lat:.5f}, {new_lon:.5f})"
                    )

                    st.rerun()

            if st.session_state.destination_lat is not None:

                st.success("Destination selected")

                st.caption(
                    f"{st.session_state.destination_lat:.5f}, "
                    f"{st.session_state.destination_lon:.5f}"
                )


# ============================================================
# RESTAURANT DASHBOARD
# ============================================================

elif st.session_state.app_view == "Restaurant":

    st.title("🏪 Restaurant Dashboard")

    st.caption(
        "A concept view for restaurant-side order operations."
    )

    st.info(
        "The restaurant dashboard is a placeholder in this prototype. "
        "Live restaurant order ingestion and kitchen updates "
        "are not connected."
    )

    col1, col2, col3 = st.columns(3)

    col1.metric("New Orders", "—")
    col2.metric("Preparing", "—")
    col3.metric("Completed", "—")

    st.divider()

    st.subheader("📋 Incoming Orders")

    st.write(
        "Restaurant orders will appear here after "
        "a restaurant integration is built."
    )

    st.stop()


# ============================================================
# DELIVERY PARTNER DASHBOARD
# ============================================================

elif st.session_state.app_view == "Delivery Partner":

    st.title("🛵 Delivery Partner Dashboard")

    st.caption(
        "A concept view for delivery-partner collection and drop-off."
    )

    st.info(
        "The delivery-partner dashboard is a placeholder. "
        "Real rider assignment, GPS and payout services "
        "are not connected."
    )

    col1, col2, col3 = st.columns(3)

    col1.metric("Assigned Orders", "—")
    col2.metric("Collections", "—")
    col3.metric("Deliveries Completed", "—")

    st.divider()

    st.subheader("🗺️ Delivery Journey")

    st.write(
        "An assigned multi-restaurant route would appear here "
        "after dispatch integration."
    )

    st.stop()


# ============================================================
# ORDER CONFIRMATION AND SIMULATED TRACKING
# ============================================================

if st.session_state.get("order_confirmation"):

    order = st.session_state.order_confirmation

    active = st.session_state.get("active_order")

    st.success(
        f"🎉 Demo order {order['id']} is confirmed."
    )

    st.caption(
        "This is a simulated order for demonstration only. "
        "No restaurant receives an order and no delivery "
        "partner is dispatched."
    )

    if active:

        stops = active["stops"]

        progress_minutes = int(
            active.get("rider_progress_minutes", 0)
        )

        total_journey = max(
            1,
            int(active.get("total_journey_minutes", 1)),
        )

        if (
            active.get("simulation_running", False)
            and progress_minutes < total_journey
        ):

            st_autorefresh(
                interval=SIMULATION_REFRESH_MS,
                key=f"routebasket_live_{active['id']}",
            )

            active["rider_progress_minutes"] = min(
                progress_minutes + 1,
                total_journey,
            )

            progress_minutes = active["rider_progress_minutes"]

            if progress_minutes >= total_journey:
                active["simulation_running"] = False

        progress_percent = min(
            progress_minutes / total_journey,
            1.0,
        )

        st.divider()

        st.markdown(
            '<div class="rb-section-title">'
            '🚴 Your delivery journey'
            '</div>',
            unsafe_allow_html=True,
        )

        info1, info2, info3 = st.columns(3)

        info1.metric(
            "Restaurant stops",
            len(stops),
        )

        info2.metric(
            "Simulated elapsed time",
            f"{progress_minutes} min",
        )

        info3.metric(
            "Estimated time remaining",
            f"{max(0, total_journey - progress_minutes)} min",
        )

        st.progress(progress_percent)

        if progress_minutes >= total_journey:

            st.success(
                "🏠 Reached your doorstep! Demo journey complete."
            )

        else:

            st.caption(
                f"Estimated time remaining: "
                f"{total_journey - progress_minutes} simulated minutes. "
                "The simulation advances one minute every five seconds."
            )

        # ----------------------------------------------------
        # TRACKING MAP
        # ----------------------------------------------------

        st.divider()

        st.markdown("### 🗺️ Planned collection route")

        destination_point = tuple(
            active["destination_point"]
        )

        restaurant_coords = active["restaurant_coords"]

        ordered_stops = stops

        route_points = [
            restaurant_coords[stop["restaurant_id"]]
            for stop in ordered_stops
        ]

        route_points.append(destination_point)

        route_map = folium.Map(
            location=destination_point,
            zoom_start=13,
            tiles="CartoDB positron",
        )

        folium.PolyLine(
            route_points,
            color="#fc8019",
            weight=5,
            opacity=0.9,
        ).add_to(route_map)

        for index, stop in enumerate(ordered_stops):

            point = restaurant_coords[
                stop["restaurant_id"]
            ]

            folium.Marker(
                point,
                tooltip=stop["restaurant_name"],
                popup=(
                    f"{stop['restaurant_name']}<br>"
                    f"Collection stoppage: "
                    f"{stop['stoppage_minutes']} minutes"
                ),
                icon=folium.DivIcon(
                    html=f"""
                    <div style="
                        background:#fc8019;
                        color:white;
                        width:32px;
                        height:32px;
                        border-radius:50%;
                        border:3px solid white;
                        text-align:center;
                        line-height:26px;
                        font-weight:bold;
                        box-shadow:0 2px 7px #777;
                    ">
                        {index + 1}
                    </div>
                    """
                ),
            ).add_to(route_map)

        folium.Marker(
            destination_point,
            tooltip="Final customer destination",
            popup=f"🏠 {active['location']}",
            icon=folium.Icon(
                color="green",
                icon="home",
            ),
        ).add_to(route_map)

        # ----------------------------------------------------
        # SIMULATED RIDER POSITION
        # ----------------------------------------------------

        segment_count = max(
            1,
            len(route_points) - 1,
        )

        scaled_progress = (
            progress_percent * segment_count
        )

        segment_index = min(
            int(scaled_progress),
            segment_count - 1,
        )

        segment_fraction = min(
            1.0,
            max(
                0.0,
                scaled_progress - segment_index,
            ),
        )

        p1 = route_points[segment_index]
        p2 = route_points[segment_index + 1]

        rider_position = (
            p1[0] + (p2[0] - p1[0]) * segment_fraction,
            p1[1] + (p2[1] - p1[1]) * segment_fraction,
        )

        folium.Marker(
            rider_position,
            tooltip="Simulated delivery partner",
            icon=folium.DivIcon(
                html=(
                    '<div style="font-size:27px;'
                    'text-shadow:0 1px 3px #fff;">🛵</div>'
                ),
            ),
        ).add_to(route_map)

        st_folium(
            route_map,
            width=None,
            height=420,
            key=f"routebasket_tracking_map_{active['id']}",
        )

        st.caption(
            "🛵 Simulated rider · 🟠 Restaurant pickups · "
            "🏠 Shared destination"
        )

        # ----------------------------------------------------
        # COLLECTION STOP STATUS
        # ----------------------------------------------------

        st.markdown("### Collection stop status")

        for index, stop in enumerate(stops):

            if progress_minutes >= stop["rider_eta_minutes"]:

                route_status = "✅ Collected"

            elif progress_minutes >= stop["prep_start_after_minutes"]:

                route_status = "🛵 Rider approaching"

            else:

                route_status = "⏳ Upcoming stop"

            with st.container(border=True):

                st.markdown(
                    f"**{index + 1}. {stop['restaurant_name']}**"
                )

                detail_col1, detail_col2, detail_col3 = st.columns(3)

                detail_col1.metric(
                    "Distance from destination",
                    f"{stop['distance_from_customer_km']:.1f} km",
                )

                detail_col2.metric(
                    "Travel from previous stop",
                    f"{stop['travel_from_previous_km']:.2f} km",
                )

                detail_col3.metric(
                    "Collection time",
                    f"{stop['stoppage_minutes']} min",
                )

                if stop["detour_km"] > 0:

                    st.warning(
                        "Off-route collection included; "
                        f"estimated total detour: "
                        f"{stop['detour_km']:.2f} km."
                    )

                st.caption(route_status)

        st.markdown(
            "**🏠 Final destination: Customer doorstep**"
        )

        st.write(
            f"Final illustrative travel time: "
            f"{active['final_leg_minutes']} minutes"
        )

        # ----------------------------------------------------
        # PREPARATION COORDINATION
        # ----------------------------------------------------

        st.divider()

        st.markdown(
            "### 🍳 Preparation coordination (simulation)"
        )

        for index, stop in enumerate(stops):

            rider_eta = stop["rider_eta_minutes"]
            prep_start = stop["prep_start_after_minutes"]
            prep_duration = stop["prep_minutes"]

            prep_ready = prep_start + prep_duration

            if progress_minutes < prep_start:

                status = "Scheduled"

                instruction = (
                    f"Preparation is scheduled to start in "
                    f"{prep_start - progress_minutes} minutes."
                )

            elif progress_minutes < prep_ready:

                status = "Preparing"

                instruction = (
                    f"Estimated preparation time remaining: "
                    f"{prep_ready - progress_minutes} minutes."
                )

            elif progress_minutes < rider_eta:

                status = "Ready for pickup"

                instruction = (
                    "The estimated preparation window is complete; "
                    "awaiting the simulated pickup."
                )

            else:

                status = "Collected"

                instruction = (
                    "The simulated delivery partner has collected "
                    "this restaurant order."
                )

                stop["collected"] = True

            with st.container(border=True):

                st.markdown(
                    f"**{index + 1}. "
                    f"{stop['restaurant_name']} — {status}**"
                )

                prep_col1, prep_col2, prep_col3 = st.columns(3)

                prep_col1.metric(
                    "Rider arrival",
                    f"{rider_eta} min",
                )

                prep_col2.metric(
                    "Prep duration",
                    f"{prep_duration} min",
                )

                prep_col3.metric(
                    "Prep starts",
                    f"{prep_start} min",
                )

                st.info(instruction)

                st.caption("Product preparation estimates:")

                for food in stop["items"]:

                    st.write(
                        f"• {food['name']} × {food['quantity']} "
                        f"— {food['prep_minutes']} min estimated preparation"
                    )

        # ----------------------------------------------------
        # FINAL DESTINATION
        # ----------------------------------------------------

        st.divider()

        st.markdown("### 🏠 Final delivery destination")

        st.write(
            f"**Delivering to:** {active['location']}"
        )

        if progress_minutes >= total_journey:

            st.success(
                "The simulated RouteBasket journey is complete."
            )

        else:

            st.info(
                "The demonstration brings the selected restaurant "
                "orders towards one shared destination."
            )

    else:

        st.warning(
            "This older order does not contain a tracking record. "
            "Place a new demo order to see tracking."
        )

    with st.expander("View complete order details"):

        st.write(f"**Order ID:** {order['id']}")

        st.write(
            f"**Total (demo):** ₹{order['total']:.2f}"
        )

        st.write(
            f"**Order time:** {order['time']}"
        )

        for name, quantity, amount, restaurant_name in order["items"]:

            st.write(
                f"• {name} × {quantity} — "
                f"₹{amount:.2f} ({restaurant_name})"
            )

    if st.button(
        "Start a new order",
        type="secondary",
    ):

        st.session_state.order_confirmation = None
        st.session_state.active_order = None
        st.session_state.cart = {}
        st.session_state.checkout_open = False
        st.session_state.show_restaurant_menu = False

        st.rerun()

    st.stop()


# ============================================================
# RESTAURANT SEARCH AND FILTERS
# ============================================================

st.markdown(
    '<div class="rb-section-title">'
    'Find what you are craving'
    '</div>',
    unsafe_allow_html=True,
)

search_col, cuisine_col = st.columns(
    [3, 1],
    vertical_alignment="bottom",
)

with search_col:

    search_query = st.text_input(
        "Search food or restaurant",
        key="search_query",
        placeholder="Try pizza, burger, chai, fries...",
    ).strip().lower()

with cuisine_col:

    cuisine_filter = st.selectbox(
        "Cuisine",
        ["All", "Italian", "Fast Food", "Indian"],
        key="cuisine_filter",
    )


visible_restaurants = []

for restaurant in restaurants:

    cuisine_ok = (
        cuisine_filter == "All"
        or restaurant["cuisine"] == cuisine_filter
    )

    searchable_text = (
        restaurant["name"]
        + " "
        + restaurant["cuisine"]
        + " "
        + restaurant["description"]
        + " "
        + " ".join(
            item[1] + " " + item[4]
            for item in restaurant["menu"]
        )
    ).lower()

    search_ok = (
        not search_query
        or search_query in searchable_text
    )

    if cuisine_ok and search_ok:
        visible_restaurants.append(restaurant)


# ============================================================
# CART CALCULATIONS
# ============================================================

cart = st.session_state.cart

cart_items = [
    (item_by_id[item_id], quantity)
    for item_id, quantity in cart.items()
    if item_id in item_by_id and quantity > 0
]

restaurant_ids = {
    item["restaurant_id"]
    for item, _ in cart_items
}

stop_count = len(restaurant_ids)

food_total = sum(
    item["price"] * quantity
    for item, quantity in cart_items
)

destination_point = get_destination_point()

route_plan = build_route_plan(
    restaurant_ids,
    destination_point,
)

detour_km = route_plan["detour_km"]
detour_fee = route_plan["detour_fee"]

base_fee = (
    BASE_DELIVERY_FEE
    if stop_count > 0
    else 0.0
)

extra_stop_fee = (
    max(0, stop_count - 1)
    * ADDITIONAL_STOP_FEE
)

delivery_fee = round(
    base_fee + extra_stop_fee + detour_fee,
    2,
)

total = round(
    food_total + delivery_fee,
    2,
)


# ============================================================
# RESTAURANT + CART LAYOUT
# ============================================================

left, right = st.columns(
    [1.8, 1.0],
    gap="large",
)

with left:

    if not st.session_state.show_restaurant_menu:

        st.markdown(
            '<div class="rb-section-title">'
            'Restaurants near your route'
            '</div>',
            unsafe_allow_html=True,
        )

        if not visible_restaurants:

            st.info(
                "No restaurants found. "
                "Try another search or cuisine filter."
            )

        else:

            for restaurant in visible_restaurants:

                with st.container(border=True):

                    image_col, card_col, action_col = st.columns(
                        [1.25, 3.5, 1.25],
                        vertical_alignment="center",
                    )

                    with image_col:

                        st.image(
                            restaurant_images[restaurant["id"]],
                            use_container_width=True,
                        )

                    with card_col:

                        st.markdown(
                            f"**{restaurant['name']}**"
                        )

                        st.caption(
                            restaurant["description"]
                        )

                        st.caption(
                            f"⭐ {restaurant['rating']} "
                            f"· 🕒 {restaurant['time']}"
                        )

                        if restaurant["route_type"] == "on":

                            st.markdown(
                                '<span class="rb-route-on">'
                                '✓ ON YOUR ROUTE'
                                '</span>',
                                unsafe_allow_html=True,
                            )

                        else:

                            st.markdown(
                                '<span class="rb-route-detour">'
                                '↗ POTENTIAL DETOUR'
                                '</span>',
                                unsafe_allow_html=True,
                            )

                    with action_col:

                        st.write("")

                        if st.button(
                            "Open menu",
                            key=f"open_{restaurant['id']}",
                            type="primary",
                            use_container_width=True,
                        ):

                            st.session_state.selected_restaurant = (
                                restaurant["id"]
                            )

                            st.session_state.show_restaurant_menu = True

                            st.rerun()

    else:

        selected_id = st.session_state.selected_restaurant

        selected_restaurant = restaurant_by_id[selected_id]

        if st.button(
            "← Back to restaurants",
            key="back_to_restaurants",
        ):

            st.session_state.show_restaurant_menu = False

            st.rerun()

        st.divider()

        header_image, header_info = st.columns(
            [1.25, 2.75],
            vertical_alignment="center",
        )

        with header_image:

            st.image(
                restaurant_images[selected_id],
                use_container_width=True,
            )

        with header_info:

            st.markdown(
                f'<div class="rb-section-title">'
                f'{selected_restaurant["name"]}'
                f'</div>',
                unsafe_allow_html=True,
            )

            st.caption(
                selected_restaurant["description"]
            )

            st.markdown(
                f"⭐ **{selected_restaurant['rating']}** "
                f"· 🕒 **{selected_restaurant['time']}**"
            )

            if selected_restaurant["route_type"] == "on":

                st.markdown(
                    '<span class="rb-route-on">'
                    '✓ ON YOUR ROUTE'
                    '</span>',
                    unsafe_allow_html=True,
                )

            else:

                st.markdown(
                    '<span class="rb-route-detour">'
                    '↗ POTENTIAL DETOUR'
                    '</span>',
                    unsafe_allow_html=True,
                )

        st.divider()

        st.markdown(
            '<div class="rb-section-title">Explore menu</div>',
            unsafe_allow_html=True,
        )

        st.caption(
            "Your basket stays intact when you switch between restaurants."
        )

        categories = ["All"]

        for menu_item in selected_restaurant["menu"]:

            category = get_food_category(menu_item[1])

            if category not in categories:
                categories.append(category)

        selected_category = st.radio(
            "Menu categories",
            categories,
            horizontal=True,
            key=f"category_{selected_id}",
            label_visibility="collapsed",
        )

        st.divider()

        displayed_items = 0

        for menu_item in selected_restaurant["menu"]:

            item_id, name, price, icon, description = menu_item

            item_category = get_food_category(name)

            if (
                selected_category != "All"
                and item_category != selected_category
            ):
                continue

            if search_query and search_query not in (
                name + " " + description + " "
                + selected_restaurant["name"]
            ).lower():
                continue

            displayed_items += 1

            with st.container(border=True):

                image_col, details_col, price_col, button_col = st.columns(
                    [1.2, 3.5, 1.0, 1.5],
                    vertical_alignment="center",
                )

                with image_col:

                    st.image(
                        get_food_image(
                            item_id,
                            restaurant_images[selected_id],
                        ),
                        use_container_width=True,
                    )

                with details_col:

                    st.markdown(f"**{name}**")

                    st.caption(description)

                with price_col:

                    st.markdown(f"**₹{price}**")

                with button_col:

                    quantity = st.session_state.cart.get(
                        item_id,
                        0,
                    )

                    if quantity == 0:

                        if st.button(
                            "+ Add",
                            key=f"add_{item_id}",
                            type="primary",
                            use_container_width=True,
                        ):

                            st.session_state.cart[item_id] = 1

                            st.rerun()

                    else:

                        minus_col, qty_col, plus_col = st.columns(
                            [1, 1, 1]
                        )

                        with minus_col:

                            if st.button(
                                "−",
                                key=f"menu_minus_{item_id}",
                                use_container_width=True,
                            ):

                                if quantity <= 1:

                                    st.session_state.cart.pop(
                                        item_id,
                                        None,
                                    )

                                else:

                                    st.session_state.cart[item_id] = (
                                        quantity - 1
                                    )

                                st.rerun()

                        with qty_col:

                            st.markdown(
                                f"<div style='text-align:center;"
                                f"padding-top:7px;font-weight:800'>"
                                f"{quantity}</div>",
                                unsafe_allow_html=True,
                            )

                        with plus_col:

                            if st.button(
                                "+",
                                key=f"menu_plus_{item_id}",
                                use_container_width=True,
                            ):

                                st.session_state.cart[item_id] = (
                                    quantity + 1
                                )

                                st.rerun()

        if displayed_items == 0:

            st.info(
                "No food items found in this category/search."
            )


# ============================================================
# BASKET AND BILL BREAKDOWN
# ============================================================

with right:

    st.markdown(
        '<div class="rb-section-title">'
        '🛒 Your basket'
        '</div>',
        unsafe_allow_html=True,
    )

    st.caption(
        f"{sum(quantity for _, quantity in cart_items)} item(s) · "
        f"{stop_count} restaurant stop(s)"
    )

    with st.container(border=True):

        if not cart_items:

            st.markdown("### Your basket is empty")

            st.write(
                "Start adding food from different restaurants."
            )

            st.markdown(
                """
                <div class="rb-note">
                    🛒 Products selected from different restaurants
                    will appear here.<br>
                    <b>One basket. One coordinated delivery concept.</b>
                </div>
                """,
                unsafe_allow_html=True,
            )

        else:

            for item, quantity in cart_items:

                restaurant = restaurant_by_id[
                    item["restaurant_id"]
                ]

                st.markdown(
                    f"**{item['icon']} {item['name']}**"
                )

                st.caption(restaurant["name"])

                qty_col, minus_col, plus_col = st.columns(
                    [2, 1, 1],
                    vertical_alignment="center",
                )

                with qty_col:

                    st.write(
                        f"₹{item['price'] * quantity:.2f}"
                    )

                with minus_col:

                    if st.button(
                        "−",
                        key=f"minus_{item['id']}",
                        use_container_width=True,
                    ):

                        if quantity <= 1:

                            st.session_state.cart.pop(
                                item["id"],
                                None,
                            )

                        else:

                            st.session_state.cart[item["id"]] = (
                                quantity - 1
                            )

                        st.rerun()

                with plus_col:

                    if st.button(
                        "+",
                        key=f"plus_{item['id']}",
                        use_container_width=True,
                    ):

                        st.session_state.cart[item["id"]] = (
                            quantity + 1
                        )

                        st.rerun()

                st.divider()

            if st.button(
                "Clear basket",
                use_container_width=True,
                key="clear_basket",
            ):

                st.session_state.cart = {}
                st.session_state.checkout_open = False

                st.rerun()

        st.markdown("### Bill details")

        bill_col1, bill_col2 = st.columns([1.5, 1])

        with bill_col1:

            st.write("Food subtotal")
            st.write("Restaurant stops")
            st.write("Base delivery fee")
            st.write("Additional stop fee")
            st.write("Detour fee")

        with bill_col2:

            st.markdown(
                f"""
                <div style="text-align:right">
                    ₹{food_total:.2f}<br>
                    {stop_count}<br>
                    ₹{base_fee:.2f}<br>
                    ₹{extra_stop_fee:.2f}<br>
                    ₹{detour_fee:.2f}
                </div>
                """,
                unsafe_allow_html=True,
            )

        if route_plan["off_route_ids"]:

            with st.expander(
                "🛣️ View route and detour calculation"
            ):

                actual_route_names = [
                    restaurant_by_id[rid]["name"]
                    for rid in route_plan["route_with_detours"]
                ]

                st.write("**Collection route:**")

                st.write(
                    " → ".join(
                        actual_route_names + ["Destination"]
                    )
                )

                st.write(
                    "**Route including selected pickups:**"
                )

                for start, end, distance in route_plan[
                    "route_with_detours_legs"
                ]:

                    st.write(
                        f"{start} → {end}: {distance:.2f} km"
                    )

                st.write(
                    f"Total: "
                    f"{route_plan['distance_with_detours']:.2f} km"
                )

                st.write(
                    "**Reference route excluding off-route stops:**"
                )

                for start, end, distance in route_plan[
                    "route_without_detours_legs"
                ]:

                    st.write(
                        f"{start} → {end}: {distance:.2f} km"
                    )

                st.write(
                    f"Total: "
                    f"{route_plan['distance_without_detours']:.2f} km"
                )

                st.divider()

                st.write(
                    f"**Estimated additional distance:** "
                    f"{detour_km:.2f} km"
                )

                st.write(
                    f"**Detour rate:** ₹{DETOUR_RATE_PER_KM:.2f}/km"
                )

                st.write(
                    f"**Detour charge:** ₹{detour_fee:.2f}"
                )

                st.write("**Off-route restaurants:**")

                for restaurant_id in route_plan["off_route_ids"]:

                    st.write(
                        f"• {restaurant_by_id[restaurant_id]['name']}"
                    )

        elif restaurant_ids:

            st.success(
                "All selected restaurants are within the "
                "prototype's on-route threshold. No detour charge."
            )

        st.divider()

        st.markdown(
            f'<div class="rb-total">'
            f'Total: ₹{total:.2f}'
            f'</div>',
            unsafe_allow_html=True,
        )

        if stop_count:

            st.markdown(
                f"""
                <div class="rb-note" style="margin-top:12px">
                    🛵 <b>One coordinated delivery journey</b><br>
                    Proposed collection from {stop_count}
                    restaurant(s) to one destination.
                </div>
                """,
                unsafe_allow_html=True,
            )

        st.write("")

        if st.button(
            "Proceed to checkout",
            type="primary",
            use_container_width=True,
            disabled=not cart_items,
            key="proceed_checkout",
        ):

            st.session_state.checkout_open = True

            st.rerun()


# ============================================================
# CHECKOUT AND DEMO ORDER CREATION
# ============================================================

if (
    st.session_state.get("checkout_open", False)
    and cart_items
):

    st.divider()

    st.markdown(
        '<div class="rb-section-title">'
        'Confirm your demo order'
        '</div>',
        unsafe_allow_html=True,
    )

    checkout_col, summary_col = st.columns(
        [1.4, 1],
        gap="large",
    )

    with checkout_col:

        st.write(
            f"**Destination:** "
            f"{st.session_state.delivery_location}"
        )

        st.write(
            "**Payment:** Demo only — no payment will be collected."
        )

        st.caption(
            "Confirming creates a simulated order and "
            "tracking timeline only."
        )

    with summary_col:

        st.metric(
            "Payable amount (demo)",
            f"₹{total:.2f}",
        )

        st.caption(
            f"{stop_count} restaurant stop(s)"
        )

    confirm_col, cancel_col = st.columns(2)

    with confirm_col:

        confirm_order = st.button(
            "Confirm demo order",
            type="primary",
            use_container_width=True,
            key="confirm_demo_order",
        )

    with cancel_col:

        cancel_checkout = st.button(
            "Back to basket",
            use_container_width=True,
            key="cancel_checkout",
        )

    if cancel_checkout:

        st.session_state.checkout_open = False

        st.rerun()

    if confirm_order:

        order_lines = []

        for item, quantity in cart_items:

            restaurant = restaurant_by_id[
                item["restaurant_id"]
            ]

            order_lines.append(
                (
                    item["name"],
                    quantity,
                    item["price"] * quantity,
                    restaurant["name"],
                )
            )

        stops = build_order_stops(
            cart_items,
            route_plan,
        )

        if not stops:

            st.error(
                "Your basket is empty. Add an item before confirming."
            )

            st.stop()

        last_stop = stops[-1]

        destination_coords = tuple(destination_point)

        last_restaurant_coords = route_plan[
            "restaurant_coords"
        ][last_stop["restaurant_id"]]

        final_leg_distance = straight_distance_km(
            last_restaurant_coords,
            destination_coords,
        )

        final_leg_minutes = max(
            2,
            round(final_leg_distance * 3),
        )

        total_journey_minutes = (
            last_stop["rider_eta_minutes"]
            + last_stop["stoppage_minutes"]
            + final_leg_minutes
        )

        order_id = (
            "RB"
            + datetime.now().strftime("%H%M%S%f")[-10:]
        )

        order_time = datetime.now().strftime(
            "%d %b %Y, %I:%M %p"
        )

        st.session_state.order_confirmation = {
            "id": order_id,
            "location": st.session_state.delivery_location,
            "time": order_time,
            "total": total,
            "items": order_lines,
        }

        st.session_state.active_order = {
            "id": order_id,
            "location": st.session_state.delivery_location,
            "destination_lat": destination_coords[0],
            "destination_lon": destination_coords[1],
            "destination_point": destination_coords,
            "restaurant_coords": route_plan["restaurant_coords"],
            "created_at": datetime.now(),
            "total": total,
            "status": "Order confirmed (simulation)",
            "simulation": True,
            "simulation_running": True,
            "rider_progress_minutes": 0,
            "stops": stops,
            "final_leg_minutes": final_leg_minutes,
            "total_journey_minutes": total_journey_minutes,
            "detour_km": route_plan["detour_km"],
        }

        st.session_state.cart = {}
        st.session_state.checkout_open = False

        st.rerun()


# ============================================================
# FOOTER
# ============================================================

st.divider()

st.markdown(
    """
    <div style="
        text-align:center;
        color:#777;
        font-size:11px;
        line-height:1.7;
        padding:8px 0 16px;
    ">
        <b style="color:#fc8019">RouteBasket</b>
        · IIT Patna Prototype<br>
        Sample restaurant data, illustrative coordinates
        and proposed delivery charges.<br>
        Demo orders, preparation coordination and rider tracking
        are simulated. No real payment or delivery is initiated.
    </div>
    """,
    unsafe_allow_html=True,
)
