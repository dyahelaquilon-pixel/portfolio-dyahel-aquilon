"""Onglet Mes projets — appeler render_projects() une fois dans tab_projets.

Compatible avec Streamlit >= 1.49. Aucun appel réseau, JavaScript ou iframe.
Pillow est déjà une dépendance de Streamlit ; aucun paquet esthétique ajouté.
"""

# ÉTAPE 1 — Importer les bibliothèques
import base64
from html import escape
from io import BytesIO
from pathlib import Path
from urllib.parse import urlsplit

import streamlit as st
from PIL import Image, ImageOps


# ÉTAPE 2 — Définir les chemins des images
# Les chemins restent valides quel que soit le dossier de lancement de Streamlit.
BASE_DIR = Path(__file__).resolve().parent
ASSETS = BASE_DIR / "assets" / "projets"
PREFIX = "portfolio_projects__"


# ÉTAPE 3 — Renseigner les projets
# À PERSONNALISER : tous les contenus sont centralisés ici.
# Une chaîne vide ou une liste vide masque la section correspondante.
# Chaque id doit être unique, stable et sans espace (ex. : linkedin, escape_game).
# images=[] représente un projet sans image. Un chemin manquant garde sa place.
# Les images sont configurées en PNG : conserver leur extension réelle.
PROJECTS = [
    {
        "id": "linkedin",
        "type": "carousel",
        "title": "Le café dans le monde — carrousel LinkedIn",
        "category": "Création de contenu",
        "description": "Un sujet présenté sous forme de carrousel : les chiffres derrière notre café du matin.",
        "tools": ["Illustrator"],
        # La première diapositive sert aussi de couverture à la carte.
        "cover": {"path": "linkedin/slide_01.png", "caption": "Le café dans le monde — première page du carrousel de Dyahel AQUILON"},
        "images": [
            {"path": path.relative_to(ASSETS).as_posix(),
             "caption": f"Le café dans le monde — diapositive {index}"}
            for index, path in enumerate(
                sorted(path for path in (ASSETS / "linkedin").glob("slide_*.png") if path.is_file()),
                start=1,
            )
        ],
        # Toutes les pages PNG sont incluses, sans nombre imposé.
        # À PERSONNALISER : nommer les fichiers slide_01.png, slide_02.png, etc.
        # Relancer Streamlit après avoir ajouté les fichiers, chargés à l'import.
                # CONTEXTE — Présenter le cadre étudiant et la demande du brief
        "context": (
            "Réalisé dans le cadre du module « Data en image » à l’EFREI, "
            "ce projet étudiant consistait à transformer des données réelles "
            "en contenus visuels accessibles au grand public. Le brief demandait "
            "de sélectionner des chiffres sourcés et de les présenter sur "
            "Illustrator dans deux formats : un carrousel LinkedIn et une "
            "infographie A4.\n\n"
            "Mon carrousel « Le café dans le monde » répond à cette demande "
            "en utilisant un sujet du quotidien pour présenter des informations "
            "sur sa production, sa consommation et son impact environnemental."
        ),

        # OBJECTIF — Expliquer l'utilité du contenu pour son public
        "objective": (
            "Rendre des informations chiffrées sur le café compréhensibles "
            "et intéressantes à travers une lecture progressive, adaptée "
            "au format carrousel sur LinkedIn."
        ),

        # RÔLE — Décrire le travail réalisé
        "role": (
            "Conception éditoriale et graphique du carrousel sur Illustrator : "
            "sélection des informations, rédaction des textes courts, "
            "organisation des diapositives et mise en page."
        ),

        # DÉMARCHE — Résumer les principales étapes du projet
        "steps": [
            (
                "Définir un angle autour du café dans le monde, "
                "de sa production à sa consommation."
            ),
            (
                "Sélectionner les informations chiffrées et leurs références "
                "pour construire le contenu."
            ),
            (
                "Organiser les informations dans un fil de lecture, "
                "avec une couverture qui introduit le sujet."
            ),
            (
                "Associer les chiffres à des textes courts et à des "
                "éléments graphiques pour faciliter leur compréhension."
            ),
            (
                "Mettre en page les diapositives sur Illustrator "
                "en conservant une identité visuelle cohérente."
            ),
        ],

        # CHOIX — Relier les décisions graphiques à leur intention
        "choices": [
            (
                "Partir du café du matin pour introduire un sujet familier "
                "et donner envie de découvrir les données qui se cachent derrière."
            ),
            (
                "Utiliser une palette de bruns et de beiges, ainsi que des "
                "illustrations de grains, pour rappeler l’univers du café."
            ),
            (
                "Hiérarchiser les titres, les chiffres et les explications "
                "pour permettre une lecture rapide."
            ),
            (
                "Répartir le contenu sur plusieurs diapositives pour "
                "accompagner la découverte des informations progressivement."
            ),
        ],

        # APPRENTISSAGES — À PERSONNALISER selon votre retour d'expérience
        "learning": (
            "Ce projet m’a permis de travailler la synthèse d’informations, "
            "la hiérarchie visuelle et la mise en récit de données. "
            "Il fait le lien entre mon intérêt pour l’analyse et mes "
            "compétences en création de contenus."
        ),
        "external_url": "",  # À PERSONNALISER : URL https de la publication.
        "external_label": "Voir la publication LinkedIn",
    },
    {
        "id": "escape_game",
        "type": "before_after",
        "title": "Refonte d’une interface d’escape game",
        "category": "UX/UI",
        "description": "L’interface initiale et ma proposition réalisée sur Figma.",
        "tools": ["Figma"],
        "cover": {"path": "escape_game/couverture.png", "caption": "Aperçu de ma proposition d’interface d’escape game"},
        "before": {"path": "escape_game/avant.png", "caption": "Avant — interface initiale du site d’escape game"},
        "after": {"path": "escape_game/apres.png", "caption": "Après — ma proposition d’interface réalisée sur Figma"},
        # À PERSONNALISER : True pour forcer la lecture séparée, même si les
        # captures sont courtes. Sinon, détection des images hauteur > 1,8 × largeur.
        "separate_reading": True,
        # Attribution confirmée : « Enregistrement de l’écran… » = avant ;
        # « ScreenRecording… » = après. Exporter en MP4 H.264 avant installation.
        "before_video": {"path": "escape_game/avant.mp4", "caption": "Avant — enregistrement de l’interface initiale"},
        "after_video": {"path": "escape_game/apres.mp4", "caption": "Après — enregistrement de ma proposition sur Figma"},
        "context": "",
        "objective": "",
        "role": "Refonte de l’interface sur Figma.",
        "steps": [],
        "choices": [],
        "learning": "",
        "external_url": "",  # À PERSONNALISER : URL https du prototype.
        "external_label": "Voir le prototype Figma",
    },
    {
        "id": "infographie",
        "type": "gallery",
        "title": "Le café dans le monde — de la graine à la tasse",
        "category": "Infographie",
        "description": "Une composition visuelle autour de la production, de la consommation et de l’impact environnemental du café.",
        "tools": ["Illustrator"],
        "cover": {"path": "infographie/infographie.png", "caption": "Le café dans le monde — de la graine à la tasse"},
        "images": [{"path": "infographie/infographie.png", "caption": "Infographie complète : chiffres sur le café, organisés autour d’une tasse et d’une cafetière"}],
        "context": "", "objective": "", "role": "", "steps": [],
        "choices": [], "learning": "", "external_url": "",
    },
    {
        "id": "cominthesky",
        "type": "video",
        "title": "Vidéo de présentation Cominthesky",
        "category": "Création vidéo",
        "description": "Une réalisation vidéo à découvrir dans le lecteur intégré.",
        "tools": ["Premiere Pro","Capcut","IA"],
        "cover": {"path": "cominthesky/couverture.png", "caption": "Aperçu de ma vidéo de présentation Cominthesky"},
        "videos": [{"path": "cominthesky/cominthesky.mp4", "caption": "Vidéo de présentation Cominthesky — réalisation de Dyahel AQUILON"}],
        "context": "", "objective": "", "role": "", "steps": [],
        "choices": [], "learning": "", "external_url": "",
    },
    # PROJET 1 — Outoria — création d’un logo
    {
        "id": "outoria_logo",
        "type": "gallery",
        "title": "Outoria — création d’un logo",
        "category": "Identité visuelle",
        "description": "Un logo pour une marque fictive qui encourage un usage plus équilibré des écrans.",
        "tools": ["Illustrator"],
        "cover": {
            "path": "outoria/logo.webp",
            "caption": "Logo Outoria — symbole de téléphone, pousse et accent vert"
        },
        "images": [
            {
                "path": "outoria/logo.webp",
                "caption": "Logo de la marque fictive Outoria, réalisé sur Illustrator"
            }
        ],
        "context": "Dans le cadre d’un projet étudiant individuel, le brief demandait de créer sur Illustrator le logo d’Outoria, une marque fictive engagée pour un usage plus sain des écrans. L’identité devait être simple, moderne et cohérente avec sa mission : retrouver un équilibre entre vie numérique et vie réelle.\n\nMon logo y répond en associant un téléphone, une pousse et une touche de vert pour évoquer cet équilibre.",
        "objective": "",
        "role": "Création du logo dans le cadre d’un projet étudiant individuel.",
        "steps": [],
        "choices": [],
        "learning": "",
        "external_url": ""
    },

    # PROJET 2 — Outoria — Sortez du cadre
    {
        "id": "outoria_sortez_du_cadre",
        "type": "gallery",
        "title": "Outoria — Sortez du cadre",
        "category": "Création de contenu",
        "description": "Un concept board qui utilise l’univers de la mode pour inviter à vivre au-delà des écrans.",
        "tools": [
            "Photoshop"
        ],
        "cover": {
            "path": "outoria/sortez_du_cadre.webp",
            "caption": "Sortez du cadre — des mannequins sortent visuellement d’un smartphone"
        },
        "images": [
            {
                "path": "outoria/sortez_du_cadre.webp",
                "caption": "Concept board Outoria : photomontage, accroche et présentation de l’idée"
            }
        ],
        "context": "Ce projet étudiant individuel consistait à réaliser sur Photoshop un concept board pour l’opération « Sortez du cadre » d’Outoria. À partir du thème de la déconnexion et d’éléments textuels fournis, il fallait concevoir un visuel créatif et une composition graphique cohérente.\n\nMon photomontage y répond en faisant sortir des mannequins d’un smartphone pour illustrer le passage de l’écran à une expérience vécue.",
        "objective": "",
        "role": "Réalisation du photomontage et du concept board dans le cadre d’un projet étudiant individuel.",
        "steps": [],
        "choices": [],
        "learning": "",
        "external_url": ""
    },

    # PROJET 3 — #AFFICHELA — Jusqu’où irais-tu ?
    {
        "id": "campagne_affiche_la",
        "type": "carousel",
        "title": "#AFFICHELA — Jusqu’où irais-tu ?",
        "category": "Communication digitale",
        "description": "Une campagne de sensibilisation qui associe stratégie de communication, concept interactif et création visuelle sur Photoshop.",
        "tools": [
            "Photoshop"
        ],
        "cover": {
            "path": "sensibilisation/affiche_la.webp",
            "caption": "#AFFICHELA — une jeune femme face à des commentaires hostiles sur les réseaux sociaux"
        },
        "images": [
            {
                "path": "sensibilisation/page_02_brief.png",
                "caption": "Brief de la campagne : sensibiliser aux dérives du numérique"
            },
            {
                "path": "sensibilisation/page_04_thematique.png",
                "caption": "Thématique : hypersexualisation, réseaux sociaux et intelligence artificielle"
            },
            {
                "path": "sensibilisation/page_05_problematique.png",
                "caption": "Problématique : exposition progressive, validation sociale et pression du groupe"
            },
            {
                "path": "sensibilisation/page_06_promesse.png",
                "caption": "Promesse du concept et ton recherché pour sensibiliser"
            },
            {
                "path": "sensibilisation/page_07_objectifs_cibles.png",
                "caption": "Objectifs de sensibilisation et publics visés"
            },
            {
                "path": "sensibilisation/page_08_concept_creatif.png",
                "caption": "Concept proposé : jeu interactif, rupture finale et slogan"
            },
            {
                "path": "sensibilisation/page_09_identite_visuelle.png",
                "caption": "Planche de références et direction artistique inspirée des réseaux sociaux et du gaming"
            },
            {
                "path": "sensibilisation/page_11_argumentaire.png",
                "caption": "Argumentaire créatif : effets recherchés du concept, sans mesure de résultats"
            },
            {
                "path": "sensibilisation/affiche_la.webp",
                "caption": "Concept board final #AFFICHELA — Jusqu’où irais-tu ?"
            }
        ],
        "context": "Ce projet étudiant porte sur les dérives de l’exposition en ligne, notamment l’hypersexualisation des femmes et des jeunes, amplifiée par les réseaux sociaux et les contenus liés à l’IA. La campagne « #AFFICHELA — Jusqu’où irais-tu ? » associe une réflexion stratégique, un concept de jeu interactif et un concept board réalisé sur Photoshop.\n\nCette campagne répond au brief en utilisant les codes des réseaux sociaux pour inviter les jeunes à prendre du recul sur leurs comportements en ligne.",
        "objective": "Sensibiliser les jeunes utilisateurs à la pression sociale, à l’exposition de soi et des autres et aux risques de banalisation de ces pratiques.",
        "role": "",
        "steps": [
            "Définition de la thématique, de la problématique et de la cible : les jeunes utilisateurs des réseaux sociaux.",
            "Construction d’une promesse de prise de conscience, avec un ton immersif et progressif puis une rupture finale.",
            "Proposition d’un jeu sur les réseaux sociaux où l’exposition augmente avant un arrêt invitant à réfléchir à ses actions.",
            "Formulation du message : « Derrière l’écran, ce n’est pas un corps. C’est une personne. »",
            "Définition d’une direction artistique inspirée des réseaux sociaux et du gaming, réalisation du concept board sur Photoshop et présentation de l’ensemble dans un support de campagne."
        ],
        "choices": [
            "Reprendre les codes des réseaux sociaux pour rendre le sujet familier au public visé.",
            "Prévoir une rupture dans le jeu pour questionner la banalisation de l’exposition en ligne.",
            "Mettre en scène un téléphone, des commentaires hostiles et une personne affectée pour rendre visibles les conséquences humaines de ces interactions."
        ],
        "learning": "",
        "external_url": ""
    },
]





