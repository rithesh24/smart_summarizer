import streamlit as st

from utils.text_utils import clean_text, TextValidationError
from services.prompt_router import get_prompt_template, UnsupportedDocumentTypeError
from services.llm_client import call_llm, LLMClientError
from services.response_parser import parse_llm_response, ResponseParsingError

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


# -------------------------------
# USER INPUT
# -------------------------------
doc_type = st.selectbox(
    "Select document type",
    ["Email", "Article"]
)

user_text = st.text_area(
    "Paste your content here",
    height=250,
    placeholder="Paste email or article text here..."
)

analyze_button = st.button("Analyze")


# -------------------------------
# MAIN LOGIC
# -------------------------------
if analyze_button:
    try:
        # 1. Clean input
        cleaned_text = clean_text(user_text)

        # 2. Build prompt
        prompt_template = get_prompt_template(doc_type)
        prompt = prompt_template.format(input_text=cleaned_text)

        # 3. Call LLM
        with st.spinner("Analyzing content..."):
            raw_response = call_llm(prompt)

        # 4. Parse JSON response (ONCE)
        parsed_output = parse_llm_response(raw_response, doc_type)

        st.success("Analysis Complete")

        # ---------------- COMMON OUTPUT ----------------
        st.subheader("📄 Summary")
        st.write(parsed_output.get("summary", ""))

        st.subheader("📌 Key Points")
        for point in parsed_output.get("key_points", []):
            st.write(f"- {point}")

        # ---------------- EMAIL ONLY ----------------
        if doc_type.lower() == "email":
            st.subheader("🧭 Action Items")
            for action in parsed_output.get("action_items", []):
                st.write(f"- {action}")

            st.subheader("🚨 Urgency Level")
            st.write(parsed_output.get("urgency_level", ""))

    # ---------------- ERROR HANDLING ----------------
    except TextValidationError as e:
        st.warning(str(e))

    except UnsupportedDocumentTypeError as e:
        st.error(str(e))

    except ResponseParsingError as e:
        st.error(str(e))

    except LLMClientError as e:
        st.error(f"AI Error: {str(e)}")

    except Exception as e:
        st.error(f"Unexpected error: {repr(e)}")
