import html
import re
import sys
from pathlib import Path

import pytest

LANDING = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(LANDING))
import build  # noqa: E402

CAPS = LANDING / "captures" / "whats-new"
COMMANDS = ["rig --help", "rig workflow show --tree", "rig workflow show --graph"]


@pytest.fixture(scope="module")
def page(tmp_path_factory):
    d = tmp_path_factory.mktemp("wn")
    build.build(d)
    return (d / "index.html").read_text(encoding="utf-8")


@pytest.fixture(scope="module")
def section(page):
    m = re.search(r'<section[^>]*id="whats-new".*?</section>', page, re.S)
    assert m, "no whats-new section"
    return m.group(0)


def test_section_placement(page, section):
    assert "<h2" in section and "What's new in rig 1.1</h2>" in section
    assert page.index("What it prints") < page.index('id="whats-new"') < page.index('id="push-panel"')


def test_captures_verbatim_in_section(section):
    files = sorted(CAPS.glob("*.txt"))
    assert len(files) == 3
    for f, cmd in zip(files, COMMANDS):
        text = f.read_text(encoding="utf-8")
        lines = text.split("\n")
        assert lines[0] == f"$ {cmd}"
        assert re.fullmatch(r"# rig 1\.1\.\d+, captured \d{4}-\d{2}-\d{2}", lines[1])
        assert html.escape(text.rstrip("\n"), quote=False) in section
    assert (CAPS / "01-help.txt").read_text(encoding="utf-8").endswith("\n…\n")


def test_no_term_block(section):
    assert "term-block" not in section


def test_css_static_and_unwrapped():
    css = (LANDING / "styles" / "whats-new.css").read_text(encoding="utf-8")
    assert "white-space: pre;" in css and "overflow-x: auto" in css
    for word in ("animation", "transition", "@keyframes"):
        assert word not in css


def test_links(section):
    assert '<a href="ecosystem/">' in section
    assert '<a href="changelog/">' in section
    assert "runs standalone" in section and "optional" in section


def test_load_captures_both_folders_and_duplicate(tmp_path):
    src = tmp_path / "src"
    (src / "captures" / "whats-new").mkdir(parents=True)
    (src / "captures" / "01-a.txt").write_text("a\n")
    (src / "captures" / "whats-new" / "01-b.txt").write_text("b\n")
    assert set(build.load_captures(src)) == {"a", "b"}
    (src / "captures" / "whats-new" / "02-a.txt").write_text("x\n")
    with pytest.raises(build.BuildError) as e:
        build.load_captures(src)
    assert "01-a.txt" in str(e.value) and "02-a.txt" in str(e.value)