# ÉTAPE 4 — Initialiser la navigation et les éléments communs
def _navigate(project_id=None):
    """Callback exécuté avant le réaffichage : aucun st.rerun nécessaire."""
    st.session_state[PREFIX + "selected"] = project_id
    st.session_state[PREFIX + "index"] = 0
    st.session_state[PREFIX + "last"] = project_id


def _move(delta, count):
    current = st.session_state.get(PREFIX + "index", 0)
    st.session_state[PREFIX + "index"] = max(0, min(count - 1, current + delta))


def _styles():
    # CSS limité à NOS classes HTML, à l'intérieur du conteneur identifié.
    # Aucun sélecteur interne de Streamlit ni modification des autres onglets.
    st.markdown("""
    <style>
    .st-key-portfolio_projects .pj-badges {
        display:flex; flex-wrap:wrap; gap:.45rem; margin:.2rem 0 .7rem;
    }
    .st-key-portfolio_projects .pj-badge {
        padding:.2rem .65rem; border-radius:999px; font-size:.8rem;
        background:rgba(236,72,153,.10); border:1px solid rgba(236,72,153,.24);
    }
    .st-key-portfolio_projects .pj-cover { margin:0 0 .5rem; }
    .st-key-portfolio_projects .pj-cover img {
        display:block; width:100%; height:260px; object-fit:contain;
        border-radius:10px; background:rgba(127,127,127,.06);
    }
    .st-key-portfolio_projects .pj-missing {
        min-height:180px; display:flex; align-items:center; justify-content:center;
        text-align:center; padding:1rem; border-radius:10px;
        background:rgba(127,127,127,.07); overflow-wrap:anywhere;
    }
    @media (max-width:600px) {
        .st-key-portfolio_projects .pj-cover img { height:210px; }
    }
    </style>
    """, unsafe_allow_html=True)


