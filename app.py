
import streamlit as st
from datetime import datetime
#import folium
from streamlit_folium import st_folium
from streamlit_autorefresh import st_autorefresh
import math

# ==========================================================
# ROUTEBASKET | CUSTOMER WEB APP - VERSION 2
# ==========================================================

st.set_page_config(
    page_title="RouteBasket | Food, Your Way",
    page_icon="ℛ",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# --------------------------- STYLE -------------------------





st.markdown("""
<style>

/* ===== MAIN THEME ===== */
.stApp,
[data-testid="stAppViewContainer"] {
    background-color: #ffffff !important;
    color: #282c3f !important;
}

/* ===== GENERAL TEXT ===== */
.stApp p,
.stApp label,
.stApp li,
.stApp h1,
.stApp h2,
.stApp h3,
.stApp h4,
.stApp h5,
.stApp h6 {
    color: #282c3f !important;
}

/* ===== HEADER ===== */
header[data-testid="stHeader"] {
    background-color: #ffffff !important;
}

/* ===== SIDEBAR ===== */
[data-testid="stSidebar"] {
    background-color: #fff7f0 !important;
}

/* ===== INPUT BOXES ===== */
.stTextInput input,
.stNumberInput input,
.stTextArea textarea {
    background-color: #ffffff !important;
    color: #282c3f !important;
    -webkit-text-fill-color: #282c3f !important;
    border: 1px solid #d9d9d9 !important;
    border-radius: 8px !important;
}

/* ===== DROPDOWNS ===== */
[data-baseweb="select"] > div {
    background-color: #ffffff !important;
    color: #282c3f !important;
    border-color: #d9d9d9 !important;
}

[data-baseweb="select"] span {
    color: #282c3f !important;
}

/* ===== BUTTONS ===== */
.stButton button {
    background-color: #fc8019 !important;
    color: #ffffff !important;
    border: none !important;
    border-radius: 8px !important;
    font-weight: 600 !important;
    padding: 8px 16px !important;
}

.stButton button p {
    color: #ffffff !important;
}

.stButton button:hover {
    background-color: #e66f0e !important;
}

/* ===== RESTAURANT CARDS ===== */
[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: #ffffff !important;
    border: 1px solid #eeeeee !important;
    border-radius: 12px !important;
}

/* Force readable content inside bordered containers */
[data-testid="stVerticalBlockBorderWrapper"] p,
[data-testid="stVerticalBlockBorderWrapper"] span,
[data-testid="stVerticalBlockBorderWrapper"] strong,
[data-testid="stVerticalBlockBorderWrapper"] label,
[data-testid="stVerticalBlockBorderWrapper"] h1,
[data-testid="stVerticalBlockBorderWrapper"] h2,
[data-testid="stVerticalBlockBorderWrapper"] h3,
[data-testid="stVerticalBlockBorderWrapper"] h4 {
    color: #282c3f !important;
    -webkit-text-fill-color: #282c3f !important;
    opacity: 1 !important;
}

/* ===== EXPANDERS ===== */
[data-testid="stExpander"] {
    background-color: #ffffff !important;
    border: 1px solid #eeeeee !important;
    border-radius: 10px !important;
}

[data-testid="stExpander"] * {
    color: #282c3f !important;
}

/* ===== ALERT BOXES ===== */
div[data-testid="stAlert"] {
    background-color: #fff4e8 !important;
    border: 1px solid #f5b477 !important;
    border-left: 5px solid #fc8019 !important;
    border-radius: 10px !important;
}

div[data-testid="stAlert"] p,
div[data-testid="stAlert"] span,
div[data-testid="stAlert"] strong,
div[data-testid="stAlert"] div {
    color: #282c3f !important;
    -webkit-text-fill-color: #282c3f !important;
    opacity: 1 !important;
}

/* ===== METRICS ===== */
[data-testid="stMetricValue"],
[data-testid="stMetricLabel"] {
    color: #282c3f !important;
}

/* ===== CAPTIONS ===== */
.stCaption {
    color: #686b78 !important;
}

/* ===== PROGRESS BAR ===== */
.stProgress > div > div > div > div {
    background-color: #fc8019 !important;
}

/* ===== DIVIDERS ===== */
hr {
    border-color: #eeeeee !important;
}

/* TEMPORARY BLACK BOX TEST */
[data-testid="stVerticalBlockBorderWrapper"],
[data-testid="stVerticalBlockBorderWrapper"] > div,
[data-testid="stAlert"],
[data-testid="stAlert"] > div {
    background: #ffffff !important;
    background-color: #ffffff !important;
    color: #282c3f !important;
    -webkit-text-fill-color: #282c3f !important;
}

</style>
""", unsafe_allow_html=True)

# --------------------------- DATA -------------------------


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
        "detour_km": 0,
        "icon": "🍕",
        "description": "Pizza, pasta and cheesy favourites",
        "menu": [
            ("I1", "Margherita Pizza", 149, "🍕", "Classic cheese and tomato"),
            ("I2", "Farmhouse Pizza", 219, "🍕", "Loaded with fresh vegetables"),
            ("I3", "Garlic Bread", 89, "🥖", "Toasted garlic bread")
        ]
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
        "detour_km": 0,
        "icon": "🍔",
        "description": "Burgers, fries and crispy snacks",
        "menu": [
            ("I4", "Classic Veg Burger", 99, "🍔", "Crispy patty with fresh veggies"),
            ("I5", "Double Cheese Burger", 159, "🍔", "Double patty and extra cheese"),
            ("I6", "French Fries", 79, "🍟", "Golden and crispy")
        ]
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
        "detour_km": 1.2,
        "icon": "☕",
        "description": "Chai, rolls and Indian snacks",
        "menu": [
            ("I7", "Masala Chai", 20, "☕", "Freshly brewed Indian tea"),
            ("I8", "Paneer Roll", 89, "🌯", "Spiced paneer filling"),
            ("I9", "Samosa", 20, "🥟", "Classic crispy samosa")
        ]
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
        "detour_km": 0,
        "icon": "🍗",
        "description": "Crispy chicken and tasty snacks",
        "menu": [
            ("I10", "Crispy Chicken Burger", 139, "🍔", "Crispy chicken fillet"),
            ("I11", "Chicken Wings", 129, "🍗", "Spicy chicken wings"),
            ("I12", "Popcorn Chicken", 109, "🍗", "Bite-sized crispy chicken")
        ]
    }
]

