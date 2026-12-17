"""Calculs indépendants de Streamlit : totaux additifs et ratios pondérés.

Aucune conversion n'est assimilée à une vente. Le fichier ne documente ni
l'événement de conversion, ni les coûts complets, ni le modèle d'attribution.
"""
import numpy as np
import pandas as pd

DIMENSIONS = ['campagne', 'canal', 'plateforme', 'pays', 'region', 'ville', 'appareil']
ADDITIVE = ['impressions', 'clics', 'sessions', 'conversions',
            'depenses_eur', 'chiffre_affaires_eur']
RATIOS = {
    'ctr_pct': ('clics', 'impressions', 100),
    'taux_conversion_pct': ('conversions', 'sessions', 100),
    'cpc_eur': ('depenses_eur', 'clics', 1),
    'cpa_eur': ('depenses_eur', 'conversions', 1),
    'ca_depenses': ('chiffre_affaires_eur', 'depenses_eur', 1),
}
LABELS = {
    'date': 'Date', 'campagne': 'Campagne', 'canal': 'Canal',
    'plateforme': 'Plateforme', 'pays': 'Pays', 'region': 'Région',
    'ville': 'Ville', 'appareil': 'Appareil', 'latitude': 'Latitude (°)',
    'longitude': 'Longitude (°)', 'impressions': 'Impressions', 'clics': 'Clics',
    'sessions': 'Sessions', 'conversions': 'Conversions (événements)',
    'depenses_eur': 'Dépenses renseignées (€)',
    'chiffre_affaires_eur': "Chiffre d’affaires (€)", 'ctr_pct': 'CTR (%)',
    'taux_conversion_pct': 'Conversions / sessions (%)',
    'cpc_eur': 'Coût par clic (€)', 'cpa_eur': 'Coût par conversion (€)',
    'ca_depenses': 'CA / dépenses renseignées (×)',
}


def divide(numerator, denominator):
    """Une division impossible est indisponible, jamais remplacée par zéro."""
    if isinstance(denominator, pd.Series):
        return numerator.div(denominator.where(denominator > 0))
    return numerator / denominator if pd.notna(denominator) and denominator > 0 else np.nan


def add_ratios(frame):
    out = frame.copy()
    for metric, (num, den, scale) in RATIOS.items():
        out[metric] = divide(out[num], out[den]) * scale
    return out


def prepare_data(raw):
    """Validation stricte : pas de suppression silencieuse ni de NA transformé en 0.

    Les colonnes de ratios fournies sont ignorées et recalculées depuis les bases.
    Les doublons sont signalés mais conservés, faute de clé métier contractuelle.
    """
    required = ['date', *DIMENSIONS, *ADDITIVE, 'latitude', 'longitude']
    missing = sorted(set(required) - set(raw.columns))
    if missing:
        raise ValueError('Colonnes obligatoires absentes : ' + ', '.join(missing))
    if raw.empty:
        raise ValueError('Le fichier ne contient aucune ligne.')
    df = raw.copy()
    df['date'] = pd.to_datetime(df['date'], errors='coerce')
    if df['date'].isna().any():
        raise ValueError('Dates absentes ou invalides : corriger le fichier avant analyse.')
    df['date'] = df['date'].dt.normalize()
    for col in ADDITIVE:
        values = pd.to_numeric(df[col], errors='coerce')
        if values.isna().any() or not np.isfinite(values).all() or (values < 0).any():
            raise ValueError(f'{col} : valeurs absentes, non numériques, infinies ou négatives.')
        if col not in ['depenses_eur', 'chiffre_affaires_eur'] and (values % 1 != 0).any():
            raise ValueError(f'{col} : les volumes doivent être des entiers.')
        df[col] = values
    for col in DIMENSIONS:
        df[col] = df[col].astype('string').str.strip().fillna('Non renseigné').replace('', 'Non renseigné')
    # Des coordonnées invalides n'empêchent pas les KPI : exclusion de la carte seulement.
    for col, limit in [('latitude', 90), ('longitude', 180)]:
        values = pd.to_numeric(df[col], errors='coerce')
        df[col] = values.where(values.between(-limit, limit))
    return add_ratios(df)


def totals(df):
    # Une somme vide n'est pas affichée par l'UI : le cas vide est traité en amont.
    return add_ratios(pd.DataFrame([df[ADDITIVE].sum()])).iloc[0]


def aggregate(df, dimensions):
    # D'abord sommer les composantes, ensuite seulement calculer les ratios.
    return add_ratios(df.groupby(dimensions, as_index=False, dropna=False)[ADDITIVE].sum())


def filter_data(df, selections, start, end):
    mask = df['date'].between(pd.Timestamp(start), pd.Timestamp(end))
    for dimension, selected in selections.items():
        mask &= df[dimension].isin(selected)
    return df.loc[mask].copy()


def time_series(df, frequency):
    """Pas de remplissage à zéro des dates absentes : absence ≠ activité nulle."""
    keys = df.copy()
    keys['date'] = keys['date'].dt.to_period(frequency).dt.start_time
    return aggregate(keys, ['date'])


def quality(df):
    return {
        'Lignes': len(df),
        'Doublons exacts (conservés)': int(df.duplicated().sum()),
        'Dates distinctes': df['date'].nunique(),
        'Coordonnées absentes ou invalides': int(df[['latitude', 'longitude']].isna().any(axis=1).sum()),
        'Conversions supérieures aux sessions': int((df.conversions > df.sessions).sum()),
        'Sessions supérieures aux clics': int((df.sessions > df.clics).sum()),
        'Lignes avec dépenses nulles': int((df.depenses_eur == 0).sum()),
        'Dimensions non renseignées': int(df[DIMENSIONS].eq('Non renseigné').sum().sum()),
    }


def fmt(value, decimals=0, suffix=''):
    if pd.isna(value) or not np.isfinite(value):
        return 'N/D'
    return f'{value:,.{decimals}f}'.replace(',', '\u202f').replace('.', ',') + suffix


def csv_bytes(df):
    return df.to_csv(index=False, date_format='%Y-%m-%d').encode('utf-8-sig')
