"""Interface du cas pratique marketing. Un seul périmètre pour toute l'analyse."""
from io import BytesIO
import hashlib

import pandas as pd
import plotly.express as px
import pydeck as pdk
import streamlit as st

from marketing_analysis import (
    ADDITIVE, DIMENSIONS, LABELS, RATIOS, aggregate, csv_bytes, filter_data,
    fmt, prepare_data, quality, time_series, totals,
)

# Palette stable entre graphiques, associée à des libellés, valeurs et infobulles.
COLORS = {'Emailing': '#E78AC3', 'SEO': '#66C2A5', 'SEA': '#8DA0CB', 'Social Ads': '#FC8D62'}
ACCENT = '#E78AC3'
METRICS = ADDITIVE + list(RATIOS)


def chart(fig, key):
    fig.update_layout(
        height=360, margin=dict(t=25, b=35, l=15, r=15),
        paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)',
        legend_title_text='', separators=', ', font=dict(size=13),
    )
    st.plotly_chart(fig, width='stretch', key=key)


def value_label(metric, value):
    if metric in ['latitude', 'longitude']:
        return fmt(value, 4, '°')
    if metric.endswith('_eur'):
        return fmt(value, 2, ' €')
    if metric.endswith('_pct'):
        return fmt(value, 2, ' %')
    return fmt(value, 2, ' ×') if metric == 'ca_depenses' else fmt(value)


def bar(df, dimension, metric, key):
    data = df.sort_values(metric, ascending=True).copy()
    data['Valeur'] = data[metric].map(lambda v: value_label(metric, v))
    fig = px.bar(
        data, y=dimension, x=metric, orientation='h', text='Valeur',
        color=dimension if dimension == 'canal' else None,
        color_discrete_map=COLORS, color_discrete_sequence=[ACCENT], labels=LABELS,
        hover_data={'Valeur': True, metric: False},
    )
    fig.update_layout(showlegend=False)
    fig.update_traces(textposition='outside', cliponaxis=False)
    fig.update_xaxes(rangemode='tozero')
    chart(fig, key)


def insights(filtered, by_channel, simulated=True):
    st.subheader('Enseignements clés')
    total = totals(filtered)
    leader = by_channel.sort_values('chiffre_affaires_eur', ascending=False).iloc[0]
    spend = by_channel.sort_values('depenses_eur', ascending=False).iloc[0]
    share = leader.chiffre_affaires_eur / total.chiffre_affaires_eur * 100 if total.chiffre_affaires_eur > 0 else None
    observed, hypothesis, action = st.columns(3)
    with observed:
        st.markdown('**Constats observables**')
        if share is not None:
            st.write(f"{leader.canal} représente {fmt(share, 1, ' %')} du CA sélectionné, "
                     f"pour {fmt(leader.conversions)} conversions.")
        else:
            st.write('Aucun chiffre d’affaires renseigné sur cette sélection.')
        if total.depenses_eur > 0:
            st.write(f"{spend.canal} concentre {fmt(spend.depenses_eur / total.depenses_eur * 100, 1, ' %')} "
                     'des dépenses renseignées.')
        else:
            st.write('Aucune dépense renseignée : ratios de coût indisponibles.')
    with hypothesis:
        st.markdown('**Hypothèses à vérifier**')
        st.write('Les écarts entre canaux peuvent dépendre des audiences, des campagnes et du périmètre '
                 'des coûts. Ces données ne permettent pas d’en identifier les causes.')
        if len(by_channel) == 1:
            st.caption('Un seul canal sélectionné : aucune comparaison entre canaux possible.')
    with action:
        st.markdown('**Pistes d’action**')
        if total.depenses_eur > 0:
            st.write(f"Examiner les campagnes de {spend.canal}, premier poste de dépenses du périmètre. "
                     'Comparer volumes et coût par conversion avant de proposer un test limité.')
        else:
            st.write('Documenter les dépenses avant de comparer l’efficacité économique des canaux.')
        st.caption('Valider le suivi des conversions et l’attribution avant toute décision budgétaire. '
                   + ('Cas simulé : ces pistes illustrent une démarche d’analyse.' if simulated else
                      'Ces pistes restent à valider dans le contexte métier du fichier importé.'))


