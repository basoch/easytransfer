import streamlit as st

from utils.theme_config import get_selected_theme, load_theme_css

try:
    from streamlit_option_menu import option_menu
except ImportError:
    option_menu = None

from ui import pg_settings, pg_transfer


# Streamlit lubi, gdy konfiguracja strony jest ustawiona zanim wyrenderujesz UI.
st.set_page_config(page_title="EasyTransfer", layout="wide")


def apply_selected_theme_css() -> None:
    """
    Ładuje CSS Twojej aplikacji (np. gradient tła, karty, drobne poprawki UI).
    Kolory bazowe (theme) ustawia config.toml, a CSS jest dodatkiem.
    """
    selected_theme = get_selected_theme()  # np. "dark" / "light" - jeśli tego używasz
    css = load_theme_css(selected_theme)
    if css:
        # Wstrzyknięcie CSS do strony.
        st.markdown(f"<style>\n{css}\n</style>", unsafe_allow_html=True)


def apply_layout_overrides() -> None:
    """
    Minimalne poprawki layoutu, które często są potrzebne w aplikacjach:
    - mniejszy odstęp od góry (żeby menu było bliżej topu)
    - całkowite ukrycie sidebara + przycisku hamburgera (jeśli sidebar nie jest używany)
    """
    st.markdown(
        """
        <style>
          /* Zmniejsza domyślny "luźny" padding Streamlita na górze strony */
          .block-container { padding-top: 0.6rem !important; }

          /* Jeśli chcesz całkowicie wyłączyć sidebar */
          [data-testid="stSidebar"] { display: none !important; }
          [data-testid="collapsedControl"] { display: none !important; }

          /* Czasem po ukryciu sidebara zostaje lewy margines – to go koryguje */
          section.main > div { padding-left: 1rem !important; }
        </style>
        """,
        unsafe_allow_html=True,
    )


def main() -> None:
    # Jeśli biblioteka nie jest zainstalowana, pokaż prostą instrukcję.
    if option_menu is None:
        st.error("Missing dependency: streamlit-option-menu")
        st.code("pip install streamlit-option-menu")
        st.stop()

    # 1) Najpierw CSS aplikacji (Twoje poprawki, gradient itd.)
    apply_selected_theme_css()

    # 2) Potem drobne layout override (opcjonalne, ale przydatne)
    #apply_layout_overrides()

    # 3) Render poziomego menu nawigacyjnego.
    #    To menu zwraca nazwę zaznaczonej opcji do zmiennej "selected".
    selected = option_menu(
        menu_title=None,                    # brak tytułu nad menu
        options=["Transfer", "Settings"],   # zakładki
        icons=["arrow-left-right", "gear"], # ikony (bootstrap icons)
        default_index=0,                    # domyślnie "Transfer"
        orientation="horizontal",           # menu poziome
        styles={
            # Styl "belki" menu (czyli tła, na którym są zakładki)
            "container": {
                "padding": "6px",
                "background-color": "rgba(32, 33, 36, 0.80)",
                "backdrop-filter": "blur(10px)",
                "border-radius": "16px",
            },
            # Styl listy zakładek
            "nav": {
                "background-color": "transparent",
                "border": "0",
            },
            # Styl pojedynczej zakładki
            "nav-link": {
                "background-color": "transparent",
                "color": "inherit",
                "border-radius": "10px",
                "margin": "0 6px",
            },
            # Styl aktywnej zakładki
            "nav-link-selected": {
                "background-color": "rgba(255, 255, 255, 0.12)",
                "color": "white",
            },
        },
    )

    st.divider()

    # 4) Render wybranej strony (Twoje strony są modułami z funkcją render()).
    if selected == "Transfer":
        pg_transfer.render()
    else:
        pg_settings.render()


if __name__ == "__main__":
    main()