import streamlit as st


from utils.text_utils import clean_text, TextValidationError
from services.prompt_router import get_prompt_template, UnsupportedDocumentTypeError
from utils.api_client import (
    call_summarizer_api,
    call_summarizer_api_with_file,
    APICallError
)


import os
print("RUNNING FILE:", os.path.abspath(__file__))

# -------------------------------
# PAGE CONFIG
# -------------------------------
st.set_page_config(
    page_title="Smart AI Summarizer",
    layout="centered"
)

st.title("🧠 Smart AI Summarizer")
st.write("Summarize emails and articles into clear, structured insights using AI.")
doc_type = st.selectbox(
    "Select document type",
    ["Email", "Article"]
)

input_mode = st.radio(
    "Choose input type",
    ["Paste Text", "Upload PDF"]
)

# -------------------------------
# USER INPUT
# -------------------------------
# doc_type = st.selectbox(
#     "Select document type",
#     ["Email", "Article"]
# )

# user_text = st.text_area(
#     "Paste your content here",
#     height=250,
#     placeholder="Paste email or article text here..."
# )
uploaded_file = None
user_text = ""

if input_mode == "Paste Text":
    user_text = st.text_area(
        "Paste your content here",
        height=250,
        placeholder="Paste email or article text here..."
    )
else:
    uploaded_file = st.file_uploader(
        "Upload a PDF file",
        type=["pdf"]
    )


analyze_button = st.button("Analyze")


# -------------------------------
# MAIN LOGIC
# -------------------------------
if analyze_button:
    try:
        with st.spinner("Analyzing content..."):

            if input_mode == "Paste Text":
                cleaned_text = clean_text(user_text)
                result = call_summarizer_api(doc_type, cleaned_text)

            else:
                if uploaded_file is None:
                    st.warning("Please upload a PDF file.")
                    st.stop()

                result = call_summarizer_api_with_file(
                    doc_type,
                    uploaded_file
                )

        st.success("Analysis Complete")

        # -------- Summary --------
        st.subheader("📄 Summary")
        st.write(result["summary"])

        # -------- Key Points --------
        st.subheader("📌 Key Points")
        for point in result["key_points"]:
            st.write(f"- {point}")

        # -------- Email-only --------
        if doc_type.lower() == "email":
            st.subheader("🧭 Action Items")
            for action in result["action_items"]:
                st.write(f"- {action}")

            st.subheader("🚨 Urgency Level")
            st.write(result["urgency_level"])

    except TextValidationError as e:
        st.warning(str(e))

    except APICallError as e:
        st.error(str(e))

    except Exception as e:
        st.error(f"Unexpected error: {str(e)}")
