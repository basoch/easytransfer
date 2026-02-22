import streamlit as st

from utils.theme_config import get_selected_theme, list_available_themes, set_selected_theme


def render() -> None:
    st.title("Settings")

    available_themes = list_available_themes()

    if not available_themes:
        st.error("No CSS templates were found in assets/themes.")
        return

    selected_theme = get_selected_theme()
    if selected_theme not in available_themes:
        selected_theme = available_themes[0]

    

    main_container = st.container(
        height= 500,
        key='form',
        horizontal_alignment='center',
        vertical_alignment='center',
    )


    with main_container:
        
        choice = st.selectbox(
        "CSS template",
        options=available_themes,
        index=available_themes.index(selected_theme),
        format_func=lambda value: value.replace("_", " ").title(),
        )
        
        if st.button("Save template", key="green"):
            set_selected_theme(choice)
            st.success(f"Saved template: {choice}")
            st.rerun()


    st.html("""
        <style> 
        .st-key-form { background-color: pink;}
        </style>
        """
        )

if __name__ == "__main__":
    render()