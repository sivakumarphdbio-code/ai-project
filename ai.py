import streamlit as st
from ddgs import DDGS
import wikipedia

st.set_page_config(page_title="My Live Search AI", page_icon="🌐", layout="wide")

# Sleek dark gradient background + crisp black text inside the chat input bar
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #0f172a 0%, #1e1b4b 50%, #312e81 100%);
    color: #f8fafc;
}
[data-testid="stVerticalBlockBorderWrapper"] {
    background: rgba(255, 255, 255, 0.08);
    backdrop-filter: blur(10px);
    border-radius: 16px;
    border: 1px solid rgba(255, 255, 255, 0.15);
    padding: 16px;
}
/* Force typed text inside the bottom chat input box to be dark black */
[data-testid="stChatInput"] textarea,
[data-testid="stChatInput"] input {
    color: #0f172a !important;
    background-color: #ffffff !important;
    caret-color: #0f172a !important;
}
[data-testid="stChatInput"] textarea::placeholder {
    color: #64748b !important;
}
</style>
""", unsafe_allow_html=True)

# Title bar with a Refresh / Clear Chat button on the right
col_title, col_btn = st.columns([5, 1])
with col_title:
    st.title("🌐 My Key-Free Live Web Assistant")
    st.caption("Searches live websites & Wikipedia automatically — zero API keys required!")
with col_btn:
    st.write("")
    if st.button("🔄 Refresh Chat", use_container_width=True):
        st.session_state.messages =
        st.rerun()

# Keep chat history on screen
if "messages" not in st.session_state:
    st.session_state.messages =

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

query = st.chat_input("Ask any question or search any topic...")

if query:
    st.session_state.messages.append({"role": "user", "content": query})
    with st.chat_message("user"):
        st.markdown(query)

    with st.chat_message("assistant"):
        with st.spinner("Searching live websites..."):
            reply_parts =

            # 1. Quick Wikipedia overview
            try:
                wiki_summary = wikipedia.summary(query, sentences=3, auto_suggest=True)
                with st.container(border=True):
                    st.subheader("📘 Quick Concept Summary")
                    st.write(wiki_summary)
                reply_parts.append(f"**📘 Quick Concept Summary:**\n{wiki_summary}")
            except Exception:
                pass

            # 2. Live web search results
            with st.container(border=True):
                st.subheader("🔎 Live Web Results")
                try:
                    results = list(DDGS().text(query, max_results=5))
                except Exception:
                    results =

                if results:
                    web_lines = ["**🔎 Live Web Results:**"]
                    for item in results:
                        title = item.get("title", "Result")
                        link = item.get("href", "")
                        body = item.get("body", "")
                        st.markdown(f"**[{title}]({link})**")
                        st.write(body)
                        st.divider()
                        web_lines.append(f"- **[{title}]({link})**: {body}")
                    reply_parts.append("\n".join(web_lines))
                else:
                    st.write("No live results found. Try rephrasing your question!")
                    reply_parts.append("No live results found. Try rephrasing your question!")

            st.session_state.messages.append({
                "role": "assistant",
                "content": "\n\n".join(reply_parts)
            })
