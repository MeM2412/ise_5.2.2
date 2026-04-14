import streamlit as st
from modules.modules import extra_links, show_company_info



if st.session_state.get("logged_in") == None:
    st.session_state["logged_in"] = False


def login():
    st.session_state.logged_in = True


def logout():
    st.session_state.logged_in = False


st.set_page_config(page_title="About")

st.markdown("# About")
st.sidebar.header("About")

if st.session_state.logged_in:
    st.sidebar.success("Logged in")
    st.sidebar.button("Log out", key="logout", on_click=logout)
else:
    st.sidebar.warning("Not logged in")
    st.sidebar.button("Log in", key="login", on_click=login)

st.sidebar.write("This site is copyright Fake Company LLC Inc., 2024")

st.markdown(
    """
    Fake Company LLC Inc. is a fake company created in 2024 for the purposes of making a website with a lot of redundant code.

    It produces nothing and has $0 a year in revenue.

    Usually, companies are not called both "LLC" and "Inc." and must choose one, but this is a fake company so it has both just to be funny.

    Here is a logo that I created with Gemini. It has too many "L"s.
    """
)

st.image("./assets/fake_company.png")


# same links for all pages
show_company_info()
extra_links()
