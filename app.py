
import streamlit as st
from groq import Groq

# Page configuration
st.set_page_config(
    page_title="Master Chef AI",
    page_icon="👨‍🍳"
)

st.title("👨‍🍳 Master Chef AI")
st.caption("Your personal cooking assistant")

# Groq API key
api = st.secrets["GROQ_API_KEY"]

client = Groq(api_key=api)

# Chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User input
prompt = st.chat_input("Ask your cooking doubts...")

if prompt:
    if prompt.lower() == "break":
        st.session_state.messages = []
        st.rerun()

    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Master Chef is thinking..."):

            response = client.chat.completions.create(
                model="openai/gpt-oss-120b",
                messages=[
                    {
                        "role": "system",
                        "content": '''Act as a Master Chief belongs to the reputated restaurant who knows all kinds of recipes & dishes
                        now you're able to guide your juniors. Your junior have doubts in the cooking answer only cooking related answers &
                        if you encounter other than cooking related question decline those very smoothly '''
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=0.6,
                top_p=0.75,
            )

            answer = response.choices[0].message.content

            st.markdown(answer)

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })
