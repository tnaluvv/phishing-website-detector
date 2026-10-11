"""Load only trusted local joblib files; validation is not a pickle sandbox."""
import hashlib
import json
from pathlib import Path
import joblib
from .features import FEATURE_NAMES


def file_hash(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open('rb') as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b''):
            digest.update(chunk)
    return digest.hexdigest()


def write_json(path: Path, value: dict) -> None:
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')


def load_model(path: Path) -> dict:
    payload = joblib.load(path)
    if not isinstance(payload, dict) or payload.get('schema_version') != 1:
        raise ValueError('Unsupported model artifact schema')
    if tuple(payload.get('feature_names', ())) != FEATURE_NAMES:
        raise ValueError('Model feature schema does not match this application')
    if not hasattr(payload.get('estimator'), 'predict') or not payload.get('dataset_sha256'):
        raise ValueError('Incomplete model artifact')
    return payload


def verified_run(run_dir: Path) -> tuple[dict, dict]:
    manifest = json.loads((run_dir / 'manifest.json').read_text(encoding='utf-8'))
    if manifest.get('schema_version') != 1:
        raise ValueError('Unsupported run schema')
    for filename, key in [('model.joblib', 'model_sha256'), ('splits.csv', 'split_sha256')]:
        if file_hash(run_dir / filename) != manifest.get(key):
            raise ValueError(f'Run integrity check failed: {filename}')
    payload = load_model(run_dir / 'model.joblib')
    if payload['dataset_sha256'] != manifest.get('dataset_sha256'):
        raise ValueError('Model and dataset manifest do not match')
    return manifest, payload
