import streamlit as st
from graph import graph

st.set_page_config(page_title="Soccer News AI", page_icon="⚽", layout="wide")

st.title("⚽ Soccer Intelligence AI")
st.caption("Ask for latest soccer news, transfers, injuries, or general questions.")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Clear button
if st.button("🧹 Clear Chat"):
    st.session_state.messages = []
    st.rerun()

# Show chat history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Input
query = st.chat_input("Ask something about soccer...")

if query:

    # Show user message
    st.session_state.messages.append({"role": "user", "content": query})

    with st.chat_message("user"):
        st.markdown(query)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):

            result = graph.invoke({
                "query": query,
                "intent": "",
                "articles": [],
                "answer": "",
            })

            answer = result.get("answer", "No response generated.")
            articles = result.get("articles", [])

            st.markdown(answer)

            if articles:
                st.subheader("Sources")
                for i, a in enumerate(articles, 1):
                    st.markdown(f"{i}. [{a.get('title','No title')}]({a.get('url','')})")

    # Save assistant response
    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })