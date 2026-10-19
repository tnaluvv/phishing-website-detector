import csv
import json
from phishing_detector.training import train
from phishing_detector.evaluation import predict


def test_root_only_legitimate_training_cannot_judge_coursera_path(tmp_path):
    source = tmp_path / 'biased.csv'
    with source.open('w', newline='', encoding='utf-8') as stream:
        writer = csv.writer(stream)
        writer.writerow(['url', 'label'])
        for i in range(120):
            writer.writerow([f'https://site{i}.com' + ('/login' if i % 2 else ''), i % 2])
    manifest_path = train(source, tmp_path / 'run', synthetic=True)
    result = predict('https://www.coursera.org/learn/cyber-threat-hunting', manifest_path.parent / 'model.joblib')
    assert result['prediction'] == 'inconclusive'
    assert result['predicted_label'] is None
    assert 'training' in result['reason'].lower()
    manifest = json.loads(manifest_path.read_text())
    assert manifest['training_coverage']['path']['0'] == 0


def test_root_slash_has_identical_prediction(training_csv, tmp_path):
    path = train(training_csv, tmp_path / 'run', synthetic=True)
    a = predict('https://www.coursera.org', path.parent / 'model.joblib')
    b = predict('https://www.coursera.org/', path.parent / 'model.joblib')
    assert a == b
