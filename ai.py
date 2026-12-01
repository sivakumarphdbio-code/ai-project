import streamlit as st
from ddgs import DDGS
import wikipedia

st.set_page_config(page_title="My Live Search AI", page_icon="🌐", layout="wide")

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #0f172a 0%, #1e1b4b 50%, #312e81 100%);
    color: #f8fafc;
}
div.stButton > button {
    background: linear-gradient(90deg, #6366f1, #8b5cf6);
    color: #ffffff;
    border-radius: 10px;
    border: none;
    font-weight: 600;
}
div.stChatInput textarea, div.stChatInput input {
    color: #0f172a !important;
    background-color: #ffffff !important;
    caret-color: #0f172a !important;
}
div.stChatInput textarea::placeholder {
    color: #64748b !important;
}
</style>
""", unsafe_allow_html=True)

col_title, col_btn = st.columns((4, 1))
with col_title:
    st.title("🌐 My Key-Free Live Web Assistant")
    st.caption("Searches live websites & Wikipedia automatically — zero API keys required!")
with col_btn:
    st.write("")
    if st.button("🔄 Refresh Chat", use_container_width=True):
        st.session_state.messages = list()
        st.rerun()

if "messages" not in st.session_state:
    st.session_state.messages = list()

for msg in st.session_state.messages:
    with st.chat_message(msg.get("role")):
        st.markdown(msg.get("content"))

query = st.chat_input("Ask any question or search any topic...")

if query:
    st.session_state.messages.append({"role": "user", "content": query})
    with st.chat_message("user"):
        st.markdown(query)

    with st.chat_message("assistant"):
        with st.spinner("Searching live websites..."):
            reply_parts = list()

            try:
                wiki_summary = wikipedia.summary(query, sentences=3, auto_suggest=True)
                with st.container(border=True):
                    st.subheader("📘 Quick Concept Summary")
                    st.write(wiki_summary)
                reply_parts.append(f"**📘 Quick Concept Summary:**\n{wiki_summary}")
            except Exception:
                pass

            with st.container(border=True):
                st.subheader("🔎 Live Web Results")
                try:
                    results = list(DDGS().text(query, max_results=5))
                except Exception:
                    results = list()

                if results:
                    web_lines = list()
                    web_lines.append("**🔎 Live Web Results:**")
                    for item in results:
                        title = item.get("title", "Result")
                        link = item.get("href", "")
                        body = item.get("body", "")
                        st.markdown(f"**{title}** — {link}")
                        st.write(body)
                        st.divider()
                        web_lines.append(f"- **{title}** ({link}): {body}")
                    reply_parts.append("\n".join(web_lines))
                else:
                    st.write("No live results found. Try rephrasing your question!")
                    reply_parts.append("No live results found. Try rephrasing your question!")

            st.session_state.messages.append({
                "role": "assistant",
                "content": "\n\n".join(reply_parts)
            })
