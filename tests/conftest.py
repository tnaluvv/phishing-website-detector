import csv
import pytest


@pytest.fixture
def training_csv(tmp_path):
    path = tmp_path / 'training.csv'
    with path.open('w', encoding='utf-8', newline='') as stream:
        writer = csv.writer(stream)
        writer.writerow(['url', 'label'])
        for i in range(80):
            writer.writerow([f'https://site{i}.com/' + ('login-123?verify=1' if i % 2 else 'about'), i % 2])
    return path
