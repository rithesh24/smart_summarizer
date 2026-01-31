import streamlit as st
import json

st.title("DEBUG TEST")

raw_response = """
{
  "summary": "This is a test summary",
  "key_points": ["Point one", "Point two"],
  "action_items": ["Do something"],
  "urgency_level": "High"
}
"""

st.write("RAW STRING TYPE:", type(raw_response))
st.code(raw_response)

parsed = json.loads(raw_response)

st.write("PARSED TYPE:", type(parsed))
st.write(parsed)

st.write("SUMMARY:", parsed["summary"])
