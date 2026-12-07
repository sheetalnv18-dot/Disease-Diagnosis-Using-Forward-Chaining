import streamlit as st
from datetime import datetime

# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="AI Disease Diagnosis System",
    page_icon="🩺",
    layout="wide"
)

# ---------------- SESSION STATE ----------------

if "history" not in st.session_state:
    st.session_state.history = []

if "result" not in st.session_state:
    st.session_state.result = None

if "selected_symptoms" not in st.session_state:
    st.session_state.selected_symptoms = []

# ---------------- KNOWLEDGE BASE ----------------

rules = [
    {
        "id": "R1",
        "symptoms": {"fever", "cough", "sore throat","body pain"},
        "result": "Cold-like symptom pattern"
    },
    {
        "id": "R2",
        "symptoms": {"fever", "headache", "body pain"},
        "result": "Flu-like symptom pattern"
    },
    {
        "id": "R3",
        "symptoms": {"sneezing", "runny nose", "itchy eyes"},
        "result": "Allergy-like symptom pattern"
    }
]

symptom_list = [
    "fever",
    "cough",
    "sore throat",
    "headache",
    "body pain",
    "sneezing",
    "runny nose",
    "itchy eyes"
]

# ---------------- FORWARD CHAINING ----------------

def forward_chaining(facts):

    matched_rules = []
    conclusions = []

    for rule in rules:

        if rule["symptoms"].issubset(facts):

            matched_rules.append(rule["id"])
            conclusions.append(rule["result"])

    return matched_rules, conclusions


# ---------------- HEADER ----------------

st.title("🩺 AI Disease Diagnosis Expert System")

st.markdown(
    "### Disease Diagnosis Using Forward Chaining"
)

st.info(
    "Educational AI project demonstrating "
    "rule-based reasoning. Not a real medical diagnostic tool."
)

# ---------------- DASHBOARD ----------------

total_tests = len(st.session_state.history)

matched_tests = sum(
    1 for item in st.session_state.history
    if item["status"] == "Matched"
)

unmatched_tests = total_tests - matched_tests

c1, c2, c3 = st.columns(3)

c1.metric("Total Tests", total_tests)
c2.metric("Matched Tests", matched_tests)
c3.metric("Unmatched Tests", unmatched_tests)

st.divider()

# ---------------- NAVIGATION ----------------

tab1, tab2, tab3, tab4 = st.tabs([
    "🏠 Home",
    "🔍 Diagnosis",
    "📚 Knowledge Base",
    "📜 History"
])

# ---------------- HOME TAB ----------------

with tab1:

    st.header("Welcome to the AI Expert System")

    st.write(
        """
        This project demonstrates how Artificial Intelligence
        uses forward chaining to derive conclusions from
        predefined facts and rules.
        """
    )

    st.subheader("How it works")

    st.markdown("""
    1. User selects symptoms.
    2. Symptoms are stored as facts.
    3. Inference engine checks the rules.
    4. Matching rules generate conclusions.
    5. Results are displayed to the user.
    """)

    st.success(
        "AI Technique: Forward Chaining"
    )

# ---------------- DIAGNOSIS TAB ----------------

with tab2:

    st.header("Symptom Selection")

    # Reset before creating the widget
    if st.button("🔄 Reset Current Test"):

        st.session_state.selected_symptoms = []
        st.session_state.result = None
        st.rerun()

    selected = st.multiselect(
        "Select the symptoms:",
        symptom_list,
        key="selected_symptoms"
    )

    col1, col2 = st.columns(2)

    with col1:

        check = st.button(
            "🔍 Run Diagnosis",
            type="primary",
            use_container_width=True
        )

    with col2:

        st.caption(
            "Select symptoms and run the rule engine."
        )

    if check:

        if not selected:

            st.warning("Please select at least one symptom.")

        else:

            facts = set(selected)

            matched_rules, conclusions = forward_chaining(facts)

            if conclusions:
                status = "Matched"
            else:
                status = "Unmatched"

            st.session_state.result = {
                "symptoms": selected.copy(),
                "rules": matched_rules.copy(),
                "conclusions": conclusions.copy(),
                "status": status
            }

            st.session_state.history.append({
                "time": datetime.now().strftime(
                    "%d-%m-%Y %H:%M:%S"
                ),
                "symptoms": ", ".join(selected),
                "rules": ", ".join(matched_rules) if matched_rules else "None",
                "result": ", ".join(conclusions) if conclusions else "No matching rule",
                "status": status
            })

    # Display current result

    if st.session_state.result:

        result = st.session_state.result

        st.divider()
        st.subheader("Forward Chaining Result")

        st.write("Selected Facts:")

        st.write(", ".join(result["symptoms"]))

        if result["conclusions"]:

            for conclusion in result["conclusions"]:
                st.success(conclusion)

            st.write(
                "Matched Rules:",
                ", ".join(result["rules"])
            )

        else:

            st.warning(
                "No matching rule found in the knowledge base."
            )

        st.caption(
            "These are simplified teaching patterns, "
            "not medically validated diagnoses. "
            "Consult a qualified healthcare professional "
            "for medical concerns."
        )

# ---------------- KNOWLEDGE BASE TAB ----------------

with tab3:

    st.header("Knowledge Base")

    st.write(
        "The system uses the following predefined IF-THEN rules."
    )

    current_rules = []

    if st.session_state.result:
        current_rules = st.session_state.result["rules"]

    for rule in rules:

        with st.expander(
            f"Rule {rule['id']} - {rule['result']}"
        ):

            st.write(
                "IF:",
                " AND ".join(sorted(rule["symptoms"]))
            )

            st.write(
                "THEN:",
                rule["result"]
            )

            if rule["id"] in current_rules:
                st.success("Matched in the current test")
            else:
                st.info("Not matched in the current test")

# ---------------- HISTORY TAB ----------------

with tab4:

    st.header("Diagnosis History")

    if st.session_state.history:

        st.write("Previous test records:")

        st.dataframe(
            st.session_state.history,
            use_container_width=True,
            hide_index=True
        )

        if st.button("🗑️ Clear History"):

            st.session_state.history = []
            st.session_state.result = None
            st.session_state.selected_symptoms = []
            st.rerun()

    else:

        st.info("No previous tests available.")

# ---------------- FOOTER ----------------

st.divider()

st.caption(
    "AI Disease Diagnosis | Forward Chaining "
    "| Educational Demonstration"
)