import streamlit as st

from agent.research import research_company

st.set_page_config(
    page_title="Market Research Agent",
    page_icon="🔎",
    layout="wide"
)

st.title("🔎 Market Research Agent")

st.write(
    "Research companies, analyze markets, "
    "and identify competitors using AI."
)

company = st.text_input(
    "Enter a company name:"
)

if st.button("Start Research"):

    if company.strip():

        with st.spinner("AI Agent is researching..."):

            try:
                result = research_company(company)

                st.success("Research completed!")

                st.markdown(result)

            except Exception as e:

                st.error(f"An error occurred: {e}")

    else:

        st.warning("Please enter a company name.")