def render_explorer(filtered, frequency):
    with st.expander('Exploration libre et distribution des variables'):
        st.caption('Cette exploration conserve les choix X/Y. Les volumes sont sommés et les ratios '
                   'recalculés ; les coordonnées utilisent une moyenne descriptive, sans interprétation marketing.')
        left, right = st.columns(2)
        axes = ['date', *DIMENSIONS, *ADDITIVE, 'latitude', 'longitude', *RATIOS]
        x = left.selectbox('Axe X', axes, format_func=lambda k: LABELS[k], key='explore_x')
        ys = [k for k in [*METRICS, 'latitude', 'longitude'] if k != x]
        y = right.selectbox('Axe Y', ys, index=ys.index('chiffre_affaires_eur') if 'chiffre_affaires_eur' in ys else 0,
                            format_func=lambda k: LABELS[k], key='explore_y')
        if x == 'date' or x in DIMENSIONS:
            working = filtered.copy()
            if x == 'date':
                working['date'] = working['date'].dt.to_period(frequency).dt.start_time
            data = (working.groupby(x, as_index=False)[y].mean()
                    if y in ['latitude', 'longitude'] else aggregate(working, [x]))
            if x == 'date':
                fig = px.line(data.sort_values('date'), x=x, y=y, markers=True, labels=LABELS,
                              color_discrete_sequence=[ACCENT])
                chart(fig, 'explore_chart')
            else:
                bar(data, x, y, 'explore_chart')
        else:
            st.caption('Axes numériques : un point par observation, sans lien causal implicite.')
            fig = px.scatter(filtered, x=x, y=y, color='canal', color_discrete_map=COLORS,
                             labels=LABELS, hover_data=['date', 'campagne', 'plateforme'])
            chart(fig, 'explore_chart')
        variable = st.selectbox('Choisir une variable', [*METRICS, 'latitude', 'longitude'],
                                format_func=lambda k: LABELS[k], key='distribution_metric')
        chart(px.histogram(filtered, x=variable, nbins=30, labels=LABELS,
                           color_discrete_sequence=[ACCENT]), 'distribution_chart')
        st.caption('La distribution compte les observations par intervalle. Les ratios affichés ici '
                   'sont ceux des observations individuelles, pas les KPI du périmètre.')