def _badges(project):
    labels = [project.get("category", ""), *project.get("tools", [])]
    spans = "".join(f'<span class="pj-badge">{escape(str(label))}</span>'
                    for label in labels if str(label).strip())
    if spans:
        st.markdown(f'<div class="pj-badges">{spans}</div>', unsafe_allow_html=True)


def _load_image(spec):
    """Renvoie une image décodée, ou None si le fichier est absent/illisible."""
    relative = spec.get("path", "") if spec else ""
    if not relative:
        return None
    try:
        with Image.open(ASSETS / relative) as source:
            image = ImageOps.exif_transpose(source)
            image.load()
            return image.copy()
    except (OSError, ValueError, Image.DecompressionBombError):
        return None


def _image(spec, cover=False):
    caption = (spec or {}).get("caption") or "Aperçu du projet"
    image = _load_image(spec)
    if image is None:
        # Aucun nom de fichier ou chemin technique affiché au recruteur.
        st.markdown('<div class="pj-missing" role="img" '
                    f'aria-label="{escape(caption, quote=True)} : visuel indisponible">'
                    'Visuel à venir</div>', unsafe_allow_html=True)
        st.caption(caption)
        return
    if cover:
        # Une seule balise complète : aucun widget imbriqué dans du HTML ouvert.
        # object-fit:contain conserve toute la réalisation, sans recadrage.
        preview = image.copy()
        preview.thumbnail((1200, 800))
        buffer = BytesIO()
        preview.save(buffer, format="PNG")
        encoded = base64.b64encode(buffer.getvalue()).decode("ascii")
        st.markdown(f'<figure class="pj-cover"><img src="data:image/png;base64,{encoded}" '
                    f'alt="{escape(caption, quote=True)}"></figure>', unsafe_allow_html=True)
    else:
        # Légende visible, image native agrandissable ; proportions conservées.
        st.image(image, caption=caption, width="stretch")


