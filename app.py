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

    # ÉTAPE 1 — Présenter le positionnement du portfolio
    st.title("Mon Portfolio Data, Marketing & Communication")
    st.markdown("### Dyahel AQUILON")

        # ÉTAPE 2 — Afficher trois cartes, sans la carte Outils
    col1, col2, col3 = st.columns(3)

    card_style = """
    background: rgba(236,72,153,0.12);
    border: 1px solid rgba(236,72,153,0.25);
    border-radius: 16px;
    padding: 20px;
    min-height: 160px;
    box-sizing: border-box;
    """

    with col1:
        st.markdown(f"""
        <div style="{card_style}">
            <div style="font-size:14px;color:#C9C9C9;">
                🎓 Formation
            </div>
            <div style="font-size:32px;font-weight:700;margin-top:15px;">
                EFREI
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div style="{card_style}">
            <div style="font-size:14px;color:#C9C9C9;">
                📊 Domaines
            </div>
            <div style="font-size:22px;font-weight:700;
                        line-height:1.3;margin-top:15px;">
                Data & Marketing<br>
                Communication & IA
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown(f"""
        <div style="{card_style}">
            <div style="font-size:14px;color:#C9C9C9;">
                🎯 Objectif
            </div>
            <div style="font-size:28px;font-weight:700;margin-top:15px;">
                Alternance
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    # ÉTAPE 3 — Expliquer le lien entre data, marketing et communication
    with st.container(border=True):
        st.subheader("💡 À propos de moi")

        st.markdown("""
Je suis **Dyahel AQUILON**, étudiante en troisième année de
**Bachelor Data Marketing & Intelligence Artificielle à l’EFREI**.

Curieuse et créative, j’aime comprendre les comportements des publics,
concevoir des contenus et analyser les performances des actions digitales.
Mon parcours me permet de développer un **double profil analytique et créatif**.

Côté data, je mobilise **Python, SQL, Excel et Power BI** pour explorer
des données, suivre des indicateurs et construire des tableaux de bord.
Côté marketing et communication, je crée des **visuels, des publications,
des contenus web et des vidéos**, en réfléchissant au message et au public visé.

Mes expériences chez **Véligo Location et Goélia** m’ont permis de contribuer
à la création de contenus, à la rédaction SEO et au suivi des performances
digitales. Elles ont renforcé mon intérêt pour des missions qui associent
**créativité, compréhension des publics et analyse des résultats**.
        """)

    st.write("")

    # ÉTAPE 4 — Présenter les deux orientations de recherche
    # Les deux colonnes conservent l'organisation de votre version initiale.
    with st.container(border=True):
        st.subheader("🎯 Recherche d’alternance")

        st.markdown("""
Je recherche une **alternance en Île-de-France**, en analyse de données
ou en marketing et communication digitale.

Je souhaite mettre mes compétences au service de projets concrets :
**analyser des résultats, créer des contenus et contribuer à la visibilité
d’une marque**.
        """)

        col1, col2 = st.columns(2)

        with col1:
            st.markdown("**Data & analyse**")

            st.success("📊 Data Analyst")
            st.success("📈 Analyste BI & Reporting")
            st.success("📋 Marketing / Digital Analyst")

        with col2:
            st.markdown("**Marketing & communication**")

            st.success("📱 Community Manager")
            st.success("📣 Chargée de communication digitale")
            st.success("✏️ Assistante marketing digital")

        # À PERSONNALISER : compléter uniquement les informations confirmées.
        # Les valeurs vides ne sont pas affichées.
        informations_alternance = {
            "Disponibilité": "",
            "Rythme": "",
            "Durée": "",
        }

        for libelle, valeur in informations_alternance.items():
            if valeur.strip():
                st.caption(f"{libelle} : {valeur}")

    st.write("")

    # ÉTAPE 5 — Présenter les outils avec des jauges
    # À PERSONNALISER : les valeurs correspondent à une autoévaluation.
    # Chaque valeur doit être comprise entre 0 et 100.
    with st.container(border=True):
        st.subheader("🛠️ Outils & compétences")

        st.caption("Niveaux estimés selon mon aisance dans mes projets.")

        col1, col2 = st.columns(2)

        with col1:
            st.markdown("**Data & web**")

            st.progress(85, text="Python — 85 %")
            st.progress(85, text="Power BI — 85 %")
            st.progress(90, text="WordPress — 90 %")

        with col2:
            st.markdown("**Création de contenu**")

            st.progress(90, text="CapCut — 90 %")
            st.progress(85, text="Illustrator — 85 %")
            st.progress(80, text="Photoshop — 80 %")

    st.write("")

    # ÉTAPE 6 — Conserver les trois blocs de présentation du portfolio
    with st.container(border=True):
        st.subheader("📁 Ce que vous trouverez dans ce portfolio")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.info("""
**📊 Dashboard Marketing**

Exploration de données marketing simulées,
suivi des KPI et visualisations interactives
pour comprendre les performances.
            """)

        with col2:
            st.info("""
**📁 Projets & créations**

Tableaux de bord, carrousel LinkedIn,
infographie, identité visuelle,
campagne de sensibilisation, vidéo et UX/UI.
            """)

        with col3:
            st.info("""
**🤖 Assistant DY.AI**

Découverte de mon parcours,
de mes expériences et de mes compétences
en data, marketing et communication.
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

    # ÉTAPE 1 — Présenter le double profil dans le message d'accueil
    CHAT_WELCOME = (
        "Bonjour, je suis **DY.AI**, l’assistant du portfolio de Dyahel AQUILON.\n\n"
        "Découvrez son double profil **data, marketing et communication**, "
        "ses expériences et ses réalisations. Que souhaitez-vous savoir ?"
    )

    # ÉTAPE 2 — Centraliser les réponses préparées
    # À PERSONNALISER : ajouter uniquement des expériences et outils réellement utilisés.
    CHAT_RESPONSES = {
        "presentation": (
            "Dyahel AQUILON est étudiante en **troisième année de Bachelor Data "
            "Marketing & IA à l’EFREI**.\n\n"
            "Son double profil associe **analyse de données** et **marketing et communictaion digital** : "
            "elle s’intéresse à la compréhension des publics, à la création de contenus "
            "et au suivi des performances.\n\n"
            "Elle recherche une alternance en **Data Analysis**, en **Marketing Digital** ou en **Business Intelligence**, en Île-de-France."
        ),
        "formation": (
            "Dyahel suit un **Bachelor Data Marketing & Intelligence Artificielle "
            "à l’EFREI**, en troisième année.\n\n"
            "Sa formation combine programmation, analyse et visualisation de données, "
            "marketing digital et intelligence artificielle.\n\n"
            "Elle a également effectué une mobilité à l’**Asia Pacific University "
            "en Malaisie**, où elle a notamment réalisé un projet Power BI sur le tourisme."
        ),
        "competences": (
            "Ses compétences se répartissent en deux volets complémentaires :\n\n"
            "**Data et reporting**\n"
            "- Python, Pandas et NumPy pour préparer et analyser des données.\n"
            "- SQL et Excel pour manipuler et structurer l’information.\n"
            "- Power BI, Streamlit et des bibliothèques de visualisation pour présenter des indicateurs.\n\n"
            "**Marketing et communication**\n"
            "- Création de visuels, rédaction de publications et de contenus web.\n"
            "- SEO, newsletters avec Brevo et suivi des performances digitales.\n"
            "- Illustrator, Photoshop, Figma et CapCut pour des réalisations graphiques, des interfaces et des vidéos."
        ),
        "data": (
            "**Pour une alternance Data Analyst**, Dyahel met en avant la préparation "
            "de données, l’analyse des performances et la conception de tableaux de bord.\n\n"
            "Elle développe ses compétences avec **Python, Pandas, SQL, Excel, "
            "Power Query et Power BI**. Son portfolio comporte un dashboard marketing "
            "interactif construit avec Streamlit sur des données simulées.\n\n"
            "Ses stages chez Véligo Location et Goélia l’ont également familiarisée "
            "avec le suivi des KPI et le reporting de performances digitales."
        ),
        "marketing et communication": (
            "**Pour une alternance en marketing ou communication digital**, "
            "Dyahel met en avant la création de contenus et sa capacité à en analyser les performances.\n\n"
            "Chez Véligo Location, elle a contribué à la création de visuels et à la "
            "rédaction de publications pour **Facebook, Instagram et LinkedIn**, ainsi "
            "qu’à des newsletters avec Brevo. Chez Goélia, elle a notamment rédigé "
            "une dizaine d’articles optimisés pour le SEO et participé à la mise à jour des contenus web.\n\n"
            "Ses réalisations sont disponibles dans la partie PROJETS de ce portofolio. "
            "Elle souhaite aussi développer ses compétences dans l’animation des communautés."
        ),
        "experiences": (
            "**FLUOW — Véligo Location | Mai à juillet 2025**\n\n"
            "Création de visuels et rédaction de publications pour les réseaux sociaux, "
            "newsletters avec Brevo, optimisation de contenus et suivi des performances "
            "avec Piano Analytics.\n\n"
            "**Goélia | Juin à août 2026**\n\n"
            "Mise à jour des contenus web, rédaction d’une dizaine d’articles SEO, "
            "création de visuels, reporting avec Google Analytics et préparation de données dans Excel.\n\n"
            "Ces expériences associent **production de contenus** et **analyse des résultats**."
        ),
        "projets": (
            "Le portfolio présente des réalisations qui associent "
            "**analyse de données, marketing et communication visuelle** :\n\n"

            "- **Dashboard marketing multicanal** : application Python et Streamlit "
            "pour explorer des données simulées, suivre des KPI et comparer les canaux.\n\n"

            "- **Carrousel LinkedIn et infographie sur le café** : création graphique "
            "et présentation d’informations chiffrées avec Illustrator.\n\n"

            "- **Refonte d’une interface d’escape game** : proposition réalisée "
            "sur Figma, présentée avec une comparaison avant/après.\n\n"

            "- **Vidéo Cominthesky** : création d’une vidéo de présentation "
            "dans le cadre d’une candidature.\n\n"

            "- **Logo Outoria** : création sur Illustrator de l’identité d’une "
            "marque fictive qui encourage un usage plus équilibré des écrans.\n\n"

            "- **Outoria — Sortez du cadre** : réalisation sur Photoshop d’un "
            "photomontage et d’un concept board qui invitent à vivre au-delà des écrans.\n\n"

            "- **#AFFICHELA - Jusqu’où irais-tu ?** : conception d’une campagne "
            "étudiante de sensibilisation aux dérives de l’exposition en ligne. "
            "Le projet comprend la stratégie de communication, les publics visés, "
            "le message, un concept de jeu interactif, la direction artistique "
            "et un concept board réalisé sur Photoshop.\n\n"

            "Ces projets illustrent sa capacité à **structurer l’information, "
            "concevoir des contenus et relier une réalisation à un objectif**.\n\n"

            "Les fiches et les visuels sont accessibles dans **Projets**. "
            "Le dashboard interactif se trouve dans **Dashboard Marketing**."
        ),
        "objectifs": (
            "Dyahel recherche une alternance en **analyse de données** ou en "
            "**marketing et communication digital**.\n\n"
            "Elle souhaite contribuer à des missions concrètes : analyser et "
            "présenter des résultats, créer des contenus et suivre leurs performances. "
            "Son fil conducteur est de relier la compréhension des publics à des actions utiles."
        ),
        "disponibilite": (
            "Dyahel recherche une alternance en **Île-de-France**.\n\n"
            "Elle est disponible dès que possible pour une durée d'1 an minimum de préférence. Son rythme est d'1 semaine à l'école et 2 semaines en entreprise."
            "Ses coordonnées sont disponibles dans la barre latérale."
        ),
        "inconnue": (
            "Je ne dispose pas encore d’une réponse précise sur ce point.\n\n"
            "Vous pouvez me demander des informations sur **son profil data**, "
            "**son profil marketing et communication digital**, sa formation, ses expériences ou ses projets."
        ),
    }

    # ÉTAPE 3 — Donner un point d'entrée à chaque type de recruteur
    CHAT_SUGGESTIONS = [
        ("data", "Profil data", "Quel est son profil pour une alternance Data Analyst ?"),
        ("communication", "Profil marketing et communication digital ", "Quel est son profil pour une alternance en marketing ou communication digital ?"),
        ("experiences", "Expériences", "Quelles sont ses expériences professionnelles ?"),
        ("projets", "Projets", "Quels sont ses projets ?"),
    ]

    # ÉTAPE 4 — Reconnaître les sujets avec ou sans accents
    def normaliser_question_chat(texte):
        texte = unicodedata.normalize("NFD", texte.casefold())
        texte = "".join(c for c in texte if unicodedata.category(c) != "Mn")
        return " ".join(re.findall(r"\w+", texte))

    def reponse_chatbot(question):
        texte = normaliser_question_chat(question)
        mots = set(texte.split())

        profil_data = bool(mots & {
            "data", "analyst", "analyse", "analyses", "python", "sql", "pandas",
            "numpy", "excel", "power", "bi", "reporting", "analytics",
        })
        profil_communication = bool(mots & {
            "community", "communication", "contenu", "contenus", "redaction",
            "social", "sociaux", "instagram", "facebook", "linkedin", "illustrator",
            "photoshop", "capcut", "video", "videos", "newsletter", "newsletters", "seo",
        })

        # Reconnaître d'abord la nature de la question.
        if mots & {"formation", "formations", "etude", "etudes", "ecole", "efrei"}:
            return CHAT_RESPONSES["formation"]
        if mots & {"experience", "experiences", "entreprise", "entreprises", "stage",
                   "stages", "travail", "fluow", "veligo", "goelia"}:
            return CHAT_RESPONSES["experiences"]
        if mots & {"disponible", "disponibilite", "disponibilites", "rythme", "duree", "debut"}:
            return CHAT_RESPONSES["disponibilite"]
        if mots & {"competence", "competences", "outil", "outils", "technologie", "technologies"}:
            if profil_data and not profil_communication:
                return CHAT_RESPONSES["data"]
            if profil_communication and not profil_data:
                return CHAT_RESPONSES["communication"]
            return CHAT_RESPONSES["competences"]
        if mots & {"projet", "projets", "portfolio", "dashboard", "dashboards",
                   "carrousel", "infographie", "figma", "cominthesky"}:
            return CHAT_RESPONSES["projets"]

        # Puis adapter la réponse au profil demandé.
        if profil_data and profil_communication:
            return CHAT_RESPONSES["competences"]
        if profil_data:
            return CHAT_RESPONSES["data"]
        if profil_communication:
            return CHAT_RESPONSES["communication"]
        if mots & {"objectif", "objectifs", "avenir", "alternance", "contrat"}:
            return CHAT_RESPONSES["objectifs"]
        if mots & {"presentation", "presente", "profil", "parcours"} or "qui est" in texte or "qui es" in texte:
            return CHAT_RESPONSES["presentation"]
        if mots & {"bonjour", "salut", "hello", "bonsoir"}:
            return CHAT_WELCOME
        if "merci" in mots:
            return "Avec plaisir. Souhaitez-vous découvrir un autre aspect du profil de Dyahel ?"
        return CHAT_RESPONSES["inconnue"]

    # ÉTAPE 5 — Initialiser l'historique et actualiser uniquement le message d'accueil
    # Les anciens échanges restent conservés. « assistant » est le rôle technique ;
    # le nom DY.AI reste affiché par votre interface existante.
    if not st.session_state.get(CHAT_MESSAGES_KEY):
        st.session_state[CHAT_MESSAGES_KEY] = [
            {"role": "assistant", "content": CHAT_WELCOME}
        ]
    else:
        st.session_state[CHAT_MESSAGES_KEY][0] = {
            "role": "assistant", "content": CHAT_WELCOME
        }

    # ÉTAPE 6 — Conserver les mêmes callbacks pour votre interface actuelle
    def traiter_question_chat(question):
        question = str(question or "").strip()
        if not question:
            return
        st.session_state[CHAT_MESSAGES_KEY] = [
            *st.session_state[CHAT_MESSAGES_KEY],
            {"role": "user", "content": question},
            {"role": "assistant", "content": reponse_chatbot(question)},
        ]

    def envoyer_question_chat():
        traiter_question_chat(st.session_state.get(CHAT_INPUT_KEY, ""))

    def reinitialiser_chat():
        st.session_state[CHAT_MESSAGES_KEY] = [
            {"role": "assistant", "content": CHAT_WELCOME}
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