restaurant_by_id = {r["id"]: r for r in restaurants}

# Estimated preparation time for each product (minutes)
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
    "I12": 10
}

# Restaurant cover photographs
restaurant_images = {
    "R1": "https://images.unsplash.com/photo-1513104890138-7c749659a591?w=600",
    "R2": "https://images.unsplash.com/photo-1568901346375-23c9450c58cd?w=600",
    "R3": "https://images.unsplash.com/photo-1571934811356-5cc061b6821f?w=600",
    "R4": "https://images.unsplash.com/photo-1626082927389-6cd097cdc6ec?w=600"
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
    "I12": "images/I12.jpg"
}



item_by_id = {}

for restaurant in restaurants:
    for item in restaurant["menu"]:
        item_id, name, price, icon, description = item

        item_by_id[item_id] = {
            "id": item_id,
            "name": name,
            "price": price,
            "icon": icon,
            "description": description,
            "restaurant_id": restaurant["id"]
        }



# ------------------------ SESSION STATE -------------------

defaults = {
    "cart": {},
    "selected_restaurant": "R1",
    "delivery_location": "IIT Patna - Hostel Collection Point",
    "search_query": "",
    "cuisine_filter": "All",
    "order_confirmation": None
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# --------------------------- HEADER ----------------------


# ========================== MAIN NAVIGATION ======================

if "app_view" not in st.session_state:
    st.session_state.app_view = "Customer"

nav_left, nav_right = st.columns([1.1, 2])

with nav_left:
    st.markdown(
        '<div class="brand">🍔 RouteBasket</div>',
        unsafe_allow_html=True
    )
    st.markdown(
        '<div class="tagline">Different cravings. Different restaurants. One delivery journey.</div>',
        unsafe_allow_html=True
    )

with nav_right:
    st.write("")

    st.session_state.app_view = st.radio(
        "Choose dashboard",
        ["Customer", "Restaurant", "Delivery Partner"],
        horizontal=True,
        key="main_app_navigation",
        label_visibility="collapsed",
        index=["Customer", "Restaurant", "Delivery Partner"].index(
            st.session_state.app_view
        )
    )

st.divider()

# ========================== CUSTOMER LOCATION ======================

if st.session_state.app_view == "Customer":

    # Apply a map selection before creating the text input
    if "pending_delivery_location" in st.session_state:
        st.session_state.delivery_location = (
            st.session_state.pending_delivery_location
        )
        del st.session_state.pending_delivery_location

    if "destination_lat" not in st.session_state:
        st.session_state.destination_lat = None

    if "destination_lon" not in st.session_state:
        st.session_state.destination_lon = None

    location_col, map_col = st.columns([2, 1])

    with location_col:
        st.text_input(
            "Delivery destination",
            key="delivery_location",
            placeholder="Enter hostel, building or collection point"
        )

    with map_col:
        with st.expander("📍 Select on map"):

            destination_map = folium.Map(
                location=[25.60, 85.10],
                zoom_start=11
            )

            if (
                st.session_state.destination_lat is not None
                and st.session_state.destination_lon is not None
            ):
                folium.Marker(
                    [
                        st.session_state.destination_lat,
                        st.session_state.destination_lon
                    ],
                    tooltip="Your delivery destination",
                    icon=folium.Icon(color="orange", icon="home")
                ).add_to(destination_map)

            map_result = st_folium(
                destination_map,
                height=350,
                width=None,
                key="routebasket_destination_map"
            )

            if map_result and map_result.get("last_clicked"):

                clicked = map_result["last_clicked"]

                new_lat = clicked["lat"]
                new_lon = clicked["lng"]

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
                st.success("Destination selected!")
                st.caption(
                    f"{st.session_state.destination_lat:.5f}, "
                    f"{st.session_state.destination_lon:.5f}"
                )
# ========================== RESTAURANT DASHBOARD ======================

elif st.session_state.app_view == "Restaurant":

    st.title("🏪 Restaurant Dashboard")
    st.caption("Manage incoming orders and restaurant operations.")

    st.info(
        "Your restaurant dashboard is being connected to the "
        "RouteBasket ordering system."
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("New Orders", "0")

    with col2:
        st.metric("Preparing", "0")

    with col3:
        st.metric("Completed", "0")

    st.divider()

    st.subheader("📋 Incoming Orders")
    st.write("New customer orders will appear here.")

    st.stop()


# ========================== DELIVERY PARTNER DASHBOARD ======================

elif st.session_state.app_view == "Delivery Partner":

    st.title("🛵 Delivery Partner Dashboard")
    st.caption("Manage your collection and delivery journey.")

    st.info(
        "Your delivery dashboard will show assigned orders, "
        "restaurant collection points and the final destination."
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Assigned Orders", "0")

    with col2:
        st.metric("Collections", "0")

    with col3:
        st.metric("Deliveries Completed", "0")

    st.divider()

    st.subheader("🗺️ Delivery Journey")
    st.write("Your assigned multi-restaurant delivery route will appear here.")

    st.stop()


# --------------------------- HERO ------------------------

st.markdown("""
<div class="hero">
    <h1>One basket. Multiple cravings.</h1>
    <p>
        Choose your favourite food from different restaurants.
        One delivery partner brings it all together.
    </p>
</div>
""", unsafe_allow_html=True)



# ----------------------- ORDER CONFIRMATION ---------------

if st.session_state.get("order_confirmation"):
    order = st.session_state.order_confirmation
    active = st.session_state.get("active_order")

    st.markdown("## 🎉 Your RouteBasket order is confirmed!")
    st.markdown(
    f"""
    <div style="
        background-color: #fff4e8;
        color: #282c3f;
        padding: 12px;
        border-left: 5px solid #fc8019;
        border-radius: 8px;
        font-weight: 600;">
        Order {order['id']} has been placed successfully.
    </div>
    """,
    unsafe_allow_html=True
)

    if active:
        stops = active["stops"]
        active.setdefault("simulation_running", False)

        progress_minutes = active["rider_progress_minutes"]

        total_journey = active.get(
            "total_journey_minutes",
            max(
                [stop["rider_eta_minutes"] for stop in stops],
                default=0
            ) + 10
        )

        # AUTOMATIC RIDER MOVEMENT
        if active["simulation_running"] and progress_minutes < total_journey:

            st_autorefresh(
                interval=5000,
                key=f"routebasket_live_{active['id']}"
            )

            active["rider_progress_minutes"] = min(
                progress_minutes + 1,
                total_journey
            )

            progress_minutes = active["rider_progress_minutes"]

            if progress_minutes >= total_journey:
                active["simulation_running"] = False

        progress_percent = min(
            progress_minutes / max(total_journey, 1), 1.0
        )

        st.divider()
        st.markdown("### 🚴 Your delivery journey")

        info1, info2, info3 = st.columns(3)

        with info1:
            st.metric("Restaurants", len(stops))

        with info2:
            st.metric("Journey progress", f"{progress_minutes} min")

        with info3:
            st.metric(
                "Estimated delivery",
                f"{max(0, total_journey - progress_minutes)} min"
            )

        st.progress(progress_percent)

        if progress_minutes >= total_journey:
            st.success("🏠 Reached your doorstep!")
        else:
            st.caption(
                f"Estimated time remaining: "
                f"{total_journey - progress_minutes} minutes"
            )

        st.caption(
            "Simulated delivery journey. Each step represents "
            "the delivery partner moving along the route."
        )


        # ROUTE SEQUENCE
        st.divider()
        st.markdown("### 🗺️ Planned collection route")

        
        
        # LIVE ROUTE MAP - IIT PATNA DESTINATION

        destination_point = (25.5330, 84.8510)

        # Illustrative restaurant positions
        demo_offsets = {
            "R1": (0.045, 0.000),  # Pizza Corner - starting point
            "R2": (0.008, 0.000),  # Burger Junction - nearest
            "R3": (0.018, 0.012),  # Chai House - detour
            "R4": (0.030, 0.000)   # Fried Chicken Hub
        }
        restaurant_coords = {}

        for stop in stops:
            rid = stop["restaurant_id"]
            offset = demo_offsets[rid]

            restaurant_coords[rid] = (
                destination_point[0] + offset[0],
                destination_point[1] + offset[1]
            )

        # Farthest selected shop becomes starting point
        farthest_stop = max(
            stops,
            key=lambda x: x["distance_from_customer_km"]
        )

        starting_point = restaurant_coords[
            farthest_stop["restaurant_id"]
        ]

        # Route order: farthest shop first, then remaining shops
        ordered_stops = [farthest_stop] + [
            stop for stop in stops if stop != farthest_stop
        ]

        route_points = [starting_point]

        for stop in ordered_stops:
            point = restaurant_coords[stop["restaurant_id"]]
            if point not in route_points:
                route_points.append(point)

        route_points.append(destination_point)

        route_map = folium.Map(
            location=destination_point,
            zoom_start=13,
            tiles="CartoDB positron"
        )

        folium.PolyLine(
            route_points,
            color="#fc8019",
            weight=5,
            opacity=0.9
        ).add_to(route_map)

        # Restaurant markers
        for index, stop in enumerate(ordered_stops):

            point = restaurant_coords[stop["restaurant_id"]]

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
                    ">{index + 1}</div>
                    """
                )
            ).add_to(route_map)

        # IIT Patna destination
        folium.Marker(
            destination_point,
            tooltip="IIT Patna - Final Destination",
            popup="🏠 IIT Patna",
            icon=folium.DivIcon(
                html='<div style="font-size:30px;">🏠</div>'
            )
        ).add_to(route_map)

        # Rider current position along the route
        total_progress = max(total_journey, 1)
        progress_fraction = min(
            progress_minutes / total_progress, 1
        )

        segment_count = len(route_points) - 1
        scaled_progress = progress_fraction * segment_count

        segment_index = min(
            int(scaled_progress),
            segment_count - 1
        )

        segment_fraction = scaled_progress - segment_index

        p1 = route_points[segment_index]
        p2 = route_points[segment_index + 1]

        rider_position = (
            p1[0] + (p2[0] - p1[0]) * segment_fraction,
            p1[1] + (p2[1] - p1[1]) * segment_fraction
        )

        folium.Marker(
            rider_position,
            tooltip="Delivery Partner",
            icon=folium.DivIcon(
                html='<div style="font-size:30px;">🚴</div>'
            )
        ).add_to(route_map)

        st_folium(
            route_map,
            width=None,
            height=430,
            key=f"routebasket_tracking_map_{active['id']}"
        )

        st.caption(
            "🚴 Delivery partner  |  🟠 Restaurant stops  |  🏠 IIT Patna"
        )


        for index, stop in enumerate(stops):

            if progress_minutes >= stop["rider_eta_minutes"]:
                route_status = "✅ Collected"
            elif progress_minutes >= stop["prep_start_after_minutes"]:
                route_status = "🚴 Rider approaching"
            else:
                route_status = "⏳ Upcoming stop"

            with st.container(border=True):
                st.markdown(
                    f"**{index + 1}. {stop['restaurant_name']}**"
                )

                st.write(
                    f"Distance from destination: "
                    f"{stop['distance_from_customer_km']} km"
                )

                st.write(
                    f"Travel from previous point: "
                    f"{stop['travel_from_previous_km']} km "
                    f"({stop['travel_from_previous_minutes']} min)"
                )

                st.write(
                    f"Collection stoppage: "
                    f"{stop['stoppage_minutes']} minutes"
                )

                if stop["detour_km"] > 0:
                    st.warning(
                        f"Detour restaurant: extra "
                        f"{stop['detour_km']} km included."
                    )

                st.caption(route_status)

        st.markdown("**🏠 Final destination: Customer doorstep**")
        st.write(
            f"Final travel time: {active['final_leg_minutes']} minutes"
        )

        # PREPARATION COORDINATION
        st.divider()
        st.markdown("### 🍳 Smart preparation coordination")

        for index, stop in enumerate(stops):

            rider_eta = stop["rider_eta_minutes"]
            prep_start = stop["prep_start_after_minutes"]
            prep_duration = stop["prep_minutes"]
            prep_ready = prep_start + prep_duration

            if progress_minutes < prep_start:
                status = "Scheduled"
                status_color = "🟠"
                instruction = (
                    f"Start preparation in "
                    f"{prep_start - progress_minutes} minutes"
                )

            elif progress_minutes < prep_ready:
                status = "Preparing"
                status_color = "🟡"
                instruction = (
                    f"Food preparation underway. "
                    f"{prep_ready - progress_minutes} minutes remaining"
                )

            elif progress_minutes < rider_eta:
                status = "Ready for pickup"
                status_color = "🟢"
                instruction = "Food is ready. Waiting for delivery partner."

            else:
                status = "Collected"
                status_color = "✅"
                instruction = "Delivery partner has collected this order."
                stop["collected"] = True

            with st.container(border=True):

                st.markdown(
                    f"#### {index + 1}. {stop['restaurant_name']}"
                )

                st.write(
                    f"**Rider arrival:** {rider_eta} minutes"
                )

                st.write(
                    f"**Preparation duration:** {prep_duration} minutes"
                )

                st.write(
                    f"**Preparation starts:** {prep_start} minutes"
                )

                st.write(
                    f"**Preparation ready:** {prep_ready} minutes"
                )

                st.write(
                    "**Calculation:** Rider arrival − preparation "
                    "duration − 2-minute buffer"
                )

                st.markdown(f"### {status_color} {status}")
                st.info(instruction)

                st.caption("Products and preparation estimates:")

                for food in stop["items"]:
                    st.write(
                        f"• {food['name']} × {food['quantity']} "
                        f"— {food['prep_minutes']} min preparation"
                    )

        # FINAL DESTINATION
        st.divider()
        st.markdown("### 🏠 Final delivery destination")

        st.write(f"**Delivering to:** {active['location']}")

        if progress_minutes >= total_journey:
            st.success(
                "🏠 Reached your doorstep! "
                "Your RouteBasket journey is complete."
            )
        else:
            st.info(
                "Your delivery partner will collect all restaurant "
                "orders and deliver them to this single destination."
            )

    else:
        st.warning(
            "This is an older order without a tracking record. "
            "Place a new order to use live coordination."
        )

    with st.expander("View complete order details"):

        st.write(f"**Order ID:** {order['id']}")
        st.write(f"**Total:** ₹{order['total']}")
        st.write(f"**Order time:** {order['time']}")

        for name, quantity, amount, restaurant_name in order["items"]:
            st.write(
                f"• {name} × {quantity} — ₹{amount} "
                f"({restaurant_name})"
            )

    if st.button("Start a new order", type="secondary"):
        st.session_state.order_confirmation = None
        st.session_state.active_order = None
        st.rerun()

    st.stop()





# ---------------------- SEARCH AND FILTERS ----------------

st.markdown(
    '<div class="section-heading">Find what you are craving</div>',
    unsafe_allow_html=True
)

search_col, cuisine_col = st.columns([3, 1])

with search_col:
    search_query = st.text_input(
        "Search food or restaurant",
        key="search_query",
        placeholder="Try pizza, burger, chai, fries..."
    )

with cuisine_col:
    cuisine_filter = st.selectbox(
        "Cuisine",
        ["All", "Italian", "Fast Food", "Indian"],
        key="cuisine_filter"
    )


# ---------------------- FILTER RESTAURANTS -----------------

visible_restaurants = []

for restaurant in restaurants:
    cuisine_ok = (
        cuisine_filter == "All"
        or restaurant["cuisine"] == cuisine_filter
    )

    searchable = (
        restaurant["name"] + " " +
        restaurant["cuisine"] + " " +
        restaurant["description"] + " " +
        " ".join(item[1] + " " + item[4] for item in restaurant["menu"])
    ).lower()

    search_ok = not search_query or search_query.lower() in searchable

    if cuisine_ok and search_ok:
        visible_restaurants.append(restaurant)


# -------------------------- MAIN LAYOUT --------------------

left, right = st.columns([1.8, 1], gap="large")



# ========================== LEFT SIDE ======================

# Control whether the customer is viewing the restaurant list or a restaurant page
if "show_restaurant_menu" not in st.session_state:
    st.session_state.show_restaurant_menu = False

with left:

    # ================= RESTAURANT LIST PAGE =================

    if not st.session_state.show_restaurant_menu:

        st.markdown(
            '<div class="section-heading">Restaurants near your route</div>',
            unsafe_allow_html=True
        )

        if not visible_restaurants:
            st.info("No restaurants found. Try another search.")

        else:
            for restaurant in visible_restaurants:

                with st.container(border=True):

                    image_col, card_col, action_col = st.columns(
                        [1.2, 3.5, 1.3]
                    )

                    with image_col:
                        st.image(
                            restaurant_images[restaurant["id"]],
                            use_container_width=True
                        )

                    with card_col:
                        st.markdown(f"**{restaurant['name']}**")
                        st.caption(restaurant["description"])

                        st.caption(
                            f"⭐ {restaurant['rating']} · {restaurant['time']}"
                        )

                        if restaurant["route_type"] == "on":
                            st.markdown(
                                '<span class="route-on">✓ ON YOUR ROUTE</span>',
                                unsafe_allow_html=True
                            )
                        else:
                            st.markdown(
                                '<span class="route-detour">↗ DETOUR</span>',
                                unsafe_allow_html=True
                            )

                    with action_col:
                        st.write("")

                        if st.button(
                            "Open menu",
                            key=f"open_{restaurant['id']}",
                            type="primary",
                            use_container_width=True
                        ):
                            st.session_state.selected_restaurant = restaurant["id"]
                            st.session_state.show_restaurant_menu = True
                            st.rerun()

    
    # ================= RESTAURANT DETAIL PAGE =================

    else:

        selected_id = st.session_state.selected_restaurant
        selected_restaurant = restaurant_by_id[selected_id]

        # Back button
        if st.button("← Back to restaurants"):
            st.session_state.show_restaurant_menu = False
            st.rerun()

        st.divider()

        # Restaurant header
        header_image, header_info = st.columns([1.3, 2.7])

        with header_image:
            st.image(
                restaurant_images[selected_id],
                use_container_width=True
            )

        with header_info:
            st.markdown(
                f'<div class="section-heading">{selected_restaurant["name"]}</div>',
                unsafe_allow_html=True
            )

            st.caption(selected_restaurant["description"])

            st.markdown(
                f"⭐ **{selected_restaurant['rating']}**  ·  "
                f"🕒 **{selected_restaurant['time']}**"
            )

            if selected_restaurant["route_type"] == "on":
                st.markdown(
                    '<span class="route-on">✓ ON YOUR ROUTE</span>',
                    unsafe_allow_html=True
                )
            else:
                st.markdown(
                    '<span class="route-detour">↗ DETOUR</span>',
                    unsafe_allow_html=True
                )

        st.divider()

        # Menu heading
        st.markdown(
            '<div class="section-heading">Explore Menu</div>',
            unsafe_allow_html=True
        )

        st.caption(
            "Choose your favourites. Your basket stays safe when you switch restaurants."
        )

        # Automatically organise menu items into categories
        def get_food_category(food_name):

            food = food_name.lower()

            if any(word in food for word in ["pizza"]):
                return "Pizza"

            elif any(word in food for word in ["burger"]):
                return "Burgers"

            elif any(word in food for word in ["drink", "chai", "tea", "coffee", "juice"]):
                return "Beverages"

            elif any(word in food for word in ["fries", "garlic bread", "sides"]):
                return "Sides"

            elif any(word in food for word in ["roll", "wrap"]):
                return "Rolls & Wraps"

            elif any(word in food for word in ["chicken", "wings", "strips"]):
                return "Chicken"

            elif any(word in food for word in ["samosa", "snack"]):
                return "Snacks"

            else:
                return "Other"

        # Get categories available in this restaurant
        categories = ["All"]

        for item in selected_restaurant["menu"]:
            category = get_food_category(item[1])

            if category not in categories:
                categories.append(category)

        # Category selector
        selected_category = st.radio(
            "Menu categories",
            categories,
            horizontal=True,
            key=f"category_{selected_id}",
            label_visibility="collapsed"
        )

        st.divider()

        # Display filtered menu
        displayed_items = 0

        for item in selected_restaurant["menu"]:

            item_id, name, price, icon, description = item

            item_category = get_food_category(name)

            # Category filter
            if selected_category != "All" and item_category != selected_category:
                continue

            # Search filter
            if search_query and search_query.lower() not in (
                name + " " + description + " " +
                selected_restaurant["name"]
            ).lower():
                continue

            displayed_items += 1

            with st.container(border=True):

                image_col, details_col, price_col, button_col = st.columns(
                    [1.2, 3.5, 1, 1.5]
                )

                with image_col:
                    st.image(
                        food_images.get(
                            item_id,
                            restaurant_images[selected_id]
                        ),
                        use_container_width=True
                    )

                with details_col:
                    st.markdown(f"**{name}**")
                    st.caption(description)

                with price_col:
                    st.markdown(f"**₹{price}**")


                with button_col:

                    quantity = st.session_state.cart.get(item_id, 0)

                    if quantity == 0:

                        if st.button(
                            "＋ Add",
                            key=f"add_{item_id}",
                            type="primary",
                            use_container_width=True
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
                                use_container_width=True
                            ):
                                if quantity <= 1:
                                    del st.session_state.cart[item_id]
                                else:
                                    st.session_state.cart[item_id] = quantity - 1

                                st.rerun()

                        with qty_col:
                            st.markdown(
                                f"<div style='text-align:center; padding-top:7px; "
                                f"font-weight:bold'>{quantity}</div>",
                                unsafe_allow_html=True
                            )

                        with plus_col:
                            if st.button(
                                "+",
                                key=f"menu_plus_{item_id}",
                                use_container_width=True
                            ):
                                st.session_state.cart[item_id] = quantity + 1
                                st.rerun()


        if displayed_items == 0:
            st.info("No food items found in this category.")


# ========================== RIGHT SIDE =====================

with right:

    cart = st.session_state.cart

    cart_items = [
        (item_by_id[item_id], quantity)
        for item_id, quantity in cart.items()
        if quantity > 0
    ]

    restaurant_ids = {
        item["restaurant_id"] for item, quantity in cart_items
    }

    stop_count = len(restaurant_ids)

        # Calculate food subtotal
    food_total = sum(
        item["price"] * quantity
        for item, quantity in cart_items
    )

    # Route coordinates - same as the tracking map
    destination_point = (25.5330, 84.8510)

    demo_offsets = {
        "R1": (0.045, 0.000),
        "R2": (0.008, 0.000),
        "R3": (0.018, 0.012),
        "R4": (0.030, 0.000)
    }

    restaurant_coords = {
        rid: (
            destination_point[0] + offset[0],
            destination_point[1] + offset[1]
        )
        for rid, offset in demo_offsets.items()
    }

    # Calculate straight-line distance between two coordinates
    def straight_distance_km(point1, point2):

        lat1, lon1 = map(math.radians, point1)
        lat2, lon2 = map(math.radians, point2)

        dlat = lat2 - lat1
        dlon = lon2 - lon1

        a = (
            math.sin(dlat / 2) ** 2
            + math.cos(lat1) * math.cos(lat2)
            * math.sin(dlon / 2) ** 2
        )

        return 6371 * 2 * math.atan2(
            math.sqrt(a),
            math.sqrt(1 - a)
        )

    # Identify farthest selected restaurant
    farthest_selected_id = (
        max(
            restaurant_ids,
            key=lambda rid:
                restaurant_by_id[rid]["distance_from_customer_km"]
        )
        if restaurant_ids else None
    )

        # Default detour values
    detour_restaurant_id = None
    detour_restaurant_ids = []
    detour_km = 0.0
    detour_fee = 0.0

    route_with_detours = []
    route_without_detours = []

    # Calculate total distance of a route
    def calculate_route_distance(route_ids):

        points = [restaurant_coords[rid] for rid in route_ids]
        points.append(destination_point)

        return sum(
            straight_distance_km(points[i], points[i + 1])
            for i in range(len(points) - 1)
        )

    # Calculate distance from direct route
    def distance_from_direct_route(point, start, end):

        reference_lat = (start[0] + end[0]) / 2

        end_x = (
            (end[1] - start[1]) * 111.32
            * math.cos(math.radians(reference_lat))
        )
        end_y = (end[0] - start[0]) * 111.32

        point_x = (
            (point[1] - start[1]) * 111.32
            * math.cos(math.radians(reference_lat))
        )
        point_y = (point[0] - start[0]) * 111.32

        line_length_squared = end_x**2 + end_y**2

        if line_length_squared == 0:
            return 0, math.sqrt(point_x**2 + point_y**2)

        position = (
            point_x * end_x + point_y * end_y
        ) / line_length_squared

        position = max(0, min(1, position))

        nearest_x = position * end_x
        nearest_y = position * end_y

        distance = math.sqrt(
            (point_x - nearest_x)**2
            + (point_y - nearest_y)**2
        )

        return position, distance

    # Calculate route for selected restaurants
    if restaurant_ids:

        # Farthest restaurant becomes starting point
        starting_id = max(
            restaurant_ids,
            key=lambda rid: restaurant_by_id[rid]["distance_from_customer_km"]
        )

        starting_point = restaurant_coords[starting_id]

        on_route_ids = []
        off_route_ids = []
        projected_positions = {}

        for rid in restaurant_ids:

            if rid == starting_id:
                continue

            position, distance = distance_from_direct_route(
                restaurant_coords[rid],
                starting_point,
                destination_point
            )

            projected_positions[rid] = position

            if distance <= 0.35:
                on_route_ids.append(rid)
            else:
                off_route_ids.append(rid)

        # Arrange stops along the direct route
        on_route_ids.sort(
            key=lambda rid: projected_positions[rid]
        )

        off_route_ids.sort(
            key=lambda rid: projected_positions[rid]
        )

        remaining_ids = sorted(
            on_route_ids + off_route_ids,
            key=lambda rid: projected_positions[rid]
        )

        # Actual route includes all restaurants
        route_with_detours = [starting_id] + remaining_ids

        # Direct route excludes detour restaurants
        route_without_detours = [starting_id] + on_route_ids

        detour_restaurant_ids = off_route_ids

        detour_km = max(
            0,
            calculate_route_distance(route_with_detours)
            - calculate_route_distance(route_without_detours)
        )

        detour_fee = round(detour_km * 10, 2)

        detour_restaurant_id = (
            off_route_ids[0] if off_route_ids else None
        )
                # Prepare route legs for Bill details display
        def get_route_legs(route_ids):

            points = route_ids + ["DESTINATION"]
            legs = []

            for i in range(len(points) - 1):

                start_id = points[i]
                end_id = points[i + 1]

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
                    "IIT Patna"
                    if start_id == "DESTINATION"
                    else restaurant_by_id[start_id]["name"]
                )

                end_name = (
                    "IIT Patna"
                    if end_id == "DESTINATION"
                    else restaurant_by_id[end_id]["name"]
                )

                distance = straight_distance_km(
                    start_point, end_point
                )

                legs.append((start_name, end_name, distance))

            return legs

        route_with_detours_legs = get_route_legs(route_with_detours)
        route_without_detours_legs = get_route_legs(route_without_detours)

        distance_via_detours_km = calculate_route_distance(route_with_detours)
        direct_distance_km = calculate_route_distance(route_without_detours)

    # Illustrative prototype pricing
    base_fee = 25 if stop_count > 0 else 0
    extra_stop_fee = max(0, stop_count - 1) * 8

    delivery_fee = round(
        base_fee + extra_stop_fee + detour_fee,
        2
    )

    total = round(food_total + delivery_fee, 2)

    st.markdown(
        '<div class="basket-title">🛒 Your basket</div>',
        unsafe_allow_html=True
    )

    st.caption(
        f"{sum(q for _, q in cart_items)} item(s) · "
        f"{stop_count} restaurant stop(s)"
    )

    with st.container(border=True):

        if not cart_items:
            st.markdown("### Your basket is empty")
            st.write("Start adding food from different restaurants.")

            st.markdown("""
    <div style="
        background: #fff1e5;
        border: 1px solid #ffd4b5;
        border-radius: 10px;
        padding: 15px;
        color: #8b460c;
        font-size: 13px;
        line-height: 1.6;
    ">
        🛒 Your selected items from different restaurants
        will appear together here.<br>
        <b>One basket. One delivery partner.</b>
    </div>
    """, unsafe_allow_html=True)
        else:
            for item, quantity in cart_items:
                restaurant = restaurant_by_id[item["restaurant_id"]]

                st.markdown(
                    f"**{item['icon']} {item['name']}**"
                )
                st.caption(restaurant["name"])

                qty_col, minus_col, plus_col = st.columns([2, 1, 1])

                with qty_col:
                    st.write(
                        f"₹{item['price'] * quantity}"
                    )

                with minus_col:
                    if st.button(
                        "−",
                        key=f"minus_{item['id']}",
                        use_container_width=True
                    ):
                        if quantity <= 1:
                            del st.session_state.cart[item["id"]]
                        else:
                            st.session_state.cart[item["id"]] = quantity - 1
                        st.rerun()

                with plus_col:
                    if st.button(
                        "+",
                        key=f"plus_{item['id']}",
                        use_container_width=True
                    ):
                        st.session_state.cart[item["id"]] = quantity + 1
                        st.rerun()

                st.divider()

            if st.button(
                "Clear basket",
                use_container_width=True
            ):
                st.session_state.cart = {}
                st.rerun()

        st.markdown("### Bill details")

        st.write(f"Food subtotal: ₹{food_total}")
        st.write(f"Restaurant stops: {stop_count}")
        st.write(f"Base delivery fee: ₹{base_fee}")
        st.write(f"Additional stop fee: ₹{extra_stop_fee}")
        st.write(f"Detour fee: ₹{detour_fee:.2f}")

        if detour_restaurant_id:

            st.markdown("#### 🛣️ Detour calculation")

            route_names = [
                restaurant_by_id[rid]["name"]
                for rid in route_with_detours
            ]

            st.write("**Actual collection route:**")
            st.write(" → ".join(route_names + ["IIT Patna"]))

            st.write("**Route with detours:**")

            for start, end, distance in route_with_detours_legs:
                st.write(
                    f"{start} → {end}: {distance:.2f} km"
                )

            st.write(
                f"Total distance: {distance_via_detours_km:.2f} km"
            )

            st.write("**Route without detours:**")

            for start, end, distance in route_without_detours_legs:
                st.write(
                    f"{start} → {end}: {distance:.2f} km"
                )

            st.write(
                f"Direct route distance: {direct_distance_km:.2f} km"
            )

            st.divider()

            st.write(f"**Extra distance:** {detour_km:.2f} km")
            st.write("**Detour rate:** ₹10/km")
            st.write(f"**Additional charge: ₹{detour_fee:.2f}**")

            st.write("**Restaurants requiring detours:**")

            for rid in detour_restaurant_ids:
                st.write(f"• {restaurant_by_id[rid]['name']}")

        elif restaurant_ids:

            st.success(
                "All selected restaurants are on the direct route. "
                "No detour charge."
            )
        st.divider()

        st.markdown(
            f"<h2 style='color:#252525'>Total: ₹{total}</h2>",
            unsafe_allow_html=True
        )

        if stop_count:
            st.markdown(
                f"""
                <div class="basket-note">
                    🚴 <b>One delivery partner</b><br>
                    One journey to collect from {stop_count}
                    restaurant(s) and deliver to your destination.
                </div>
                """,
                unsafe_allow_html=True
            )

        st.write("")

        if st.button(
            "Proceed to checkout",
            type="primary",
            use_container_width=True,
            disabled=not cart_items
        ):
            st.session_state.checkout_open = True

        


if st.session_state.get("checkout_open", False) and cart_items:
    st.markdown("### Confirm your order")

    st.write(
        f"**Destination:** {st.session_state.delivery_location}"
    )
    st.write(f"**Payable amount (demo):** ₹{total}")

    if st.button(
        "Confirm demo order",
        type="primary",
        use_container_width=True
    ):
        order_lines = []
        restaurant_stops = {}

        # Group selected products by restaurant
        for item, quantity in cart_items:
            restaurant = restaurant_by_id[item["restaurant_id"]]

            order_lines.append((
                item["name"],
                quantity,
                item["price"] * quantity,
                restaurant["name"]
            ))

            restaurant_id = item["restaurant_id"]

            if restaurant_id not in restaurant_stops:
                restaurant_stops[restaurant_id] = {
                    "restaurant_id": restaurant_id,
                    "restaurant_name": restaurant["name"],
                    "items": [],
                    "prep_minutes": 0,
                    "rider_eta_minutes": 0,
                    "prep_start_after_minutes": 0,
                    "stoppage_minutes": 2,
                    "distance_from_customer_km":
                        restaurant["distance_from_customer_km"],
                    "detour_km": (
    detour_km
    if restaurant_id == detour_restaurant_id
    else 0
),
                    "travel_from_previous_km": 0,
                    "travel_from_previous_minutes": 0,
                    "status": "Scheduled",
                    "collected": False
                }

            # Store individual product preparation time
            restaurant_stops[restaurant_id]["items"].append({
                "name": item["name"],
                "quantity": quantity,
                "prep_minutes": product_prep_times[item["id"]]
            })

        # Calculate preparation duration for each restaurant.
        # Products are assumed to be prepared in parallel,
        # with 2 extra minutes for each additional product type.
        for stop in restaurant_stops.values():
            product_times = [
                food["prep_minutes"] for food in stop["items"]
            ]

            stop["prep_minutes"] = (
                max(product_times, default=8)
                + max(0, len(product_times) - 1) * 2
            )

        # Sort restaurants from farthest to nearest customer.
        # This creates the planned collection sequence.
        sorted_stops = sorted(
            restaurant_stops.values(),
            key=lambda stop: stop["distance_from_customer_km"],
            reverse=True
        )

        # Calculate rider arrival times and preparation schedules.
        previous_stop = None

        for index, stop in enumerate(sorted_stops):

            if index == 0:
                # Illustrative rider mobilisation and first arrival time.
                rider_eta = max(
                    12,
                    stop["prep_minutes"] + 2
                )

                travel_distance = stop["distance_from_customer_km"]
                travel_minutes = rider_eta

            else:
                # Estimate road travel between consecutive stops
                distance_difference = abs(
                    previous_stop["distance_from_customer_km"]
                    - stop["distance_from_customer_km"]
                )

                # Add extra distance for an off-route restaurant
                travel_distance = (
                    distance_difference + stop["detour_km"]
                )

                travel_minutes = max(
                    2,
                    round(travel_distance * 3)
                )

                rider_eta = (
                    previous_stop["rider_eta_minutes"]
                    + previous_stop["stoppage_minutes"]
                    + travel_minutes
                )

            stop["rider_eta_minutes"] = rider_eta
            stop["travel_from_previous_km"] = round(
                travel_distance, 1
            )
            stop["travel_from_previous_minutes"] = travel_minutes

            # Start preparation so food is ready 2 minutes
            # before the delivery partner reaches the restaurant.
            stop["prep_start_after_minutes"] = max(
                0,
                rider_eta - stop["prep_minutes"] - 2
            )

            previous_stop = stop

        # Calculate the final journey from the last restaurant
        # to the customer's doorstep.
        last_stop = sorted_stops[-1]

        final_leg_minutes = max(
            2,
            round(last_stop["distance_from_customer_km"] * 3)
        )

        total_journey_minutes = (
            last_stop["rider_eta_minutes"]
            + last_stop["stoppage_minutes"]
            + final_leg_minutes
        )

        order_id = "RB" + datetime.now().strftime("%H%M%S")

        # Preserve existing order confirmation
        st.session_state.order_confirmation = {
            "id": order_id,
            "location": st.session_state.delivery_location,
            "time": datetime.now().strftime("%d %b %Y, %I:%M %p"),
            "total": total,
            "items": order_lines
        }

        # Shared data for tracking and dashboards
        st.session_state.active_order = {
            "id": order_id,
            "location": st.session_state.delivery_location,
            "destination_lat": st.session_state.get("destination_lat"),
            "destination_lon": st.session_state.get("destination_lon"),
            "created_at": datetime.now(),
            "total": total,
            "status": "Order confirmed",
            "simulation": True,
            "simulation_running": True,
            "rider_progress_minutes": 0,
            "stops": sorted_stops,
            "final_leg_minutes": final_leg_minutes,
            "total_journey_minutes": total_journey_minutes
        }

        st.session_state.cart = {}
        st.session_state.checkout_open = False
        st.rerun()


# ---------------------------- FOOTER -----------------------

st.divider()

st.markdown(
    """
    <div style="text-align:center; color:#777777; font-size:11px">
        <b style="color:#fc8019">RouteBasket</b> · IIT Patna Prototype<br>
        Sample restaurant data and illustrative delivery charges.
        No real payment or delivery is initiated.
    </div>
    """,
    unsafe_allow_html=True
)