def _section(title, content):
    if isinstance(content, (list, tuple)):
        values = [str(value).strip() for value in content if str(value).strip()]
        if values:
            st.subheader(title)
            for value in values:
                st.write("• " + value)
    elif content and str(content).strip():
        st.subheader(title)
        st.write(content)


# ÉTAPE 5 — Afficher la galerie
def _gallery():
    # ÉTAPE 1 — Présenter la galerie
    st.title("Mes projets")
    st.write(
        "Ces réalisations illustrent ma démarche, mes compétences "
        "et ma capacité à transformer une idée en livrable."
    )

    # ÉTAPE 2 — Uniformiser les cartes
    # CSS limité à cette galerie.
    # Les textes complets restent accessibles dans les fiches détaillées.
    st.markdown("""
    <style>
    .st-key-portfolio_projects .pj-equal-preview {
        display: flex;
        flex-direction: column;
        gap: 1rem;
        width: 100%;
        min-width: 0;
    }

    .st-key-portfolio_projects .pj-equal-media {
        height: 260px;
        width: 100%;
        border-radius: 10px;
        background: rgba(127,127,127,.06);
        display: flex;
        align-items: center;
        justify-content: center;
    }

    .st-key-portfolio_projects .pj-equal-media img {
        display: block;
        width: 100%;
        height: 100%;
        object-fit: contain;
        border-radius: 10px;
    }

    .st-key-portfolio_projects .pj-equal-tags {
        height: 4rem;
        overflow: hidden;
    }

    .st-key-portfolio_projects .pj-equal-tags .pj-badges {
        margin: 0;
    }

    .st-key-portfolio_projects .pj-equal-title {
        margin: 0;
        padding: 0;
        font-size: 1.35rem;
        font-weight: 650;
        line-height: 1.5;
        height: 3em;
        overflow: hidden;
        display: -webkit-box;
        -webkit-box-orient: vertical;
        -webkit-line-clamp: 2;
        overflow-wrap: anywhere;
    }

    .st-key-portfolio_projects .pj-equal-description {
        margin: 0;
        padding: 0;
        font-size: 1rem;
        line-height: 1.5;
        height: 4.5em;
        overflow: hidden;
        display: -webkit-box;
        -webkit-box-orient: vertical;
        -webkit-line-clamp: 3;
        overflow-wrap: anywhere;
    }

    @media (max-width: 600px) {
        .st-key-portfolio_projects .pj-equal-media {
            height: 210px;
        }
    }
    </style>
    """, unsafe_allow_html=True)

    # ÉTAPE 3 — Identifier automatiquement les catégories
    # À PERSONNALISER : cet ordre détermine leur présentation.
    preferred = [
        "Création de contenu",
        "UX/UI",
        "Infographie",
        "Création vidéo",
    ]

    canonical = {
        label.casefold(): label
        for label in preferred
    }

    def category_of(project):
        # Harmoniser les espaces et la casse des catégories usuelles.
        label = " ".join(
            str(project.get("category") or "").split()
        )
        if not label:
            return "Autres"

        return canonical.get(label.casefold(), label)

    # Compter les projets dans chaque catégorie.
    counts = {}

    for project in PROJECTS:
        category = category_of(project)
        counts[category] = counts.get(category, 0) + 1

    # Afficher uniquement les catégories réellement présentes.
    categories = [
        label
        for label in preferred
        if label in counts
    ]

    # Toute nouvelle catégorie est ajoutée automatiquement.
    categories += sorted(
        (
            label
            for label in counts
            if label not in preferred
        ),
        key=str.casefold,
    )

    # ÉTAPE 4 — Mémoriser le filtre
    # Cette clé reste indépendante des boutons.
    # Elle conserve le choix pendant la consultation d'une fiche.
    filter_key = PREFIX + "category_filter"
    options = [None, *categories]  # None correspond à « Tous ».

    # Si une catégorie a été supprimée, revenir à « Tous ».
    if st.session_state.get(filter_key) not in options:
        st.session_state[filter_key] = None

    selected = st.session_state.get(filter_key)

    def select_category(value):
        st.session_state[filter_key] = value

    # ÉTAPE 5 — Afficher les filtres
    st.markdown("**Explorer par catégorie**")

    # Boutons natifs : ils passent à la ligne si l'espace manque.
    # Le filtre actif reprend la couleur principale de ton thème.
    with st.container(
        width=1100,
        horizontal=True,
        gap="small",
    ):
        for index, category in enumerate(options):
            label = "Tous" if category is None else category
            count = (
                len(PROJECTS)
                if category is None
                else counts[category]
            )

            st.button(
                f"{label} ({count})",
                key=PREFIX + f"category_button_{index}",
                type=(
                    "primary"
                    if category == selected
                    else "secondary"
                ),
                on_click=select_category,
                args=(category,),
            )

    # ÉTAPE 6 — Sélectionner les projets à afficher
    visible = [
        project
        for project in PROJECTS
        if selected is None or category_of(project) == selected
    ]

    count = len(visible)

    st.caption(
        f"{count} projet{'s' if count != 1 else ''} "
        f"affiché{'s' if count != 1 else ''}"
    )

    if not visible:
        st.info("Les projets seront bientôt disponibles.")
        return  # Les autres onglets continuent de fonctionner.

    # ÉTAPE 7 — Afficher deux projets par ligne sur grand écran
    # Chaque rangée possède deux colonnes de même largeur.
    for row_start in range(0, len(visible), 2):
        columns = st.columns(2, gap="medium")
        row_projects = visible[row_start:row_start + 2]

        for column, project in zip(columns, row_projects):
            with column:
                spec = project.get("cover") or {}
                caption = spec.get("caption") or project["title"]
                image = _load_image(spec)

                if image is not None:
                    # Préserver les proportions de l’image.
                    preview = image.copy()
                    preview.thumbnail((1200, 800))

                    buffer = BytesIO()
                    preview.save(buffer, format="PNG")

                    encoded = base64.b64encode(
                        buffer.getvalue()
                    ).decode("ascii")

                    media = (
                        f'<img src="data:image/png;base64,{encoded}" '
                        f'alt="{escape(caption, quote=True)}">'
                    )
                else:
                    media = (
                        '<span role="img" '
                        f'aria-label="{escape(caption, quote=True)} : '
                        'visuel indisponible">'
                        'Visuel à venir</span>'
                    )

                labels = [
                    project.get("category", ""),
                    *project.get("tools", []),
                ]

                badges = "".join(
                    f'<span class="pj-badge">'
                    f'{escape(str(label))}</span>'
                    for label in labels
                    if str(label).strip()
                )

                title = escape(project["title"])
                description = escape(
                    project.get("description", "")
                )

                # La carte remplit sa colonne, sans largeur fixe.
                with st.container(
                    width="stretch",
                    border=True,
                    key=PREFIX + "card_" + project["id"],
                ):
                    st.markdown(
                        '<div class="pj-equal-preview">'
                        f'<div class="pj-equal-media">{media}</div>'
                        '<div class="pj-equal-tags">'
                        f'<div class="pj-badges">{badges}</div>'
                        '</div>'
                        f'<h3 class="pj-equal-title">{title}</h3>'
                        '<p class="pj-equal-description">'
                        f'{description}</p>'
                        '</div>',
                        unsafe_allow_html=True,
                    )

                    st.button(
                        "Découvrir le projet",
                        key=PREFIX + "open_" + project["id"],
                        on_click=_navigate,
                        args=(project["id"],),
                        width="stretch",
                    )


# ÉTAPE 6 — Afficher le détail d’un projet
def _detail(project):
    st.button("Retour aux projets", key=PREFIX + "back_" + project["id"], on_click=_navigate)
    st.title(project["title"])
    _badges(project)
    if project.get("description", "").strip():
        st.write(project["description"])

    # Les captures sont prioritaires, avant les sections de texte facultatives.
    renderers = {"carousel": _carousel, "before_after": _before_after,
                 "gallery": _image_gallery, "video": _videos}
    renderer = renderers.get(project.get("type"))
    if renderer:
        renderer(project)
    else:
        st.info("Les visuels de ce projet seront bientôt disponibles.")
    # Une liste videos peut aussi compléter un carrousel, une galerie ou une refonte.
    if project.get("type") != "video" and project.get("videos"):
        _videos(project)

    for title, field in [("Contexte", "context"), ("Objectif", "objective"),
                         ("Mon rôle", "role"), ("Ma démarche", "steps"),
                         ("Mes choix et leur justification", "choices"),
                         ("Ce que ce projet m’a appris", "learning")]:
        _section(title, project.get(field))

    # Un champ vide ou une URL incomplète n'affiche aucun bouton externe.
    url = project.get("external_url", "").strip()
    try:
        parsed = urlsplit(url)
        valid = parsed.scheme in {"http", "https"} and bool(parsed.netloc)
    except ValueError:
        valid = False
    if valid:
        st.link_button(project.get("external_label") or "Voir le projet", url)


