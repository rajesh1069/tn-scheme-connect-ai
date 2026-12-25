
import streamlit as st

from guardrails import (
    validate_input,
    validate_context,
    validate_response
)

from test_guardrail_pipeline import retrieve_schemes


st.set_page_config(
    page_title="TN Scheme Connect AI",
    page_icon="🏛️",
    layout="centered"
)

st.title("🏛️ TN Scheme Connect AI")

st.caption(
    "Discover Tamil Nadu government schemes"
)

st.info(
    "Educational prototype | Local dataset mode | "
    "Not an official government service"
)


# Sidebar
with st.sidebar:

    st.header("About the Project")

    st.write("Version: 0.1.0")

    st.metric("Indexed schemes", 5)
    st.metric("Prototype evaluation tests passed", "8/8")
    st.metric("Guardrail layers", 3)

    st.success("Zero API calls in local mode")

    st.warning(
        "Live Neo4j connectivity is currently unavailable."
    )

    st.link_button(
        "Official Government Source",
        "https://www.tn.gov.in/scheme_list.php?dep_id=Mg=="
    )

    if st.button("Clear conversation"):
        st.session_state.messages = []
        st.rerun()


# Reusable response pipeline
def answer_question(question):

    # Layer 1: Input guardrail
    allowed, reason = validate_input(question)

    if not allowed:
        return f"Request blocked: {reason}"

    # Retrieve records
    retrieved = retrieve_schemes(question)

    # Layer 2: Context guardrail
    valid, rejected = validate_context(retrieved)

    if not valid:
        return (
            "No matching validated schemes were found "
            "in the current dataset."
        )

    # Deterministic response in local mode
    draft_response = "\n".join(
        record["name"] for record in valid
    )

    # Layer 3: Output guardrail
    result = validate_response(
        draft_response,
        valid
    )

    return result["answer"]


# Initialize conversation history
if "messages" not in st.session_state:

    st.session_state.messages = [
        {
            "role": "assistant",
            "content": (
                "Vanakkam! I can help you explore "
                "schemes in our indexed Tamil Nadu "
                "government dataset."
            )
        }
    ]


# Display conversation history
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.text(message["content"])


# Accept citizen questions
question = st.chat_input(
    "Ask about government schemes..."
)

if question:

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.text(question)

    with st.chat_message("assistant"):

        with st.spinner("Searching schemes..."):
            answer = answer_question(question)

        st.text(answer)

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })
