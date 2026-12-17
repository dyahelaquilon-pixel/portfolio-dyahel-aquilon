import streamlit as st
from pathlib import Path
import unicodedata
import re


from dashboard_marketing import render_dashboard
from projets import render_projects
DOSSIER_PROJET = Path(__file__).resolve().parent

st.set_page_config(
    page_title="Portfolio Data Marketing - Dyahel AQUILON",
    page_icon="📊",
    layout="wide"
)



with st.sidebar:

    col1, col2, col3 = st.columns([1, 3, 1])
    with col2:
         st.image(str(DOSSIER_PROJET / "logo.svg"), width=220)
    st.markdown("<br>", unsafe_allow_html=True)

    # 📄 Bouton de téléchargement du CV
    with open("CV_Dyahel_Aquilon.pdf", "rb") as cv:
        st.download_button(
            label="📄 Télécharger mon CV",
            data=cv,
            file_name="CV_Dyahel_Aquilon.pdf",
            mime="application/pdf",
            type="primary",
            use_container_width=True
        )

    with st.container(border=True):

        st.markdown("""
        # Dyahel AQUILON

        ---
        
        🎓 Bachelor Data Marketing & IA
        
        📍 Ile-de-France
        
        📊 Data Analyst
        
        🔎 Recherche d'alternance
        """)

    st.divider()

    st.subheader("📞 Contact")

    st.link_button(
        "📧 Email",
        "mailto:dyahelaquilon@gmail.com",
        use_container_width=True
    )

    st.link_button(
        "💼 LinkedIn",
        "https://www.linkedin.com/in/dyahel-aquilon-b951a5328/",
        use_container_width=True
    )

    st.link_button(
        "📞 Téléphone",
        "tel:+33648659647",
        use_container_width=True
    )
    st.divider()
    

    st.subheader("🎓 À propos du projet")

    with st.container(border=True):
        st.markdown("""
        Portfolio interactif développé avec
        **Python et Streamlit** dans le cadre du module
        **« LLMs & IA au service du marketing »**,
        encadré par **MATHEW Mano Joseph**.
        """)

tab_accueil, tab_dashboard, tab_projets, tab_ia = st.tabs(
    [
        "🏠 Accueil",
        "📊 Dashboard Marketing",
        "📁 Projets",
        "🤖 Assistant IA"
    ]
)


