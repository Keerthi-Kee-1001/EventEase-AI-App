
import streamlit as st
import json
import os
from datetime import date, datetime

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="EventEase AI",
    page_icon="🎉",
    layout="wide"
)

# ---------------- CUSTOM DESIGN ----------------

st.markdown("""
<style>
.stApp {
    background: #f3f6fc;
}
h1 {
    color: #243b67;
}
h2, h3 {
    color: #36558c;
}
.stButton>button {
    background: #536dfe;
    color: white;
    border-radius: 10px;
    border: none;
    padding: 10px 20px;
}
.stButton>button:hover {
    background: #344bc4;
    color: white;
}
</style>
""", unsafe_allow_html=True)

# ---------------- DATA STORAGE ----------------

DATA_FILE = "events.json"

def load_events():
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            return []
    return []

def save_events():
    with open(DATA_FILE, "w") as file:
        json.dump(st.session_state.events, file, indent=4)

if "events" not in st.session_state:
    st.session_state.events = load_events()

# ---------------- HEADER ----------------

st.title("🎉 EventEase AI")
st.subheader("Smart Event Planning and Management System")
st.write("Plan Better. Celebrate More.")

st.divider()

# ---------------- DASHBOARD ----------------

events = st.session_state.events

total_events = len(events)
total_budget = sum(float(e.get("budget", 0)) for e in events)
total_expenses = sum(float(e.get("expenses", 0)) for e in events)

c1, c2, c3 = st.columns(3)

c1.metric("Total Events", total_events)
c2.metric("Planned Budget", f"₹{total_budget:,.2f}")
c3.metric("Actual Expenses", f"₹{total_expenses:,.2f}")

st.divider()

# ---------------- SIDEBAR ----------------

menu = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Create Event",
        "Manage Events",
        "AI Event Assistant",
        "Reminders"
    ]
)

# ---------------- CREATE EVENT ----------------

if menu == "Create Event":

    st.header("➕ Create New Event")

    with st.form("event_form"):

        name = st.text_input("Event Name")

        category = st.selectbox(
            "Event Category",
            [
                "Wedding",
                "Birthday",
                "College Fest",
                "Corporate",
                "Conference",
                "Other"
            ]
        )

        event_date = st.date_input("Event Date", min_value=date.today())

        venue = st.text_input("Venue")

        budget = st.number_input(
            "Planned Budget (₹)",
            min_value=0.0,
            step=500.0
        )

        expenses = st.number_input(
            "Actual Expenses (₹)",
            min_value=0.0,
            step=100.0
        )

        guests = st.number_input(
            "Number of Guests",
            min_value=0,
            step=1
        )

        description = st.text_area("Event Description")

        st.subheader("Host Details")

        host = st.text_input("Host Name")
        phone = st.text_input("Host Phone")
        email = st.text_input("Host Email")

        st.subheader("Committee Details")

        committee = st.text_area(
            "Committee Members",
            placeholder="Name | Role | Phone | Email"
        )

        submitted = st.form_submit_button("Save Event")

        if submitted:

            if not name.strip():
                st.error("Please enter an event name.")

            elif not venue.strip():
                st.error("Please enter a venue.")

            elif expenses > budget:
                st.warning(
                    "Expenses exceed the planned budget. "
                    "The event will still be saved."
                )

                event = {
                    "id": datetime.now().isoformat(),
                    "name": name,
                    "category": category,
                    "date": str(event_date),
                    "venue": venue,
                    "budget": budget,
                    "expenses": expenses,
                    "guests": guests,
                    "description": description,
                    "host": host,
                    "phone": phone,
                    "email": email,
                    "committee": committee
                }

                st.session_state.events.append(event)
                save_events()
                st.success("Event saved successfully!")

            else:

                event = {
                    "id": datetime.now().isoformat(),
                    "name": name,
                    "category": category,
                    "date": str(event_date),
                    "venue": venue,
                    "budget": budget,
                    "expenses": expenses,
                    "guests": guests,
                    "description": description,
                    "host": host,
                    "phone": phone,
                    "email": email,
                    "committee": committee
                }

                st.session_state.events.append(event)
                save_events()
                st.success("Event created successfully!")

# ---------------- MANAGE EVENTS ----------------

