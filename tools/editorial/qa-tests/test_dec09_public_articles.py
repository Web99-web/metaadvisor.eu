EXPECTED = {'en': ['https://metaadvisor.eu/news/bank-of-america-xrp-ledger-ai-patent/', 'https://metaadvisor.eu/news/bitcoin-cryptographic-weaknesses-market-selloff/', 'https://metaadvisor.eu/news/broadridge-tokenizes-own-shares/', 'https://metaadvisor.eu/news/jpmorgan-data-breach-investigation/', 'https://metaadvisor.eu/news/kucoin-eu-ban-proposed-sanctions/'], 'hr': ['https://metaadvisor.eu/hr/news/bank-of-america-patent-ai-xrp-ledger/', 'https://metaadvisor.eu/hr/news/bitcoin-kriptografske-slabosti-rasprodaja/', 'https://metaadvisor.eu/hr/news/broadridge-tokenizirao-vlastite-dionice/', 'https://metaadvisor.eu/hr/news/jpmorgan-istrazuje-mogucu-kradu-podataka/', 'https://metaadvisor.eu/hr/news/kucoin-eu-zabrana-poslovanja-prijedlog-sankcija/'], 'de': ['https://metaadvisor.eu/de/news/bank-of-america-patent-ki-xrp-ledger/', 'https://metaadvisor.eu/de/news/bitcoin-kryptografische-schwachstellen-ausverkauf/', 'https://metaadvisor.eu/de/news/broadridge-tokenisiert-eigene-aktien/', 'https://metaadvisor.eu/de/news/jpmorgan-untersucht-moeglichen-datendiebstahl/', 'https://metaadvisor.eu/de/news/kucoin-eu-geschaeftsverbot-sanktionsvorschlag/']}

import hashlib
import json
import sys
from pathlib import Path
from urllib.parse import parse_qs, unquote, urlsplit
from xml.etree import ElementTree as ET
from lxml import html

public = Path(sys.argv[1])
origin = 'https://metaadvisor.eu'
BASELINE_SITEMAPS = {'en': (1570, 'ec661baa6b084e2d45131ada55b869a1fe05b8d13c362b4e244249b03a81aa71'), 'hr': (1575, '690e9180509826bae2f56c255a5205ebba0651fc4fab2142b4fe3589c8a3fd12'), 'de': (1575, 'd572f18ab9172d9b21187295e44671dea8b10c0bce7c312cbbe48b60e22b01e3')}
peers = {}
for lang, urls in EXPECTED.items():
    prefix = '' if lang == 'en' else lang + '/'
    index = {row['url']:row for row in json.loads((public / prefix / 'index.json').read_text(encoding='utf-8'))}
    sitemap = {node.text for node in ET.parse(public / lang / 'sitemap.xml').findall('./{*}url/{*}loc')}
    assert (len(sitemap), hashlib.sha256("\n".join(sorted(sitemap)).encode()).hexdigest()) == BASELINE_SITEMAPS[lang], (lang, len(sitemap))
    for url in urls:
        path = urlsplit(url).path
        row = index[path]
        page = html.parse(public / unquote(path.lstrip('/')) / 'index.html')
        assert page.xpath('//head/link[@rel="canonical"]/@href') == [url], url
        assert page.xpath('//head/meta[@name="robots"]/@content') == ['index, follow'], url
        assert url in sitemap and row['tags'], url
        filters = [parse_qs(urlsplit(href).fragment).get('tag',[None])[0]
                   for href in page.xpath('//a[contains(@href,"#tag=")]/@href')
                   if urlsplit(href).path == '/' + prefix]
        assert set(row['tags']).issubset(filters), (url, row['tags'], filters)
        peers[url] = {node.get('hreflang'):node.get('href') for node in page.xpath('//head/link[@hreflang]')}
for url, links in peers.items():
    assert all(links.get(lang) in peers for lang in EXPECTED), (url, links)
    assert all(url in peers[links[lang]].values() for lang in EXPECTED), (url, links)
print(f'Actual articles verified: {len(peers)}')
