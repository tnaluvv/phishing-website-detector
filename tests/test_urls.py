import socket
import pytest
from phishing_detector.urls import normalize_url, domain_group


@pytest.mark.parametrize('raw, expected', [
    (' HTTPS://Example.COM/a?x=1#part ', 'https://example.com/a?x=1'),
    ('https://bücher.de/X', 'https://xn--bcher-kva.de/X'),
    ('http://[::1]:80/a', 'http://[::1]:80/a'),
    ('http://user:pass@example.com:8080/', 'http://user:pass@example.com:8080/'),
])
def test_normalization(raw, expected):
    assert normalize_url(raw) == expected


@pytest.mark.parametrize('raw', ['', 'example.com', 'ftp://example.com', 'https:///x',
    'https://a.com:99999', 'https://a.com:no', 'https://a.com/\nx',
    'https://a.com\\evil', 'https://bad host.com', 'https://-bad.com'])
def test_invalid_urls(raw):
    with pytest.raises(ValueError):
        normalize_url(raw)


def test_grouping_is_offline(monkeypatch):
    def forbidden(*args, **kwargs):
        raise AssertionError('Network access is forbidden')
    monkeypatch.setattr(socket.socket, 'connect', forbidden)
    assert domain_group('https://a.example.co.uk/x') == 'example.co.uk'
    assert domain_group('https://alice.github.io') == 'alice.github.io'
    assert domain_group('https://bob.github.io') == 'bob.github.io'
    assert domain_group('http://127.0.0.1') == '127.0.0.1'
    assert domain_group('http://localhost') == 'localhost'


def test_modern_unicode_domains_are_not_conflated():
    assert normalize_url('https://faß.de') == 'https://xn--fa-hia.de'
    assert normalize_url('https://faß.de') != normalize_url('https://fass.de')
    assert domain_group('https://faß.de') == domain_group('https://xn--fa-hia.de')


@pytest.mark.parametrize('host', ['127.1', '2130706433', '0177.0.0.1', '0x7f000001', '999.1.2.3'])
def test_noncanonical_ip_literals_are_rejected(host):
    with pytest.raises(ValueError, match='IP'):
        normalize_url('http://' + host)
