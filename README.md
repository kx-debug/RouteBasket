# RouteBasket
Multi-restaurant coordinated food delivery prototype

Different cravings. Different restaurants. One coordinated delivery journey.
RouteBasket is a multi-restaurant food-ordering and coordinated-delivery prototype built around a simple campus use case: students may want food from different restaurants but share the same final destination, such as a hostel or campus accommodation.

The prototype demonstrates how those selections can be brought into one basket, represented as a multi-stop collection journey, and followed through a simulated delivery-tracking experience.
<p align="center">
  <a href="https://routebasket-g3k5mvlsuaig3vzsn6rrb9.streamlit.app/"><strong>🚀 Open the Prototype</strong></a>
  &nbsp; · &nbsp;
  <a href="https://github.com/kx-debug/RouteBasket"><strong>View Source Code</strong></a>
</p><p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white" alt="Python 3.10+" />
  <img src="https://img.shields.io/badge/Framework-Streamlit-FF4B4B?logo=streamlit&logoColor=white" alt="Streamlit" />
  <img src="https://img.shields.io/badge/Maps-Folium-4CAF50" alt="Folium" />
  <img src="https://img.shields.io/badge/Project-Prototype-orange" alt="Prototype" />
</p>1. The Problem
A group of students staying in the same hostel may want food from different restaurants. With conventional independent orders, each restaurant order can create a separate checkout and delivery journey. This may mean repeated delivery charges, separate arrivals, and additional coordination for customers.

RouteBasket explores a different operating model:
Let customers combine food selections from multiple restaurants while coordinating the restaurant collections into one delivery journey to a shared destination.

The concept is designed around three principles:
- Choice: Customers can select food from more than one restaurant.
- Coordination: Selected restaurants are represented as collection stops on one journey.
- Transparency: Additional stops and detours can be recognised in a proposed pricing model.
2. What the Prototype Demonstrates
The current application is a functional, browser-based demonstration of the customer ordering journey and a simulated multi-stop delivery experience.
Area	Prototype capability
Restaurant discovery	Sample restaurant catalogue with cuisine categories, ratings and descriptions
Search and filtering	Search restaurants or menu items and filter by cuisine
Menu selection	Food items, images, descriptions and sample prices
Combined basket	Add items associated with different restaurants to one cart
Delivery destination	Enter a destination or select a point on the map
Order confirmation	Create an order confirmation within the application session
Route visualisation	Display restaurant collection points, a route line and a destination on a Folium map
Delivery tracking	Simulate rider progress, journey time and remaining ETA
Preparation coordination	Display estimated product preparation times and simulated preparation states
Sample catalogue
The demonstration includes four sample restaurants and twelve sample menu items:
- Pizza Corner — pizza and sides
- Burger Junction — burgers and fries
- The Chai House — chai and Indian snacks
- Fried Chicken Hub — chicken burgers and snacks
Restaurant names, ratings, menu prices, preparation estimates and location data are illustrative prototype data. They are not live restaurant listings or verified commercial information.
3. How the Customer Journey Works
1. Choose a destination — enter a delivery location or select a point using the map control.
2. Discover restaurants — browse the sample restaurant list, search by name or food, and filter by cuisine.
3. Select food — open restaurant menus and add the desired items to the basket.
4. Build one basket — combine items associated with multiple restaurants in a single customer flow.
5. Confirm the order — submit the selections and view the order confirmation.
6. Follow the simulated journey — view the planned collection route, restaurant stops, preparation states, progress and estimated remaining time.
4. Route Planning: Current Prototype Logic
The route visualisation demonstrates the idea of collecting orders from multiple restaurants before travelling to one destination. The implementation in the current repository is intentionally simplified and uses demonstration data.

The current route-building sequence is:
1. Read the selected restaurant stops associated with the order.
2. Use the configured distance_from_customer_km values to identify the farthest selected restaurant.
3. Place that restaurant first in the collection sequence.
4. Append the remaining selected stops in their existing order.
5. Plot the restaurant points and final destination on a Folium map and draw a connecting route line.
The sample restaurant positions are generated using configured coordinate offsets around a fixed IIT Patna destination coordinate. The restaurant route labels and detour values are also part of the sample data.

Important implementation note: the current code does not yet calculate a globally optimal route, dynamically classify each stop using a perpendicular-distance threshold, or use live road-network directions. The route map is a visual simulation of the proposed multi-stop journey, not a navigation or dispatch engine.
Intended next-stage route intelligence
A production-oriented version could extend this logic with:
- Road-network distance and travel-time calculations.
- Dynamic on-route and off-route classification.
- Stop-order optimisation based on total travel time, not only distance from the destination.
- Live traffic and delivery-partner availability.
- Restaurant acceptance, preparation readiness and waiting-time estimates.
- Detour-aware pricing and delivery-partner compensation rules.
5. Preparation Coordination and Tracking Simulation
The prototype assigns estimated preparation durations to individual menu items. During the simulated journey, the application presents restaurant-level preparation states such as:
- Scheduled — preparation has not started.
- Preparing — the estimated preparation window is in progress.
- Ready for pickup — the sample order is ready before the simulated rider arrival.
- Collected — the simulated rider has reached the collection point.
The preparation schedule uses the estimated rider arrival, estimated preparation duration and a two-minute buffer as inputs. These are demonstration estimates, not live kitchen signals.

