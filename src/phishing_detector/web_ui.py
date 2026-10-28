"""Presentation helpers; user-controlled text is escaped before HTML rendering."""
from html import escape
import os
from pathlib import Path
from urllib.parse import urlsplit

import streamlit as st

ROOT = Path(__file__).resolve().parents[2]


def configured_model_path() -> Path:
    path = Path(os.environ.get('PHISHING_MODEL_PATH', 'artifacts/pwd2021-v2/model.joblib')).expanduser()
    return path if path.is_absolute() else ROOT / path


def apply_style() -> None:
    css = (ROOT / 'assets' / 'interface.css').read_text(encoding='utf-8')
    st.html(f'<style>{css}</style>')


def page_intro(kicker: str, title: str, description: str) -> None:
    st.html(f'<div class="eyebrow page-eyebrow">{escape(kicker)}</div>')
    st.title(title)
    st.markdown(description)


def result_card(result: dict) -> None:
    state = result['prediction']
    title, icon, explanation = {
        'legitimate': ('Likely legitimate', '✓', 'The URL patterns resemble legitimate examples in the training data.'),
        'phishing': ('Potential phishing', '!', 'The URL patterns resemble phishing examples in the training data. Treat this link with caution.'),
        'inconclusive': ('Inconclusive', '?', 'There are not enough comparable training examples for this type of URL.'),
    }[state]
    safe_url = escape(result['url'])
    hostname = escape(urlsplit(result['url']).hostname or '')
    st.html(f'''<section class="result-card result-{state}" role="status" aria-live="polite">
        <div class="result-top"><span class="result-symbol" aria-hidden="true">{icon}</span>
        <span class="eyebrow">MODEL ESTIMATE</span></div>
        <h2>{title}</h2><p>{explanation}</p>
        <div class="checked-address"><span class="detail-label">CHECKED URL</span><code>{safe_url}</code></div>
        <div class="domain-line"><span class="detail-label">ACTUAL HOSTNAME</span><code>{hostname}</code></div>
        <p class="result-limitation">{escape(result['limitation'])}</p>
        </section>''')


def footer() -> None:
    st.html('''<footer class="site-footer"><span>PHISHING DETECTOR <span class="footer-dot">/</span> Research prototype</span>
        <span>URL analysis. Informed decisions.</span></footer>''')
