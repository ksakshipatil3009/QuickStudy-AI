
import streamlit as st
import os
from dotenv import load_dotenv
from groq import Groq

# Load API key
load_dotenv()
api_key = os.getenv("GROQ_API_KEY")

# Page settings
st.set_page_config(
    page_title="QuickStudy AI",
    page_icon="📚",
    layout="centered"
)

# Custom design
st.markdown("""
<style>
.stApp {
    background-color: #f3f0ff;
}
h1 {
    color: #5735a5;
    text-align: center;
}
.stButton button {
    background-color: #7045c5;
    color: white;
    width: 100%;
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)

# Heading
st.title("📚 QuickStudy AI")
st.markdown(
    "<center>Your Smart AI Note Summarizer</center>",
    unsafe_allow_html=True
)

st.write("")
st.info(
    "Paste your study notes below and let AI "
    "convert them into simple, understandable summaries."
)

# Input
notes = st.text_area(
    "Enter your study notes",
    height=250,
    placeholder="Paste your notes here..."
)

# Summary button
if st.button("✨ Generate Summary"):

    if not notes.strip():
        st.warning("Please enter your notes first.")

    elif len(notes) > 12000:
        st.error("Please enter fewer than 12,000 characters.")

    elif not api_key:
        st.error("API key is missing. Check your .env file.")

    else:
        try:
            with st.spinner("AI is summarizing your notes..."):

                client = Groq(api_key=api_key)

                response = client.chat.completions.create(
                    model="openai/gpt-oss-20b",
                    messages=[
                        {
                            "role": "system",
                            "content": """
                            You are an expert study assistant.
                            Summarize the given notes in simple language.
                            Include:
                            1. Short introduction
                            2. Important points
                            3. Key definitions
                            4. Short conclusion

                            Keep the summary accurate and organized.
                            Do not add unrelated information.
                            """
                        },
                        {
                            "role": "user",
                            "content": notes
                        }
                    ],
                    temperature=0.3,
                    max_tokens=1500
                )

                summary = response.choices[0].message.content

                if not summary or not summary.strip():
                    st.error("No summary generated. Please try again.")
                else:
                    st.session_state["summary"] = summary

        except Exception as e:
            st.error(
                "Unable to generate summary. "
                "Check your API key, internet connection "
                "and API availability."
            )
            st.caption(str(e))

# Display result
if "summary" in st.session_state:

    st.markdown("---")
    st.subheader("📝 Your AI Summary")

    st.markdown(st.session_state["summary"])

    st.download_button(
        "📥 Download Summary",
        data=st.session_state["summary"],
        file_name="QuickStudy_Summary.txt",
        mime="text/plain"
    )

    if st.button("🗑️ Clear Summary"):
        del st.session_state["summary"]
        st.rerun()

st.markdown("---")
st.caption("QuickStudy AI | Learn Smarter with Artificial Intelligence")