The tracking experience uses Streamlit auto-refresh. While the simulation is running, the interface refreshes every five seconds and advances the simulated journey clock by one minute per refresh. A marker is displayed moving along the plotted route.

This is simulated tracking. The prototype is not connected to a real delivery partner, GPS device, restaurant order-management system or live ETA service.
6. Proposed Pricing Concept — Not Yet a Live Delivery-Fee Integration
The RouteBasket business concept proposes a transparent fee structure that recognises the extra collection work associated with additional restaurant stops and detours:
Component	Proposed amount
Base delivery charge	₹25
Each additional restaurant stop	₹8
Additional detour distance	₹10 per km
For one or more restaurant stops, the proposed formula is:
\[
\text{Delivery Fee} = 25 + 8(N - 1) + 10D
\]
Where:
- N = number of restaurant stops.
- D = additional detour distance in kilometres.
For example, with three restaurant stops and an illustrative 1.2 km detour:
\[
25 + 8(3 - 1) + 10(1.2) = ₹53
\]
These values are concept assumptions for discussion, not verified Swiggy delivery economics, actual rider payouts or guaranteed customer savings. The fee formula and payout allocation should be treated as a proposed business model, not as a confirmed live pricing integration in this repository.
7. Technology Stack
Technology	Role
Python	Application logic and prototype data handling
Streamlit	Interactive web application and session-based user interface
Folium	Interactive map and route visualisation
Streamlit-Folium	Embedding Folium maps in Streamlit
Streamlit-Autorefresh	Periodic refresh for the tracking simulation
GitHub	Source-code repository and version control
Streamlit Community Cloud	Browser-based prototype deployment
8. Run Locally
Prerequisites
- Python 3.10 or newer recommended.
- Git.
- pip package installer.
1. Clone the repository
git clone https://github.com/kx-debug/RouteBasket.git
cd RouteBasket
2. Create and activate a virtual environment
Windows (PowerShell):
python -m venv .venv
.venv\Scripts\Activate.ps1
Windows (Command Prompt):
python -m venv .venv
.venv\Scripts\activate
macOS / Linux:
python3 -m venv .venv
source .venv/bin/activate
3. Install dependencies
python -m pip install --upgrade pip
pip install -r requirements.txt
4. Launch the application
streamlit run app.py
Streamlit will print a local URL in the terminal, typically:
http://localhost:8501
Open that address in your browser.
9. Repository Structure
RouteBasket/
│
├── app.py                 # Streamlit application and prototype logic
├── requirements.txt       # Python dependencies
├── images/                # Sample food-item images
└── README.md              # Project documentation
10. Current Scope and Limitations
RouteBasket is a prototype for communicating and testing a product concept. It is not a production-ready delivery platform.
Component	Current status	Not yet included
Customer ordering flow	Demonstrated in the app	Production payments, authentication and persistent order storage
Restaurant catalogue	Sample data	Live restaurant/menu APIs and availability
Route map	Illustrative coordinates and route line	Road-network routing, traffic and turn-by-turn navigation
Stop sequencing	Farthest configured stop first, then remaining stops	Global route optimisation and dynamic dispatch
Preparation coordination	Estimated times and simulated states	Live kitchen status and restaurant notifications
Delivery tracking	Simulated marker and ETA	Live GPS and delivery-partner app integration
Restaurant dashboard	Navigation and placeholder view	Connected order acceptance and kitchen workflow
Delivery-partner dashboard	Navigation and placeholder view	Rider assignment, payouts and operational controls
Swiggy integration	Not connected	Swiggy APIs or MCP capabilities
The restaurant and delivery-partner dashboard entries currently act as interface placeholders. Their displayed operational metrics are not connected to live orders or partner systems.
11. Roadmap
Potential development priorities include:
- Replace illustrative coordinates with verified restaurant and destination coordinates.
- Integrate a road-routing service and compare alternative stop sequences.
- Introduce dynamic detour calculation and time-aware route optimisation.
- Connect restaurant preparation estimates to live readiness updates.
- Model delivery-partner waiting time, workload and fair additional compensation.
- Validate the proposed pricing structure through a controlled campus pilot.
- Add persistent order storage, authentication and operational monitoring.
- Explore relevant Swiggy integration and MCP capabilities when access and technical specifications are available.
12. Project Context
RouteBasket was developed as a prototype concept for Swiggy Food for Thought 2.0, responding to the challenge of identifying an unmet need among college students and proposing a solution connected to Swiggy's food-ordering and delivery ecosystem.

The initial use case focuses on students ordering from different restaurants while sharing a common campus or hostel destination.

The prototype demonstrates the proposed customer experience and a simulated collection journey. It does not claim verified campus-wide demand, realised cost savings, operational efficiency gains or production deployment with Swiggy.
13. Acknowledgements
- Built with Python and the Streamlit ecosystem.
- Map visualisation powered by Folium and Streamlit-Folium.
- Developed for the Swiggy Food for Thought 2.0 student case-study challenge.
<p align="center">
  <strong>RouteBasket</strong><br />
  One basket. Multiple cravings. One coordinated delivery journey.
</p>
