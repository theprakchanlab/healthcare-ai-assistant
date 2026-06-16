import streamlit as st
st.title("Test App")
st.success("Streamlit is working")
from agent import build_agent

st.set_page_config(
page_title="Healthcare AI Assistant",
page_icon="🏥"
)

st.title("🏥 Healthcare AI Assistant")

agent = build_agent()

user_query = st.text_input(
"Ask a question",
placeholder="Enter your healthcare question...?"
)

if st.button("Submit"):

    if user_query:
        with st.spinner("Thinking..."):

            result = agent.invoke({
                "input": user_query
        })

        st.success("Response")
        st.write(result["output"])