elif menu == "Manage Events":

    st.header("📋 Manage Events")

    search = st.text_input("Search by event name or venue")

    categories = [
        "All",
        "Wedding",
        "Birthday",
        "College Fest",
        "Corporate",
        "Conference",
        "Other"
    ]

    selected_category = st.selectbox(
        "Filter by Category",
        categories
    )

    filtered = events

    if search:
        filtered = [
            e for e in filtered
            if search.lower() in e["name"].lower()
            or search.lower() in e["venue"].lower()
        ]

    if selected_category != "All":
        filtered = [
            e for e in filtered
            if e["category"] == selected_category
        ]

    if not filtered:
        st.info("No matching events found.")

    for event in filtered:

        with st.expander(
            f"🎉 {event['name']} | {event['date']}"
        ):

            st.write("**Category:**", event["category"])
            st.write("**Venue:**", event["venue"])
            st.write("**Budget:** ₹", event["budget"])
            st.write("**Expenses:** ₹", event["expenses"])
            st.write("**Guests:**", event["guests"])
            st.write("**Description:**", event["description"])

            st.write("**Host:**", event["host"])
            st.write("**Phone:**", event["phone"])
            st.write("**Email:**", event["email"])

            st.write("**Committee:**", event["committee"])

            st.write(
                "**Remaining Budget:** ₹",
                float(event["budget"]) - float(event["expenses"])
            )

            with st.form(f"edit_{event['id']}"):

                st.write("Edit Event")

                new_name = st.text_input(
                    "Event Name",
                    value=event["name"],
                    key=f"name_{event['id']}"
                )

                new_venue = st.text_input(
                    "Venue",
                    value=event["venue"],
                    key=f"venue_{event['id']}"
                )

                new_budget = st.number_input(
                    "Budget",
                    min_value=0.0,
                    value=float(event["budget"]),
                    key=f"budget_{event['id']}"
                )

                new_expenses = st.number_input(
                    "Expenses",
                    min_value=0.0,
                    value=float(event["expenses"]),
                    key=f"expenses_{event['id']}"
                )

                update = st.form_submit_button("Update Event")

                if update:

                    for item in st.session_state.events:
                        if item["id"] == event["id"]:
                            item["name"] = new_name
                            item["venue"] = new_venue
                            item["budget"] = new_budget
                            item["expenses"] = new_expenses

                    save_events()
                    st.success("Event updated!")
                    st.rerun()

            if st.button(
                "Delete Event",
                key=f"delete_{event['id']}"
            ):

                st.session_state.events = [
                    e for e in st.session_state.events
                    if e["id"] != event["id"]
                ]

                save_events()
                st.rerun()

# ---------------- AI EVENT ASSISTANT ----------------

elif menu == "AI Event Assistant":

    st.header("🤖 EventEase AI Assistant")

    st.write(
        "Your smart assistant for event planning and management."
    )

    event_type = st.selectbox(
        "What event are you planning?",
        [
            "Wedding",
            "Birthday",
            "College Fest",
            "Corporate Event",
            "Conference",
            "Other"
        ]
    )

    guest_count = st.number_input(
        "Expected Guests",
        min_value=1,
        value=100
    )

    budget = st.number_input(
        "Available Budget (₹)",
        min_value=1000,
        value=50000,
        step=1000
    )

    if st.button("Generate AI Event Plan"):

        st.subheader("✨ Your Event Plan")

        st.write(f"**Event:** {event_type}")
        st.write(f"**Guests:** {guest_count}")
        st.write(f"**Budget:** ₹{budget:,.2f}")

        allocations = {
            "Venue": 0.30,
            "Food and Catering": 0.35,
            "Decoration": 0.15,
            "Entertainment": 0.10,
            "Emergency Reserve": 0.10
        }

        st.write("### Suggested Budget Distribution")

        for item, percentage in allocations.items():

            amount = budget * percentage

            st.write(
                f"**{item}:** ₹{amount:,.2f} "
                f"({percentage * 100:.0f}%)"
            )

        st.write("### Smart Suggestions")

        st.write("- Confirm the venue early.")
        st.write("- Prepare a guest list.")
        st.write("- Track all expenses.")
        st.write("- Keep an emergency budget.")
        st.write("- Assign responsibilities to committee members.")

        st.info(
            "This is a rule-based planning assistant, "
            "not yet a connected generative AI model."
        )

# ---------------- REMINDERS ----------------

elif menu == "Reminders":

    st.header("⏰ Upcoming Event Reminders")

    upcoming = []

    for event in events:

        try:
            event_day = date.fromisoformat(event["date"])

            if event_day >= date.today():
                upcoming.append((event_day, event))

        except (ValueError, KeyError):
            continue

    upcoming.sort(key=lambda x: x[0])

    if not upcoming:

        st.info("No upcoming events.")

    else:

        for event_day, event in upcoming[:5]:

            days_left = (event_day - date.today()).days

            st.success(
                f"🎉 {event['name']} — {event['date']}"
            )

            if days_left == 0:
                st.write("Your event is today!")
            else:
                st.write(f"{days_left} days remaining.")

# ---------------- DASHBOARD DETAILS ----------------

elif menu == "Dashboard":

    st.header("📊 Event Overview")

    if events:

        st.subheader("All Registered Events")

        for event in events:

            st.write(
                f"🎉 **{event['name']}** — "
                f"{event['category']} — {event['date']}"
            )

        st.divider()

        if total_budget > 0:

            remaining = total_budget - total_expenses

            st.metric(
                "Total Remaining Budget",
                f"₹{remaining:,.2f}"
            )

    else:

        st.info(
            "Welcome to EventEase AI! "
            "Create your first event to get started."
        )

# ---------------- FOOTER ----------------

st.divider()

st.caption(
    "EventEase AI | Smart Event Planning and Management System"
)

st.caption("Plan Better. Celebrate More.")
