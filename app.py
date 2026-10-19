"""Local Streamlit interface; submitted URLs are never fetched."""
import json
import os
from pathlib import Path
import pandas as pd
import streamlit as st
from phishing_detector.evaluation import predict

st.set_page_config(page_title='Phishing Website Detector', page_icon='🔎')
st.title('Phishing Website Detector')
st.write('Check a URL using a machine learning model trained on lexical URL features.')
st.caption('The website is not opened. A prediction is an estimate, not a guarantee of safety.')
model_path = Path(os.environ.get('PHISHING_MODEL_PATH', 'artifacts/pwd2021-v2/model.joblib'))
if not model_path.is_file():
    st.warning('No trained model is available. Train a model first; see the README for setup commands.')
else:
    with st.form('url-check'):
        url = st.text_input('Website URL', placeholder='https://example.com')
        submitted = st.form_submit_button('Check URL')
    if submitted:
        try:
            result = predict(url, model_path)
            if result['synthetic']:
                st.warning('Demonstration model trained on synthetic data. Do not use it for real decisions.')
            if result['prediction'] == 'inconclusive':
                st.warning('Inconclusive — not enough comparable training examples for this type of URL.')
            else:
                st.info('Model estimate: ' + ('Potential phishing' if result['predicted_label'] else 'Likely legitimate'))
            st.caption(result['limitation'])
        except (ValueError, OSError, KeyError) as exc:
            st.error(f'Cannot check this URL: {exc}')
    comparison_path = model_path.parent / 'validation-metrics.json'
    if comparison_path.is_file():
        with st.expander('Model comparison — validation data'):
            results = json.loads(comparison_path.read_text(encoding='utf-8'))
            frame = pd.DataFrame({name: {key: result[key] for key in ('precision', 'recall', 'f1', 'accuracy')}
                                  for name, result in results.items()}).T
            st.dataframe(frame)
            st.caption('Selection uses validation F1. The held-out test report is generated separately.')
