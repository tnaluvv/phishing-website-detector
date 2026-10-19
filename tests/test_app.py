from pathlib import Path
from streamlit.testing.v1 import AppTest


def test_app_has_clear_missing_model_message(monkeypatch, tmp_path):
    monkeypatch.setenv('PHISHING_MODEL_PATH', str(tmp_path / 'model.joblib'))
    app = AppTest.from_file(str(Path(__file__).parents[1] / 'app.py'), default_timeout=15).run()
    assert not app.exception
    assert app.title[0].value == 'Phishing Website Detector'
    assert app.warning


def test_app_rejects_invalid_url_and_displays_estimate(training_csv, tmp_path, monkeypatch):
    from phishing_detector.training import train
    run = tmp_path / 'run'
    train(training_csv, run, synthetic=True)
    monkeypatch.setenv('PHISHING_MODEL_PATH', str(run / 'model.joblib'))
    app = AppTest.from_file(str(Path(__file__).parents[1] / 'app.py'), default_timeout=15).run()
    app.text_input[0].set_value('invalid')
    app.button[0].click().run()
    assert app.error and not app.exception
    app.text_input[0].set_value('https://example.com/about')
    app.button[0].click().run()
    assert not app.exception
    assert app.info


def test_app_reports_insufficient_coverage_without_phishing_claim(training_csv, tmp_path, monkeypatch):
    from phishing_detector.training import train
    training_csv.write_text('url,label\n' + ''.join(f'https://site{i}.com,{i % 2}\n' for i in range(80)))
    run = tmp_path / 'run'
    train(training_csv, run, synthetic=True)
    monkeypatch.setenv('PHISHING_MODEL_PATH', str(run / 'model.joblib'))
    app = AppTest.from_file(str(Path(__file__).parents[1] / 'app.py'), default_timeout=15).run()
    app.text_input[0].set_value('https://www.coursera.org/learn/cyber-threat-hunting?lang=en')
    app.button[0].click().run()
    assert not app.exception
    assert any('Inconclusive' in item.value for item in app.warning)
    assert not any('Potential phishing' in item.value for item in app.info)
