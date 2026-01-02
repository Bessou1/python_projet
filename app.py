<<<<<<< HEAD
import streamlit as st
from utils import add_account, load_data, get_account, delete_account

st.set_page_config(page_title="PasswordVault", layout="wide")

# Styles 
def inject_css():
    st.markdown(
        """
        <style>
        /* Background */
        .stApp {
            background: linear-gradient(135deg, #0b0b0b 0%, #121212 40%, #161616 100%);
            color: #e5e7eb;
        }
        /* Header */
        .app-header {
            padding: 12px 0 4px 0;
        }
        .headline {
            font-size: 34px;
            font-weight: 800;
            line-height: 1.1;
            color: #e5e7eb;
            margin-bottom: 4px;
        }
        .subhead {
            color: #cbd5e1;
            font-size: 14px;
            margin-bottom: 12px;
        }
        /* Cards */
        .card {
            border-radius: 14px;
            background: rgba(255,255,255,0.04);
            border: 1px solid rgba(255,255,255,0.08);
            padding: 18px 16px;
            box-shadow: 0 10px 25px rgba(0,0,0,0.25);
            backdrop-filter: saturate(140%) blur(6px);
        }
        /* Inputs & Buttons */
        .stTextInput > div > div > input,
        .stPassword > div > div > input,
        .stSelectbox > div > div > div,
        .stTextArea > div > textarea {
            background: rgba(2,6,23,0.5) !important;
            border: 1px solid rgba(148,163,184,0.25);
            color: #e5e7eb !important;
        }
        .stButton > button {
            background: rgba(255,255,255,0.08);
            color: #e5e7eb;
            border: 1px solid rgba(255,255,255,0.12);
            padding: 0.5rem 1rem;
            border-radius: 10px;
        }
        .stButton > button:hover { filter: brightness(1.1); }
        /* Dataframe */
        .stDataFrame { border-radius: 12px; overflow: hidden; }
        /* Sidebar */
        section[data-testid="stSidebar"] {
            background: rgba(15,23,42,0.75);
            border-right: 1px solid rgba(255,255,255,0.06);
        }
        /* Sidebar custom nav list */
        section[data-testid="stSidebar"] .nav-list {
            padding: 8px;
            border-radius: 12px;
            background: rgba(255,255,255,0.03);
            border: 1px solid rgba(255,255,255,0.06);
        }
        section[data-testid="stSidebar"] .nav-item {
            position: relative;
            margin: 6px 0;
            border-radius: 10px;
            background: rgba(15,23,42,0.35);
            border: 1px solid rgba(255,255,255,0.06);
        }
        section[data-testid="stSidebar"] .nav-item.active {
            background: rgba(255,255,255,0.10);
            box-shadow: inset 0 0 0 1px rgba(255,255,255,0.18);
            border-color: rgba(255,255,255,0.3);
        }
        section[data-testid="stSidebar"] .nav-item.active::before {
            content: "";
            position: absolute;
            left: 6px; top: 8px; bottom: 8px;
            width: 3px; border-radius: 2px;
            background: rgba(229,231,235,0.8);
        }
        /* Make nav buttons full width and minimal */
        section[data-testid="stSidebar"] .nav-item .stButton > button {
            width: 100%;
            text-align: left;
            background: transparent;
            border: 0;
            padding: 10px 12px 10px 16px;
            color: #e5e7eb;
            border-radius: 10px;
        }
        section[data-testid="stSidebar"] .nav-item:hover { border-color: rgba(255,255,255,0.10); background: rgba(255,255,255,0.06); }
        /* Header embellishment */
        .app-header { border-bottom: 1px solid rgba(255,255,255,0.06); margin-bottom: 8px; }
        </style>
        """,
        unsafe_allow_html=True,
    )


inject_css()

# Header
st.markdown(
    """
    <div class="app-header">
      <div class="headline">PasswordVault</div>
      <div class="subhead">Gérez vos identifiants en toute simplicité et style.</div>
    </div>
    """,
    unsafe_allow_html=True,
)

