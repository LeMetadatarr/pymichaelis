"""A reply that cannot be read stops the client; it is never a result. No network."""
from pathlib import Path

import pytest
import requests

from pymichaelis import DICTIONARIES, NO_ENTRY, NO_TRANSCRIPTION, Blocked, Client, crawl, parse_entry, parse_suggestions

FIXTURES = Path(__file__).parent / "fixtures"
SPANISH = DICTIONARIES["espanhol"]


def page(name):
    return (FIXTURES / f"{name}.html").read_text(encoding="utf-8")


def parse(html):
    return parse_entry(html, "w", "espanhol", "https://michaelis.uol.com.br/x/")


class Session(requests.Session):
    def __init__(self, status, body):
        super().__init__()
        self.status, self.body = status, body

    def request(self, method, url, **kwargs):
        response = requests.Response()
        response.status_code, response._content = self.status, self.body.encode("utf-8")
        return response


def lookup(status, body):
    return Client(min_interval=0, session=Session(status, body)).lookup(SPANISH, "w")


def test_a_404_with_the_not_found_page_is_no_entry():
    assert lookup(404, page("not_found")).status == NO_ENTRY


@pytest.mark.parametrize("body", ["", "<html><head><title>Access denied</title></head></html>", page("pessoa")],
                         ids=["empty", "block page", "entry page"])
def test_another_404_stops(body):
    with pytest.raises(Blocked):
        lookup(404, body)


@pytest.mark.parametrize("item", ['{"label": "a"}', '"a"', '{"value": null}', "null"])
def test_a_suggestion_without_a_value_stops(item):
    with pytest.raises(Blocked):
        parse_suggestions('{"suggestions": [%s]}' % item)


@pytest.mark.parametrize("body", ['{"error": "x", "suggestions": []}', '{"suggestions": ""}',
                                  '{"suggestions": {}}', '{"suggestions": false}'])
def test_an_odd_suggest_reply_is_not_an_empty_list(body):
    with pytest.raises(Blocked):
        parse_suggestions(body)


@pytest.mark.parametrize("href", ['href="/verbete/abc/pessoal/"', ""], ids=["other path", "no href"])
def test_another_kind_of_link_stops(href):
    html = page("pessoa").replace('href="https://michaelis.uol.com.br/palavra/jPyq5/pessoal/"', href)
    assert html != page("pessoa")
    with pytest.raises(Blocked):
        parse(html)


@pytest.mark.parametrize("new", ["<tr>{}</tr>", "<font>{}</font>", "{}"], ids=["renamed", "other tag", "no tag"])
@pytest.mark.parametrize("name", ["pessoa", "a", "e"])
def test_a_transcription_outside_its_tag_stops(name, new):
    html = page(name)
    start, end = html.index("<et>"), html.index("</et>")
    changed = html[:start] + new.format(html[start + 4:end]) + html[end + 5:]
    with pytest.raises(Blocked):
        parse(changed)


@pytest.mark.parametrize("name", ["agio", "km"])
def test_an_entry_without_a_transcription_stays(name):
    assert parse(page(name)).status == NO_TRANSCRIPTION


@pytest.mark.parametrize("name", ["pessoa", "agio", "not_found"])
def test_a_cut_page_stops(name):
    html = page(name)
    for end in (len(html) - 7, html.index("</title>") + 3000):
        with pytest.raises(Blocked):
            parse(html[:end])


@pytest.mark.parametrize("name, old, new", [
    ("a", "<ei>1</ei>", "<ei>x</ei>"),
    ("a", "<ei>1</ei>", "<ei>²</ei>"),
], ids=["letter", "superscript"])
def test_a_homograph_that_is_no_number_stops(name, old, new):
    html = page(name)
    assert old in html
    with pytest.raises(Blocked, match="homograph"):
        parse(html.replace(old, new, 1))


LINK = 'href="https://michaelis.uol.com.br/palavra/jPyq5/pessoal/"'


@pytest.mark.parametrize("old, new", [
    ("</a>", "<ei>x</ei></a>"),
    (LINK, 'href="http://["'),
], ids=["homograph", "address"])
def test_a_link_that_cannot_be_read_stops(old, new):
    head, link, tail = page("pessoa").partition(LINK)
    assert link and old in link + tail
    with pytest.raises(Blocked, match="link"):
        parse(head + (link + tail).replace(old, new, 1))


def test_an_empty_part_of_speech_is_not_a_crash():
    html = ("<html><head><title>w</title></head><body><div class='verbete'><e1>w</e1><cg></cg>"
            "</div></body></html>")
    assert parse(html).status == NO_TRANSCRIPTION


def test_a_crawl_records_the_block(tmp_path):
    store = crawl.Store(tmp_path)
    code = crawl._guarded(store, lambda: parse(page("a").replace("<ei>1</ei>", "<ei>x</ei>", 1)))
    assert code == crawl.EXIT_BLOCKED
    assert "homograph" in store.stopped_path.read_text(encoding="utf-8")


def test_the_saved_missing_page_of_another_dictionary_is_no_entry():
    assert parse(page("not_found_moderno_espanhol")).status == NO_ENTRY