with tab_accueil:


    st.title("Mon Portfolio Data & Marketing")

    st.markdown("### Dyahel AQUILON")
    # Chiffres clés


    col1, col2, col3, col4 = st.columns(4)

    card_style = """
    background: rgba(236,72,153,0.12);
    border: 1px solid rgba(236,72,153,0.25);
    border-radius: 16px;
    padding: 20px;
    height: 150px;
    """

    with col1:
        st.markdown(f"""
        <div style="{card_style}">
            <div style="font-size:14px;color:#C9C9C9;">🎓 Formation</div>
            <div style="font-size:32px;font-weight:700;margin-top:15px;">
                EFREI
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div style="{card_style}">
            <div style="font-size:14px;color:#C9C9C9;">📊 Domaine</div>
            <div style="font-size:28px;font-weight:700;margin-top:15px;">
                Data & Marketing
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown(f"""
        <div style="{card_style}">
            <div style="font-size:14px;color:#C9C9C9;">🛠️ Outils</div>
            <div style="font-size:24px;font-weight:700;margin-top:15px;">
                Python • SQL
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col4:
        st.markdown(f"""
        <div style="{card_style}">
            <div style="font-size:14px;color:#C9C9C9;">🎯 Objectif</div>
            <div style="font-size:28px;font-weight:700;margin-top:15px;">
                Alternance
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    # Présentation

    with st.container(border=True):
        st.subheader("💡 À propos de moi")

        st.write("""
        Passionnée par la donnée et la compréhension des comportements utilisateurs,
        j'aime transformer des données complexes en informations claires et actionnables.

        Ce qui m'anime : comprendre ce que révèlent les données, d'identifier des tendances pertinentes et de transformer des informations complexes en indicateurs clairs et exploitables pour accompagner les décisions métiers.

        Au cours de mon parcours académique et professionnel, j'ai développé des compétences en **Python, SQL, Power BI, Création de contenu et analyse marketing**, avec une forte appétence pour le suivi de performance, la création de tableaux de bord et le pilotage d'indicateurs clés

        Mon objectif est d'aider les entreprises à piloter leur activité grâce à
        l'analyse, la visualisation de données et le suivi des performances.
        """)

    st.write("")
    with st.container(border=True):

        st.subheader("🎯 Recherche d'alternance")

        st.write("""
        Je recherche actuellement une alternance pour développer mes compétences
        dans des environnements orientés data, marketing et performance.
        """)
        col1, col2 = st.columns(2)

        with col1:
            st.success("📊 Data Analyst")
            st.success("📈 Business Intelligence Analyst")
            st.success("📣 Marketing Analyst")

        with col2:
            st.success("📱 Digital Marketing Analyst")
            st.success("📉 Data & Performance Analyst")
            st.success("📋 Chargée d'études")

    st.write("")
    #Je suis **Dyahel AQUILON**, étudiante en **Bachelor Data Marketing & IA à l’EFREI** et passionnée par l'analyse des données, la visualisation et l'aide à la décision.

    #Ce qui m'anime au quotidien est de comprendre ce que révèlent les données, d'identifier des tendances pertinentes et de transformer des informations complexes en indicateurs clairs et exploitables pour accompagner les décisions métiers.

    #Au cours de mon parcours académique et professionnel, j'ai développé des compétences en **Python, SQL, Power BI, Power Query, Excel et analyse marketing**, avec une forte appétence pour le suivi de performance, la création de tableaux de bord et le pilotage d'indicateurs clés.

    #Ce portfolio présente plusieurs projets mêlant **data analyse, data visualisation et marketing digital**, réalisés pour mettre en pratique mes apprentissages et démontrer ma capacité à transformer des données en analyses à forte valeur ajoutée.

    #🎯 **Je recherche actuellement une alternance** dans les domaines de :


    # Compétences
    with st.container(border=True):

        st.subheader("🛠️ Compétences")

        st.progress(90, text="Python")
        st.progress(85, text="Power BI")
        st.progress(80, text="SQL")
        st.progress(95, text="Marketing Digital")

    st.write("")

    # Portfolio

    with st.container(border=True):

        st.subheader("📁 Ce que vous trouverez dans ce portfolio")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.info("""
            📊 Dashboard Marketing

            Analyse de KPI,
            visualisations interactives,
            reporting.
            """)

        with col2:
            st.info("""
            📁 Études de cas

            Présentation de projets,
            analyses et recommandations.
            """)

        with col3:
            st.info("""
            🤖 Assistant IA

            Découverte de mon profil,
            de mes compétences et de mes projets.
            """)

    st.write("")

with tab_dashboard:
    render_dashboard(DOSSIER_PROJET / "dataset_marketing_streamlit.csv")


with tab_projets:
    render_projects()




# ÉTAPE 1 — Importer les bibliothèques nécessaires
# Ces imports peuvent aussi être placés en haut de votre app.py.

with tab_ia:

    # ÉTAPE 2 — Centraliser les textes et les réglages
    # À PERSONNALISER : modifier les réponses lorsque votre profil évolue.
    # Les clés spécifiques évitent les conflits avec les autres onglets.
    CHAT_MESSAGES_KEY = "portfolio_chat_messages"
    CHAT_INPUT_KEY = "portfolio_chat_input"

    # À PERSONNALISER : hauteur de la conversation, en pixels.
    CHAT_HISTORY_HEIGHT = 430

    # Définir le chemin de l'image du chatbot.
    CHAT_AVATAR_PATH = (
        Path(__file__).resolve().parent
        / "assets"
        / "chatbot"
        / "avatar.png"
    )

    CHAT_WELCOME = (
        "Bonjour, je suis Dy.AI, l’assistant IA de **Dyahel AQUILON**.\n\n"
        "Je peux vous présenter sa formation, ses compétences, ses expériences "
        "et ses projets. Que souhaitez-vous découvrir ?"
    )

    CHAT_RESPONSES = {
        "presentation": (

            "Dyahel AQUILON est étudiante en troisième année de Bachelor "
            "Data Marketing & Intelligence Artificielle à l’EFREI.\n\n"

            "Sa formation lui permet de construire un double profil : comprendre "
            "les enjeux du marketing digital et utiliser les données pour analyser "
            "les performances et éclairer les décisions.\n\n"

            "Elle développe des compétences en programmation Python, SQL, analyse "
            "de données, visualisation et Business Intelligence, en complément "
            "de ses connaissances en marketing digital, acquisition et compréhension "
            "des comportements utilisateurs.\n\n"

            "Son parcours comprend également une mobilité à l’Asia Pacific University, "
            "en Malaisie, où elle a notamment réalisé un projet Power BI consacré "
            "au tourisme. Cette expérience internationale nourrit sa curiosité "
            "et son intérêt pour des environnements variés."
        ),

        "formation": (
            "Dyahel suit un **Bachelor Data Marketing & IA à l’EFREI**.\n\n"
            "Sa formation lui permet de développer ses compétences en analyse "
            "de données, marketing digital et intelligence artificielle."
        ),

        "competences": (
            "Parmi les outils utilisés dans ses projets :\n\n"
            "- **Python**\n"
            "- **Pandas**\n"
            "- **Streamlit**\n"
            "- **Plotly**\n\n"
            "Elle développe notamment des applications de visualisation "
            "de données."
        ),

        "experiences": (
            "Dyahel a notamment acquis de l’expérience chez **Fluow**, "
            "sur le projet **Véligo Location**, ainsi que chez **Goélia**.\n\n"
            "Ses missions ont porté sur l’analyse des performances digitales, "
            "le suivi des KPI et le reporting."
        ),

        "projets": (
            "Dyahel développe un **dashboard marketing interactif avec Python "
            "et Streamlit**.\n\n"
            "Ce projet permet de visualiser des indicateurs marketing, "
            "d’explorer les données et d’analyser les performances "
            "des campagnes.\n\n"
            "Vous pouvez consulter ses réalisations dans l’onglet "
            "**Mes projets**."
        ),

        "objectifs": (
            "Son objectif professionnel est de développer ses compétences "
            "en **analyse de données** et de contribuer à des projets "
            "permettant de transformer les données en informations utiles "
            "à la décision."
        ),

        "inconnue": (
            "Je n’ai pas encore d’information précise pour répondre "
            "à cette question.\n\n"
            "Vous pouvez m’interroger sur **sa formation**, "
            "**ses compétences**, **ses expériences**, **ses projets** "
            "ou **ses objectifs professionnels**."
        ),
    }

    # À PERSONNALISER : chaque suggestion contient :
    # un identifiant unique, le texte du bouton et la question envoyée.
    CHAT_SUGGESTIONS = [
        (
            "formation",
            "Formation",
            "Quelle est sa formation ?",
        ),
        (
            "competences",
            "Compétences",
            "Quelles sont ses compétences ?",
        ),
        (
            "experiences",
            "Expériences",
            "Quelles sont ses expériences professionnelles ?",
        ),
        (
            "projets",
            "Projets",
            "Quels sont ses projets ?",
        ),
    ]

    # ÉTAPE 3 — Reconnaître les questions avec ou sans accents
    def normaliser_question_chat(texte):
        # Passer en minuscules et séparer les accents des lettres.
        texte = unicodedata.normalize("NFD", texte.casefold())

        # Retirer les accents.
        texte = "".join(
            caractere
            for caractere in texte
            if unicodedata.category(caractere) != "Mn"
        )

        # Simplifier les espaces et la ponctuation.
        return " ".join(re.findall(r"\w+", texte))

    def reponse_chatbot(question):
        texte = normaliser_question_chat(question)
        mots = set(texte.split())

        # Chercher des mots entiers évite les correspondances accidentelles
        # à l'intérieur d'autres mots.
        # À PERSONNALISER : ajouter ici les variantes à reconnaître.
        regles = [
            (
                "formation",
                {
                    "formation", "formations", "etude", "etudes",
                    "ecole", "efrei",
                },
            ),
            (
                "competences",
                {
                    "competence", "competences", "outil", "outils",
                    "technologie", "technologies", "python", "pandas",
                    "streamlit", "plotly",
                },
            ),
            (
                "experiences",
                {
                    "experience", "experiences", "entreprise",
                    "entreprises", "travail", "stage", "stages",
                    "fluow", "veligo", "goelia",
                },
            ),
            (
                "projets",
                {
                    "projet", "projets", "portfolio",
                    "dashboard", "dashboards",
                },
            ),
            (
                "objectifs",
                {
                    "objectif", "objectifs", "avenir", "alternance",
                },
            ),
            (
                "presentation",
                {
                    "presentation", "presente", "profil", "parcours",
                },
            ),
        ]

        for sujet, mots_cles in regles:
            if mots & mots_cles:
                return CHAT_RESPONSES[sujet]

        if "qui est" in texte or "qui es" in texte:
            return CHAT_RESPONSES["presentation"]

        # Les salutations sont traitées après les sujets.
        # Ainsi, « Bonjour, quelle est sa formation ? » reçoit bien
        # la réponse sur la formation.
        if mots & {"bonjour", "salut", "hello", "bonsoir"}:
            return CHAT_WELCOME

        if mots & {"merci", "remerciements"}:
            return (
                "Avec plaisir. Souhaitez-vous découvrir un autre aspect "
                "du profil de Dyahel ?"
            )

        return CHAT_RESPONSES["inconnue"]

    # ÉTAPE 4 — Initialiser l'historique de la conversation
    # session_state conserve les messages entre les interactions
    # pendant la session Streamlit.
    if CHAT_MESSAGES_KEY not in st.session_state:
        st.session_state[CHAT_MESSAGES_KEY] = [
            {
                "role": "Dy.AI",
                "content": CHAT_WELCOME,
            }
        ]

    # ÉTAPE 5 — Traiter les messages avec des callbacks
    # Un callback s'exécute avant le réaffichage de l'interface.
    # Le nouvel échange sera donc immédiatement présent dans l'historique.
    def traiter_question_chat(question):
        question = str(question or "").strip()

        # Ignorer les messages vides sans bloquer les autres onglets.
        if not question:
            return

        reponse = reponse_chatbot(question)

        # Ajouter la question et la réponse une seule fois.
        st.session_state[CHAT_MESSAGES_KEY] = [
            *st.session_state[CHAT_MESSAGES_KEY],
            {
                "role": "user",
                "content": question,
            },
            {
                "role": "assistant",
                "content": reponse,
            },
        ]

    def envoyer_question_chat():
        # Récupérer la question envoyée depuis le champ de saisie.
        question = st.session_state.get(CHAT_INPUT_KEY, "")
        traiter_question_chat(question)

    def reinitialiser_chat():
        # Réinitialiser uniquement le chatbot.
        # Les filtres du dashboard et les projets restent inchangés.
        st.session_state[CHAT_MESSAGES_KEY] = [
            {
                "role": "assistant",
                "content": CHAT_WELCOME,
            }
        ]

        st.session_state[CHAT_INPUT_KEY] = ""

    # ÉTAPE 6 — Préparer l'avatar sans réduire sa résolution
    # Remplacer l'ancienne interface (étapes 6 à 10) par tout ce bloc.
    # Conserver vos réponses, vos fonctions et l'initialisation de l'historique.
    import base64
    import mimetypes

    # Créer une icône robot avec le rose du portfolio.
    robot_svg = """
    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
        <rect width="64" height="64" rx="16" fill="#EC4899"/>
        <g fill="none" stroke="#17131C" stroke-width="3"
           stroke-linecap="round" stroke-linejoin="round">
            <rect x="16" y="23" width="32" height="26" rx="7"/>
            <path d="M32 23v-7 M12 32v8 M52 32v8 M26 42h12"/>
        </g>
        <circle cx="32" cy="14" r="3" fill="#17131C"/>
        <circle cx="25" cy="33" r="3" fill="#17131C"/>
        <circle cx="39" cy="33" r="3" fill="#17131C"/>
    </svg>
    """

    CHAT_ROBOT_AVATAR = (
        "data:image/svg+xml;base64,"
        + base64.b64encode(robot_svg.encode("utf-8")).decode("ascii")
    )

    # Réutiliser le chemin déjà défini dans votre application.
    # À PERSONNALISER si nécessaire : conserver l'extension réelle de l'image.
    avatar_path = globals().get("CHAT_AVATAR_PATH")
    if avatar_path is None:
        avatar_path = Path(__file__).resolve().parent / "assets/chatbot/avatar.webp"
    avatar_path = Path(avatar_path)

    avatar_html = ""
    try:
        if avatar_path.is_file():
            mime = mimetypes.guess_type(str(avatar_path))[0] or "image/png"
            encoded = base64.b64encode(avatar_path.read_bytes()).decode("ascii")
            avatar_html = (
                '<div class="dyai-avatar">'
                f'<img src="data:{mime};base64,{encoded}" '
                'alt="Avatar de l’assistant DY.AI">'
                '</div>'
            )
    except OSError:
        # L'interface reste utilisable si l'image n'est pas accessible.
        avatar_html = ""

    # ÉTAPE 7 — Définir un style limité à cette interface
    # Aucun sélecteur global ni classe interne de Streamlit.
    st.markdown("""
    <style>
    .st-key-dyai_interface .dyai-header {
        display:flex; align-items:center; gap:24px;
        padding:8px 0 24px; margin-bottom:8px;
        border-bottom:1px solid rgba(148,148,160,.2);
    }
    .st-key-dyai_interface .dyai-avatar {
        width:120px; height:140px; flex:0 0 120px;
    }
    .st-key-dyai_interface .dyai-avatar img {
        display:block; width:100%; height:100%; object-fit:contain;
    }
    .st-key-dyai_interface .dyai-copy { min-width:0; }
    .st-key-dyai_interface .dyai-eyebrow {
        margin:0 0 9px; font-size:.72rem; font-weight:600;
        letter-spacing:.12em; color:#F9A8D4;
    }
    .st-key-dyai_interface .dyai-title {
        margin:0 0 10px; padding:0; font-size:2.65rem;
        line-height:1.1; font-weight:700; letter-spacing:-.03em;
    }
    .st-key-dyai_interface .dyai-intro {
        margin:0; font-size:1rem; line-height:1.6;
        opacity:.8; max-width:540px;
    }
    .st-key-dyai_interface .st-key-dyai_toolbar button {
        border-radius:10px; font-size:.85rem;
    }
    .st-key-dyai_interface .st-key-dyai_suggestions button {
        border-radius:999px; border-color:rgba(236,72,153,.3);
        background:rgba(236,72,153,.06); font-size:.9rem;
    }
    .st-key-dyai_interface .st-key-dyai_suggestions button:hover {
        border-color:#EC4899; color:#F9A8D4;
        background:rgba(236,72,153,.12);
    }
    .st-key-dyai_interface .st-key-dyai_suggestions button:focus-visible {
        outline:2px solid #EC4899; outline-offset:3px;
    }
    @media (max-width:600px) {
        .st-key-dyai_interface .dyai-header { gap:16px; }
        .st-key-dyai_interface .dyai-avatar {
            width:88px; height:104px; flex-basis:88px;
        }
        .st-key-dyai_interface .dyai-title { font-size:2rem; }
        .st-key-dyai_interface .dyai-intro { font-size:.9rem; }
    }
    </style>
    """, unsafe_allow_html=True)

    # ÉTAPE 8 — Centrer l'interface et regrouper avatar, nom et présentation
    with st.container(horizontal=True, horizontal_alignment="center"):
        with st.container(width=980, key="dyai_interface"):
            # Une seule balise complète : les widgets suivants restent natifs.
            st.markdown(
                '<header class="dyai-header">'
                f'{avatar_html}'
                '<div class="dyai-copy">'
                '<p class="dyai-eyebrow">ASSISTANT DU PORTFOLIO</p>'
                '<h1 class="dyai-title">DY.AI</h1>'
                '<p class="dyai-intro">'
                'Découvrez le double profil data et marketing de Dyahel AQUILON.'
                '</p>'
                '</div></header>',
                unsafe_allow_html=True,
            )

            # ÉTAPE 9 — Garder l'action de réinitialisation près de la conversation
            conversation_started = len(st.session_state[CHAT_MESSAGES_KEY]) > 1
            with st.container(horizontal=True, horizontal_alignment="distribute",
                              vertical_alignment="center", key="dyai_toolbar"):
                st.caption("Votre conversation")
                st.button(
                    "Nouvelle conversation",
                    key="portfolio_chat_reset",
                    on_click=reinitialiser_chat,
                    disabled=not conversation_started,
                )

            # Icône utilisateur neutre, sans fond coloré.
            utilisateur_svg = """
            <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"
                 fill="none" stroke="#B8BAC4" stroke-width="3"
                 stroke-linecap="round">
                <circle cx="32" cy="22" r="10"/>
                <path d="M13 54c0-12 8-20 19-20s19 8 19 20"/>
            </svg>
            """

            CHAT_USER_AVATAR = (
                "data:image/svg+xml;base64,"
                + base64.b64encode(
                    utilisateur_svg.encode("utf-8")
                ).decode("ascii")
            )

            # ÉTAPE 10 — Afficher l’historique de la conversation
            # La zone est plus compacte avant le premier échange.
            history_height = 260 if not conversation_started else 430

            with st.container(
                height=history_height,
                border=True,
                key="portfolio_chat_history",
                autoscroll=True,
            ):
                for message in st.session_state[CHAT_MESSAGES_KEY]:

                    # Utiliser le robot rose pour les réponses de l’assistant.
                    with st.chat_message(
                        message["role"],
                        avatar=(
                            CHAT_ROBOT_AVATAR
                            if message["role"] == "assistant"
                            else CHAT_USER_AVATAR
                        ),
                    ):
                        # Afficher le nom de l’auteur.
                        st.caption(
                            "Vous"
                            if message["role"] == "user"
                            else "DY.AI"
                        )

                        # Afficher la question en texte brut et la réponse
                        # en Markdown pour conserver sa mise en forme.
                        if message["role"] == "user":
                            st.text(message["content"])
                        else:
                            st.markdown(message["content"])

            # ÉTAPE 11 — Proposer des questions avant le premier échange
            # Les suggestions disparaissent une fois la conversation commencée.
            if not conversation_started:
                st.caption("Un sujet pour commencer")

                with st.container(
                    horizontal=True,
                    gap="small",
                    key="dyai_suggestions",
                ):
                    for identifiant, libelle, question in CHAT_SUGGESTIONS:
                        st.button(
                            libelle,
                            key="portfolio_chat_suggestion_" + identifiant,
                            on_click=traiter_question_chat,
                            args=(question,),
                        )

            # ÉTAPE 12 — Afficher la saisie sous la conversation
            st.chat_input(
                "Que souhaitez-vous savoir sur Dyahel ?",
                key=CHAT_INPUT_KEY,
                max_chars=1000,
                on_submit=envoyer_question_chat,
            )

            st.caption(
                "Réponses préparées à partir des informations du portfolio."
            )