with st.sidebar:
    st.markdown("### Navigation")
    nav_options = [
        "Ajouter un compte",
        "Lister les comptes",
        "Récupérer un mot de passe",
        "Supprimer un compte",
    ]
    if "menu" not in st.session_state:
        st.session_state.menu = nav_options[0]
    st.markdown('<div class="nav-list">', unsafe_allow_html=True)
    clicked = None
    for i, opt in enumerate(nav_options):
        active_cls = " active" if st.session_state.menu == opt else ""
        st.markdown(f'<div class="nav-item{active_cls}">', unsafe_allow_html=True)
        if st.button(opt, key=f"nav_{i}", use_container_width=True):
            clicked = opt
        st.markdown('</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)
    if clicked:
        st.session_state.menu = clicked
    # Route 
    menu = st.session_state.menu
    st.markdown("---")
    data = load_data()
    st.metric("Comptes enregistrés", len(data) if data else 0)

#  Page

# Ajouter
if menu == "Ajouter un compte":
    st.markdown("#### Ajouter un compte")
    with st.container():
        col1, col2 = st.columns([1, 1])
        with col1:
            with st.form("add_form", clear_on_submit=True):
                site = st.text_input("Nom du site", placeholder="ex: www.google.com")
                username = st.text_input("Identifiant", placeholder="ex: Moussoh")
                password = st.text_input("Mot de passe", type="password")
                submitted = st.form_submit_button("Ajouter")
            if submitted:
                if site and username and password:
                    add_account(site, username, password)
                    st.success("Compte ajouté avec succès")
                else:
                    st.error("Tous les champs sont obligatoires")
        with col2:
            st.markdown(
                """
                <div class="card">
                  <b>Conseil sécurité</b>
                  <ul>
                    <li>Utilisez un mot de passe unique par site.</li>
                    <li>Évitez les informations personnelles évidentes.</li>
                    <li>Activez l'authentification à deux facteurs quand c'est possible.</li>
                  </ul>
                </div>
                """,
                unsafe_allow_html=True,
            )

# Liste
elif menu == "Lister les comptes":
    st.markdown("#### Comptes enregistrés")
    data = load_data()

    if data:
        q = st.text_input("Filtrer par site ou identifiant", placeholder="Rechercher…")
        filtered = [
            acc for acc in data
            if not q or q.lower() in acc["site"].lower() or q.lower() in acc["username"].lower()
        ]
        st.dataframe(filtered, use_container_width=True)
        if not filtered:
            st.info("Aucun compte ne correspond au filtre")
    else:
        st.info("Aucun compte enregistré")

# Récupérer
elif menu == "Récupérer un mot de passe":
    st.markdown("#### Récupérer un compte")
    site = st.text_input("Nom du site", placeholder="ex: www.google.com")

    col_a, col_b = st.columns([1, 2])
    with col_a:
        search = st.button("Rechercher")
    if search:
        acc = get_account(site)
        if acc:
            st.success("Compte trouvé")
            st.write(f"Identifiant : `{acc['username']}`")
            reveal = st.checkbox("Afficher le mot de passe", value=False)
            if reveal:
                st.text_input("Mot de passe", value=acc["password"], key="pwd_show")
            else:
                st.text_input("Mot de passe", value=acc["password"], type="password", key="pwd_hide")
        else:
            st.error("Compte introuvable")

# Supprimer
elif menu == "Supprimer un compte":
    st.markdown("#### Supprimer un compte")
    with st.form("delete_form"):
        site = st.text_input("Nom du site à supprimer", placeholder="ex: www.google.com")
        confirm = st.form_submit_button("Supprimer")
    if confirm and site:
        delete_account(site)
        st.success("Compte supprimé avec succès")
=======
import streamlit as st
from utils import add_account, load_data, get_account, delete_account

st.set_page_config(page_title="PasswordVault", layout="wide")

# Styles 
def inject_css():
    st.markdown(
        """
        <style>
        /* Background */
        .stApp {
            background: linear-gradient(135deg, #0b0b0b 0%, #121212 40%, #161616 100%);
            color: #e5e7eb;
        }
        /* Header */
        .app-header {
            padding: 12px 0 4px 0;
        }
        .headline {
            font-size: 34px;
            font-weight: 800;
            line-height: 1.1;
            color: #e5e7eb;
            margin-bottom: 4px;
        }
        .subhead {
            color: #cbd5e1;
            font-size: 14px;
            margin-bottom: 12px;
        }
        /* Cards */
        .card {
            border-radius: 14px;
            background: rgba(255,255,255,0.04);
            border: 1px solid rgba(255,255,255,0.08);
            padding: 18px 16px;
            box-shadow: 0 10px 25px rgba(0,0,0,0.25);
            backdrop-filter: saturate(140%) blur(6px);
        }
        /* Inputs & Buttons */
        .stTextInput > div > div > input,
        .stPassword > div > div > input,
        .stSelectbox > div > div > div,
        .stTextArea > div > textarea {
            background: rgba(2,6,23,0.5) !important;
            border: 1px solid rgba(148,163,184,0.25);
            color: #e5e7eb !important;
        }
        .stButton > button {
            background: rgba(255,255,255,0.08);
            color: #e5e7eb;
            border: 1px solid rgba(255,255,255,0.12);
            padding: 0.5rem 1rem;
            border-radius: 10px;
        }
        .stButton > button:hover { filter: brightness(1.1); }
        /* Dataframe */
        .stDataFrame { border-radius: 12px; overflow: hidden; }
        /* Sidebar */
        section[data-testid="stSidebar"] {
            background: rgba(15,23,42,0.75);
            border-right: 1px solid rgba(255,255,255,0.06);
        }
        /* Sidebar custom nav list */
        section[data-testid="stSidebar"] .nav-list {
            padding: 8px;
            border-radius: 12px;
            background: rgba(255,255,255,0.03);
            border: 1px solid rgba(255,255,255,0.06);
        }
        section[data-testid="stSidebar"] .nav-item {
            position: relative;
            margin: 6px 0;
            border-radius: 10px;
            background: rgba(15,23,42,0.35);
            border: 1px solid rgba(255,255,255,0.06);
        }
        section[data-testid="stSidebar"] .nav-item.active {
            background: rgba(255,255,255,0.10);
            box-shadow: inset 0 0 0 1px rgba(255,255,255,0.18);
            border-color: rgba(255,255,255,0.3);
        }
        section[data-testid="stSidebar"] .nav-item.active::before {
            content: "";
            position: absolute;
            left: 6px; top: 8px; bottom: 8px;
            width: 3px; border-radius: 2px;
            background: rgba(229,231,235,0.8);
        }
        /* Make nav buttons full width and minimal */
        section[data-testid="stSidebar"] .nav-item .stButton > button {
            width: 100%;
            text-align: left;
            background: transparent;
            border: 0;
            padding: 10px 12px 10px 16px;
            color: #e5e7eb;
            border-radius: 10px;
        }
        section[data-testid="stSidebar"] .nav-item:hover { border-color: rgba(255,255,255,0.10); background: rgba(255,255,255,0.06); }
        /* Header embellishment */
        .app-header { border-bottom: 1px solid rgba(255,255,255,0.06); margin-bottom: 8px; }
        </style>
        """,
        unsafe_allow_html=True,
    )


inject_css()

# Header
st.markdown(
    """
    <div class="app-header">
      <div class="headline">PasswordVault</div>
      <div class="subhead">Gérez vos identifiants en toute simplicité et style.</div>
    </div>
    """,
    unsafe_allow_html=True,
)

with st.sidebar:
    st.markdown("### Navigation")
    nav_options = [
        "Ajouter un compte",
        "Lister les comptes",
        "Récupérer un mot de passe",
        "Supprimer un compte",
    ]
    if "menu" not in st.session_state:
        st.session_state.menu = nav_options[0]
    st.markdown('<div class="nav-list">', unsafe_allow_html=True)
    clicked = None
    for i, opt in enumerate(nav_options):
        active_cls = " active" if st.session_state.menu == opt else ""
        st.markdown(f'<div class="nav-item{active_cls}">', unsafe_allow_html=True)
        if st.button(opt, key=f"nav_{i}", use_container_width=True):
            clicked = opt
        st.markdown('</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)
    if clicked:
        st.session_state.menu = clicked
    # Route 
    menu = st.session_state.menu
    st.markdown("---")
    data = load_data()
    st.metric("Comptes enregistrés", len(data) if data else 0)

#  Page

# Ajouter
if menu == "Ajouter un compte":
    st.markdown("#### Ajouter un compte")
    with st.container():
        col1, col2 = st.columns([1, 1])
        with col1:
            with st.form("add_form", clear_on_submit=True):
                site = st.text_input("Nom du site", placeholder="ex: www.google.com")
                username = st.text_input("Identifiant", placeholder="ex: Moussoh")
                password = st.text_input("Mot de passe", type="password")
                submitted = st.form_submit_button("Ajouter")
            if submitted:
                if site and username and password:
                    add_account(site, username, password)
                    st.success("Compte ajouté avec succès")
                else:
                    st.error("Tous les champs sont obligatoires")
        with col2:
            st.markdown(
                """
                <div class="card">
                  <b>Conseil sécurité</b>
                  <ul>
                    <li>Utilisez un mot de passe unique par site.</li>
                    <li>Évitez les informations personnelles évidentes.</li>
                    <li>Activez l'authentification à deux facteurs quand c'est possible.</li>
                  </ul>
                </div>
                """,
                unsafe_allow_html=True,
            )

# Liste
elif menu == "Lister les comptes":
    st.markdown("#### Comptes enregistrés")
    data = load_data()

    if data:
        q = st.text_input("Filtrer par site ou identifiant", placeholder="Rechercher…")
        filtered = [
            acc for acc in data
            if not q or q.lower() in acc["site"].lower() or q.lower() in acc["username"].lower()
        ]
        st.dataframe(filtered, use_container_width=True)
        if not filtered:
            st.info("Aucun compte ne correspond au filtre")
    else:
        st.info("Aucun compte enregistré")

# Récupérer
elif menu == "Récupérer un mot de passe":
    st.markdown("#### Récupérer un compte")
    site = st.text_input("Nom du site", placeholder="ex: www.google.com")

    col_a, col_b = st.columns([1, 2])
    with col_a:
        search = st.button("Rechercher")
    if search:
        acc = get_account(site)
        if acc:
            st.success("Compte trouvé")
            st.write(f"Identifiant : `{acc['username']}`")
            reveal = st.checkbox("Afficher le mot de passe", value=False)
            if reveal:
                st.text_input("Mot de passe", value=acc["password"], key="pwd_show")
            else:
                st.text_input("Mot de passe", value=acc["password"], type="password", key="pwd_hide")
        else:
            st.error("Compte introuvable")

# Supprimer
elif menu == "Supprimer un compte":
    st.markdown("#### Supprimer un compte")
    with st.form("delete_form"):
        site = st.text_input("Nom du site à supprimer", placeholder="ex: www.google.com")
        confirm = st.form_submit_button("Supprimer")
    if confirm and site:
        delete_account(site)
        st.success("Compte supprimé avec succès")
>>>>>>> 8ba5f783054275b8d7af2bb366d4ca36a3a4fbe3
