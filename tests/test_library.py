"""Live tests against the NCCU Primo endpoint. Needs network."""
import pytest

from nccu_library_mcp.cli import main
from nccu_library_mcp.library import search

FIELDS = {"title", "creator", "ispartof", "date", "type", "source", "recordid", "fulldisplay_url", "abstract"}


def test_paper_keywords_have_hits():
    r = search("audit quality spillover", limit=5)
    assert r["total"] > 0 and len(r["docs"]) == 5
    for d in r["docs"]:
        assert set(d) == FIELDS and d["title"] and d["recordid"]
        assert d["fulldisplay_url"].startswith("https://nccu.primo.exlibrisgroup.com/discovery/fulldisplay?docid=")


def test_newspaper_headline_one_hit():
    r = search("Disney lines up defence against Comcast")
    assert r["total"] == 1
    assert "financial times" in r["docs"][0]["ispartof"].lower()
    assert r["docs"][0]["type"] == "newspaper_article"


def test_dollar_and_number_title_zero_hits():
    r = search("Comcast launches $54.6bn hostile bid for Disney")
    assert r == {"total": 0, "docs": []}


def test_offset_pages_do_not_overlap():
    p1 = search("corporate governance", limit=10, offset=0)
    p2 = search("corporate governance", limit=10, offset=10)
    ids1, ids2 = {d["recordid"] for d in p1["docs"]}, {d["recordid"] for d in p2["docs"]}
    assert len(ids1) == len(ids2) == 10 and not ids1 & ids2


def test_local_holding_link_uses_local_context():
    r = search("台灣公司治理雙年報", limit=5)
    local = [d for d in r["docs"] if d["recordid"].startswith("alma")]
    assert local and all("&context=L&" in d["fulldisplay_url"] for d in local)


def test_comma_in_query_does_not_break():
    assert search("Comcast, Disney, hostile bid", limit=1)["total"] > 0


@pytest.mark.parametrize("kw", [dict(q=" "), dict(q="x", limit=0), dict(q="x", limit=51),
                                dict(q="x", offset=-1), dict(q="x", sort="title")])
def test_bad_params_raise(kw):
    with pytest.raises(ValueError):
        search(**kw)


def test_cli_bad_limit_exits_1(capsys):
    assert main(["search", "x", "--limit", "0"]) == 1
    assert "limit must be" in capsys.readouterr().err
