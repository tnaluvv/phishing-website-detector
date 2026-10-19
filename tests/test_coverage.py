import pytest

from phishing_detector.coverage import training_coverage, unsupported_reason, url_category
from phishing_detector.data import Record


@pytest.mark.parametrize('url, expected', [
    ('https://www.coursera.org', 'root'),
    ('https://www.coursera.org/', 'root'),
    ('https://www.coursera.org/#lesson', 'root'),
    ('https://www.coursera.org/learn', 'path'),
    ('https://www.coursera.org/learn/', 'path'),
    ('https://www.coursera.org?q=Machine%20Learning', 'query'),
    ('https://www.coursera.org/?q=Machine%20Learning', 'query'),
    ('https://www.coursera.org/learn?Token=AbC', 'query'),
])
def test_url_categories_preserve_root_equivalence_and_query_precedence(url, expected):
    assert url_category(url) == expected


def test_training_coverage_counts_both_classes_in_all_categories():
    records = (
        Record('https://a.com', 0, 'a.com'),
        Record('https://b.com/', 0, 'b.com'),
        Record('https://c.com/login', 1, 'c.com'),
        Record('https://d.com/?q=AbC', 1, 'd.com'),
    )
    assert training_coverage(records) == {
        'root': {'0': 2, '1': 0},
        'path': {'0': 0, '1': 1},
        'query': {'0': 0, '1': 1},
    }


def test_phishing_paths_without_legitimate_paths_are_unsupported():
    records = tuple(
        [Record(f'https://good{i}.com', 0, f'good{i}.com') for i in range(5)]
        + [Record(f'https://bad{i}.com/login', 1, f'bad{i}.com') for i in range(5)]
    )
    reason = unsupported_reason('https://www.coursera.org/learn', training_coverage(records))
    assert isinstance(reason, str) and reason
    assert 'path' in reason.lower()
    assert '0' in reason and '5' in reason


@pytest.mark.parametrize('label', [0, 1])
def test_repeated_urls_from_one_domain_do_not_satisfy_coverage(label):
    records = tuple(
        [Record(f'https://part{i}.shared.com/lesson{i}', label, 'shared.com') for i in range(100)]
        + [Record(f'https://other{i}.com/course', 1 - label, f'other{i}.com') for i in range(5)]
    )
    coverage = training_coverage(records)
    assert coverage['path'][str(label)] == 1
    assert unsupported_reason('https://www.coursera.org/learn', coverage) is not None


@pytest.mark.parametrize('suffix', ['', '/', '/learn', '/?q=AbC', '/learn?q=AbC'])
def test_five_independent_domains_per_class_support_the_category(suffix):
    records = tuple(
        Record(f'https://class{label}-site{i}.com' + suffix, label, f'class{label}-site{i}.com')
        for label in (0, 1) for i in range(5)
    )
    coverage = training_coverage(records)
    assert unsupported_reason('https://www.coursera.org' + suffix, coverage) is None
    assert unsupported_reason('https://www.coursera.org' + suffix, coverage, minimum_domains=6) is not None


def test_empty_or_missing_coverage_is_unsupported():
    assert training_coverage(()) == {
        'root': {'0': 0, '1': 0},
        'path': {'0': 0, '1': 0},
        'query': {'0': 0, '1': 0},
    }
    assert unsupported_reason('https://www.coursera.org/', {}) is not None
    assert unsupported_reason('https://www.coursera.org/?q=AbC', {'query': {'0': 5}}) is not None