def render_dashboard(default_path):
    st.title('Performance marketing multicanale')
    st.write('Quels canaux contribuent aux résultats, et avec quelles dépenses renseignées ?')
    st.write('Suivre les résultats, comparer les canaux et formuler des pistes à vérifier. '
             'Les conversions sont des événements dont la nature n’est pas précisée ; elles ne sont pas assimilées à des ventes.')

    with st.expander('Source des données et import CSV / Excel'):
        st.write('Le jeu fourni est simulé, comme confirmé par sa créatrice. '
                 'Un import remplace ce jeu pour tout le dashboard et reste traité en mémoire.')
        upload = st.file_uploader('Importer un fichier de même structure', type=['csv', 'xlsx'], key='marketing_upload')
        st.caption('CSV à virgule ou point-virgule ; XLSX : première feuille. Colonnes attendues : '
                   + ', '.join(['date', *DIMENSIONS, *ADDITIVE, 'latitude', 'longitude']) + '.')
        provenance = st.selectbox('Nature des données importées',
                                  ['Origine non renseignée', 'Simulées', 'Réelles anonymisées', 'Publiques'],
                                  key='import_provenance') if upload else 'Simulées'
    try:
        if upload:
            content = BytesIO(upload.getvalue())
            raw = (pd.read_excel(content) if upload.name.lower().endswith('.xlsx')
                   else pd.read_csv(content, sep=None, engine='python', encoding='utf-8-sig'))
        else:
            raw = pd.read_csv(default_path)
        df = prepare_data(raw)
    except (ValueError, OSError, ImportError, pd.errors.ParserError) as error:
        st.error(f'Analyse impossible : {error}')
        st.info('Corriger le fichier ou retirer l’import pour revenir au jeu de démonstration.')
        return  # Ne pas utiliser st.stop : les autres onglets doivent continuer à fonctionner.

    if upload:
        st.info(f'Source active : {upload.name} • Nature : {provenance}. '
                'Les enseignements portent uniquement sur ce fichier importé.')
    st.caption(f"{'Cas pratique • Données simulées' if not upload else 'Import • ' + provenance} "
               f"• {df.date.min():%d/%m/%Y} – {df.date.max():%d/%m/%Y} "
               f"• {', '.join(sorted(df.pays.unique()))}")
    source_key = 'demo' if upload is None else 'import_' + hashlib.sha256(upload.getvalue()).hexdigest()[:12]
    with st.container(border=True):
        st.markdown('### Périmètre d’analyse')
        selections = {}
        columns = st.columns(4)
        for column, dim in zip(columns, ['campagne', 'canal', 'region', 'plateforme']):
            options = sorted(df[dim].unique().tolist())
            selections[dim] = column.multiselect(LABELS[dim], options, default=options,
                                                 key=f'{source_key}_{dim}')
        dates_col, device_col = st.columns([2, 1])
        start, end = df.date.min().date(), df.date.max().date()
        period = dates_col.date_input('Période incluse', value=(start, end), min_value=start,
                                       max_value=end, format='DD/MM/YYYY', key=f'{source_key}_dates')
        devices = sorted(df.appareil.unique().tolist())
        selections['appareil'] = device_col.multiselect('Appareil', devices, default=devices,
                                                         key=f'{source_key}_appareil')
    if len(period) != 2:
        st.info('Choisir une date de début et une date de fin pour afficher les résultats.')
        return
    filtered = filter_data(df, selections, *period)
    st.caption(f"Du {period[0]:%d/%m/%Y} au {period[1]:%d/%m/%Y} inclus • "
               f'{fmt(len(filtered))} / {fmt(len(df))} observations • '
               f'{filtered.date.nunique()} jours observés')
    # Les sélections sont lisibles même quand les puces sont tronquées à l'écran.
    with st.expander('Voir les sélections actives'):
        for dim, selected in selections.items():
            st.write(f"**{LABELS[dim]} :** " + (', '.join(selected) or 'Aucun'))
    if filtered.empty:
        st.warning('Aucune observation ne correspond à cette sélection. '
                   'Sélectionner au moins une valeur par filtre ou élargir la période.')
        return

    stats = totals(filtered)
    st.subheader('Résultats du périmètre sélectionné')
    kpis = [
        ('chiffre_affaires_eur', 'Somme du CA renseigné ; aucun bénéfice calculé.'),
        ('depenses_eur', 'Somme des dépenses du fichier. Le périmètre des coûts n’est pas documenté.'),
        ('conversions', 'Somme des événements de conversion. Ni ventes ni clients uniques confirmés.'),
        ('sessions', 'Volume de sessions renseignées. Ce ne sont pas des visiteurs uniques.'),
        ('taux_conversion_pct', 'Conversions totales / sessions totales × 100. Mesure les événements par session.'),
        ('ca_depenses', 'CA total / dépenses totales renseignées. Ratio descriptif, sans mesure du bénéfice ni de l’incrémentalité.'),
    ]
    for row in [kpis[:3], kpis[3:]]:
        for col, (metric, help_text) in zip(st.columns(3), row):
            with col:
                with st.container(border=True):
                    st.metric(LABELS[metric], value_label(metric, stats[metric]), help=help_text)
    st.caption('N/D : dénominateur nul. Les ratios sont calculés à partir des totaux. '
               'Aucun objectif ni benchmark ajouté. Aucun delta : pas de période de référence imposée.')

    st.subheader('Comment les résultats évoluent-ils ?')
    gran_col, metric_col = st.columns([1, 2])
    granularity = gran_col.selectbox('Pas de temps', ['Semaine', 'Mois', 'Jour'], key='marketing_granularity')
    frequency = {'Jour': 'D', 'Semaine': 'W-SUN', 'Mois': 'M'}[granularity]
    metric = metric_col.selectbox('Indicateur suivi', METRICS,
                                  index=METRICS.index('chiffre_affaires_eur'),
                                  format_func=lambda k: LABELS[k], key='marketing_time_metric')
    temporal = time_series(filtered, frequency)
    chart(px.line(temporal, x='date', y=metric, markers=True, labels=LABELS,
                  color_discrete_sequence=[ACCENT]), 'marketing_timeline')
    st.caption('Chaque point agrège uniquement les observations sélectionnées. '
               'Les semaines commencent le lundi ; les premières et dernières périodes peuvent être partielles. '
               'Les dates absentes ne sont pas remplacées par une activité nulle.')

    by_channel = aggregate(filtered, ['canal'])
    st.subheader('Quels canaux contribuent aux résultats ?')
    left, right = st.columns(2)
    with left:
        st.markdown('**Chiffre d’affaires par canal**')
        bar(by_channel, 'canal', 'chiffre_affaires_eur', 'marketing_ca_channels')
    with right:
        st.markdown('**Coût par conversion, à lire avec les volumes**')
        bar(by_channel, 'canal', 'cpa_eur', 'marketing_cpa_channels')
        st.caption('Dépenses renseignées / conversions. Les coûts peuvent couvrir des périmètres différents selon le canal.')
    with st.expander('Composition du CA par canal'):
        if stats.chiffre_affaires_eur > 0:
            fig = px.pie(by_channel, names='canal', values='chiffre_affaires_eur', hole=.55,
                         color='canal', color_discrete_map=COLORS, labels=LABELS)
            fig.update_traces(textinfo='percent+label')
            chart(fig, 'marketing_composition')
        else:
            st.info('Répartition indisponible : CA total nul.')

    st.markdown('**Comparer les canaux : volumes et ratios**')
    shown = ['canal', 'chiffre_affaires_eur', 'depenses_eur', 'conversions', 'sessions',
             'clics', 'ctr_pct', 'taux_conversion_pct', 'cpc_eur', 'cpa_eur', 'ca_depenses']
    view = by_channel.sort_values('chiffre_affaires_eur', ascending=False)[shown]
    # Table numérique pour conserver le tri ; les exports gardent les noms et la précision d'origine.
    formats = {LABELS[k]: ('%.2f' if k in RATIOS or k.endswith('_eur') else '%d') for k in shown if k != 'canal'}
    st.dataframe(view.rename(columns=LABELS), hide_index=True, width='stretch',
                 column_config={name: st.column_config.NumberColumn(name, format=form) for name, form in formats.items()})
    st.download_button('Exporter la synthèse par canal (CSV)', csv_bytes(view),
                       file_name='synthese_canaux_filtree.csv', mime='text/csv', key='export_channels')

    st.markdown('**Quelles campagnes examiner ?**')
    campaign_metric = st.selectbox('Classer les campagnes par',
                                    ['chiffre_affaires_eur', 'conversions', 'depenses_eur', 'cpa_eur'],
                                    format_func=lambda k: LABELS[k], key='marketing_campaign_metric')
    bar(aggregate(filtered, ['campagne']), 'campagne', campaign_metric, 'marketing_campaigns')
    st.caption('Les campagnes peuvent couvrir des durées et des mix de canaux différents. '
               'Le classement ne mesure pas un effet causal.')
    insights(filtered, by_channel, simulated=provenance == 'Simulées')

    st.divider()
    st.subheader('Approfondir l’analyse')
    render_explorer(filtered, frequency)
    with st.expander('Carte interactive — conversions par ville'):
        valid = filtered.dropna(subset=['latitude', 'longitude'])
        geo = valid.groupby(['ville', 'latitude', 'longitude'], as_index=False)[ADDITIVE].sum()
        if geo.empty:
            st.info('Aucune coordonnée valide sur ce périmètre.')
        else:
            geo['rayon'] = (geo.conversions.clip(lower=0) ** .5) * 150
            deck = pdk.Deck(
                layers=[pdk.Layer('ScatterplotLayer', geo, get_position='[longitude, latitude]',
                                  get_radius='rayon', radius_min_pixels=5, radius_max_pixels=45,
                                  get_fill_color=[231, 138, 195, 190], pickable=True)],
                initial_view_state=pdk.ViewState(latitude=float(geo.latitude.mean()),
                                                 longitude=float(geo.longitude.mean()), zoom=4.5),
                tooltip={'text': '{ville}\nConversions : {conversions}\nCA (€) : {chiffre_affaires_eur}'},
            )
            st.pydeck_chart(deck, width='stretch')
            st.dataframe(geo[['ville', 'conversions', 'chiffre_affaires_eur']].rename(columns=LABELS),
                         hide_index=True, width='stretch')
        st.caption('Coordonnées du fichier, sans preuve de localisation des clients. '
                   'Bulles proportionnelles aux conversions (rayon plafonné pour la lisibilité). '
                   'Le tableau reste consultable si le fond de carte ne se charge pas.')
    with st.expander('Données filtrées, statistiques et export'):
        st.dataframe(filtered, hide_index=True, width='stretch')
        st.download_button('Exporter les observations filtrées (CSV)', csv_bytes(filtered),
                           file_name='observations_marketing_filtrees.csv', mime='text/csv', key='export_observations')
        st.markdown('**Statistiques descriptives des observations**')
        st.dataframe(filtered[METRICS].describe().rename(columns=LABELS), width='stretch')
        st.caption('count = valeurs renseignées ; mean = moyenne des observations ; std = écart-type ; '
                   '50 % = médiane. La moyenne des ratios individuels ne sert pas au calcul des KPI.')
        st.markdown('**Valeurs manquantes sur le périmètre sélectionné**')
        st.dataframe(filtered.isna().sum().rename('Valeurs manquantes').to_frame())
    with st.expander('Méthodologie, définitions et contrôles qualité'):
        st.write('Une ligne du fichier de démonstration correspond à une date et une plateforme, '
                 'avec une campagne, une région, une ville et un appareil associés. '
                 'Le fichier comprend 365 jours × 5 plateformes. Cette structure ne prouve pas une couverture '
                 'exhaustive de chaque région ou appareil.')
        definitions = [
            ('CA', 'Σ chiffre_affaires_eur', 'CA renseigné ; ni bénéfice ni revenu incrémental démontré.'),
            ('Dépenses', 'Σ depenses_eur', 'Coûts renseignés ; salaires, production et marges non documentés.'),
            ('Conversions', 'Σ conversions', 'Événements non définis ; ventes et clients uniques inconnus.'),
            ('Sessions', 'Σ sessions', 'Sessions renseignées, distinctes des clics et des visiteurs.'),
            ('Conversions / sessions', 'Σ conversions / Σ sessions × 100', 'Nombre d’événements pour 100 sessions.'),
            ('CA / dépenses', 'Σ CA / Σ dépenses', 'Rapport descriptif multicanal, pas un ROI.'),
            ('CTR', 'Σ clics / Σ impressions × 100', 'Rapport descriptif ; définition des impressions emailing non documentée.'),
            ('CPC et CPA', 'Σ dépenses / Σ clics ou Σ conversions', 'Ratios calculés après agrégation, pas moyennes simples.'),
        ]
        st.dataframe(pd.DataFrame(definitions, columns=['Indicateur', 'Formule', 'Interprétation']),
                     hide_index=True, width='stretch')
        st.write('Le ROAS concerne le CA attribué à la publicité rapporté aux dépenses publicitaires. '
                 'Le fichier inclut du SEO et de l’emailing, sans documentation des coûts ni modèle '
                 'd’attribution : son champ « roas » n’est donc pas utilisé comme KPI global. '
                 'Le ROI exigerait un résultat et des coûts complets ; aucune rentabilité n’est calculée.')
        st.write('Les champs ctr_pct, taux_conversion_pct, cpc_eur et cpa_eur sont recalculés. '
                 'Le champ roas fourni est conservé dans le détail pour traçabilité, mais ignoré dans les calculs. '
                 'Les contrôles suivants concernent uniquement la sélection active. '
                 'Les anomalies de volumes sont des points à vérifier, pas une preuve d’erreur métier.')
        st.dataframe(pd.Series(quality(filtered), name='Valeur').to_frame(), width='stretch')
        if filtered.duplicated().any():
            st.warning('Des doublons exacts sont conservés : confirmer la clé métier avant suppression. '
                       'Les totaux peuvent être surévalués.')
        st.caption('Toutes les sections, y compris les commentaires et exports, utilisent les mêmes filtres. '
                   'Les ratios à dénominateur nul restent indisponibles. '
                   'Un import contenant des bases numériques manquantes ou invalides est refusé avec un message explicite.')
