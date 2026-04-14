import streamlit as st

# same links for all pages
def extra_links():
    with st.expander("Links"):
        st.markdown(
            """
            [Google](https://google.com)

            [Gemini](https://gemini.google.com)

            [Streamlit Docs](https://docs.streamlit.io/)
        """
        )

def show_company_info():
    with st.expander("Company Info"):
        st.write(
            """
            Fake Company LLC Inc. is located at 1600 Amphitheatre Parkway Mountain View, CA 94043
        """
        )