# ÉTAPE 7 — Gérer le carrousel (aucun défilement automatique)
def _carousel(project):
    images = project.get("images", [])
    count = len(images)
    if not count:
        st.info("Les diapositives de ce projet seront bientôt disponibles.")
        return  # Ne bloque jamais les autres onglets.
    index = max(0, min(st.session_state[PREFIX + "index"], count - 1))
    st.session_state[PREFIX + "index"] = index
    with st.container(width=850):
        _image(images[index])
        with st.container(horizontal=True, vertical_alignment="center"):
            st.button("Précédent", disabled=index == 0,
                      key=PREFIX + project["id"] + "_prev", on_click=_move, args=(-1, count))
            st.write(f"{index + 1} / {count}")
            st.button("Suivant", disabled=index == count - 1,
                      key=PREFIX + project["id"] + "_next", on_click=_move, args=(1, count))


# ÉTAPE 8 — Présenter la comparaison avant/après
def _before_after(project):
    before, after = project.get("before", {}), project.get("after", {})
    loaded = [_load_image(spec) for spec in (before, after)]
    long_images = any(image is not None and image.height > 1.8 * image.width for image in loaded)
    separate = project.get("separate_reading", False) or long_images
    mode = st.radio("Lecture du projet", ["Comparaison", "Lecture détaillée"],
                    index=1 if separate else 0, horizontal=True,
                    key=PREFIX + project["id"] + "_reading")
    if mode == "Comparaison":
        # Sur écran étroit, le second panneau passe à la ligne sans déborder.
        with st.container(width=1100, horizontal=True, gap="medium"):
            for label, spec, video in [("Avant", before, project.get("before_video")),
                                       ("Après", after, project.get("after_video"))]:
                with st.container(width=520):
                    st.subheader(label)
                    _comparison_media(spec, video)
    else:
        # Une seule capture large visible : textes lisibles pour les pages longues.
        choice = st.radio("Version à consulter", ["Avant", "Après"], horizontal=True,
                          key=PREFIX + project["id"] + "_version")
        with st.container(width=1000):
            st.subheader(choice)
            if choice == "Avant":
                _comparison_media(before, project.get("before_video"))
            else:
                _comparison_media(after, project.get("after_video"))


