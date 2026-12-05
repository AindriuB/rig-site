import importlib.util
import re
import subprocess
import sys
from pathlib import Path

import pytest
import yaml

ECO = Path(__file__).resolve().parents[1]
BUILD = ECO.parents[0] / "build"
sys.path.insert(0, str(BUILD))
_spec = importlib.util.spec_from_file_location("ecosystem_build", ECO / "build.py")
eco = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(eco)

SVG = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1 1"><g/></svg>'


def fake_runner(argv):
    out = next(a.split(":")[0] for a in argv if a.endswith(":/out"))
    Path(out, "diagram.svg").write_text(SVG)
    return subprocess.CompletedProcess(argv, 0, "", "")


@pytest.fixture(scope="module")
def built(tmp_path_factory):
    tmp = tmp_path_factory.mktemp("eco")
    out = tmp / "out"
    eco.build(out, ECO.parents[0] / "theme", tmp / "work", fake_runner)
    return tmp, out


def page(out, name):
    return (out / name / "index.html" if name else out / "index.html").read_text()


def test_writes_pages_and_config(built):
    tmp, out = built
    assert (out / "index.html").is_file() and (out / "rig-hq" / "index.html").is_file()
    cfg = yaml.safe_load((tmp / "work" / "ecosystem" / "mkdocs.yml").read_text())
    assert cfg["strict"] is True and cfg["INHERIT"] == "theme/mkdocs.theme.yml"
    ui = page(out, "rig-ui")
    for name in ("flow", "run"):
        assert f'src="../preview/{name}.png"' in ui
        assert (out / "preview" / f"{name}.png").is_file()


def test_overview_content(built):
    _, out = built
    text = re.sub(r"<[^>]+>", " ", page(out, ""))
    assert "rig works on its own" in text and "optional" in text
    for name in ("rig-relay", "rig-hq", "rig-ui"):
        assert name in text
    assert "v0.1.0" in text and "early preview" in text


def test_mermaid_prerendered(built):
    _, out = built
    html = page(out, "")
    assert 'class="mermaid"' not in html and "language-mermaid" not in html
    assert "#only-light" in html and "#only-dark" in html
    assert html.count("<img") >= 2 and "Optional Rig Relay" in html
    assert len(list((out / "assets" / "diagrams").glob("*.svg"))) == 2


def test_rig_hq_page(built):
    _, out = built
    html = page(out, "rig-hq")
    assert "rig-hq v0.5.0" in html
    assert "ghcr.io/aindriub/rig-hq" in html and "SHA256SUMS" in html
    assert "rig-relay login" in html and "--server" in html
    assert 'href="https://github.com/AindriuB/rig-hq"' in html
    assert 'href="https://github.com/AindriuB/rig-hq/releases"' in html


def test_back_links_and_absolute_hq_links(built):
    _, out = built
    assert 'href="../"' in page(out, "") and 'href="../docs/"' in page(out, "")
    hq = page(out, "rig-hq")
    assert 'href="../../"' in hq and 'href="../../docs/"' in hq
    for html in (page(out, ""), hq):
        for url in re.findall(r'href="(https?://github\.com/[^"]*rig-hq[^"]*)"', html):
            assert url.startswith("https://github.com/AindriuB/rig-hq"), url


def test_failure_reports_path(tmp_path, monkeypatch):
    monkeypatch.setattr(eco, "SOURCES", tmp_path / "nowhere")
    with pytest.raises(eco.BuildError, match="nowhere.*missing"):
        eco.build(tmp_path / "o2", ECO.parents[0] / "theme", tmp_path / "w2", fake_runner)