def _comparison_media(image_spec, video_spec):
    # Une capture PNG est facultative lorsqu'une vidéo est configurée.
    if video_spec:
        _video(video_spec)
        if _load_image(image_spec) is not None:
            with st.expander("Voir aussi la capture fixe"):
                _image(image_spec)
    else:
        _image(image_spec)


# ÉTAPE 9 — Ajouter les vidéos locales, sans lancement automatique
def _video(spec):
    caption = spec.get("caption") or "Vidéo du projet"
    relative = spec.get("path", "")
    path = ASSETS / relative
    try:
        # Un fichier absent ou vide reste un cas normal pendant la préparation.
        if not relative or not path.is_file() or path.stat().st_size == 0:
            st.info("Vidéo à venir")
            st.caption(caption)
            return
        mime = "video/quicktime" if path.suffix.lower() == ".mov" else "video/mp4"
        st.video(str(path), format=mime, autoplay=False, loop=False)
        st.caption(caption)
    except OSError:
        st.info("Cette vidéo est momentanément indisponible.")
        st.caption(caption)


def _videos(project):
    videos = project.get("videos", [])
    if not videos:
        st.info("Les vidéos de ce projet seront bientôt disponibles.")
        return
    with st.container(width=900):
        if len(videos) > 1:
            selected = st.selectbox("Vidéo à consulter", range(len(videos)),
                                    format_func=lambda i: videos[i].get("caption") or f"Vidéo {i + 1}",
                                    key=PREFIX + project["id"] + "_video")
        else:
            selected = 0
        _video(videos[selected])


# ÉTAPE 10 — Présenter une galerie simple pour les futurs projets
def _image_gallery(project):
    images = project.get("images", [])
    if not images:
        st.info("Les visuels de ce projet seront bientôt disponibles.")
        return
    # Pleine largeur pour préserver la lisibilité d'une infographie, notamment.
    with st.container(width=1000):
        for spec in images:
            _image(spec)


# ÉTAPE 11 — Exposer l’unique fonction appelée dans app.py
def render_projects():
    """Afficher la galerie ou le projet sélectionné, sans modifier les autres onglets."""
    st.session_state.setdefault(PREFIX + "selected", None)
    st.session_state.setdefault(PREFIX + "index", 0)
    selected = st.session_state[PREFIX + "selected"]
    if selected != st.session_state.get(PREFIX + "last"):
        st.session_state[PREFIX + "index"] = 0
        st.session_state[PREFIX + "last"] = selected
    projects_by_id = {project["id"]: project for project in PROJECTS}
    with st.container(key="portfolio_projects"):
        _styles()
        if selected in projects_by_id:
            _detail(projects_by_id[selected])
        else:
            # Si un projet a été retiré de la configuration, revenir à la galerie.
            if selected is not None:
                _navigate()
            _gallery()
