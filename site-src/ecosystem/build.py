"""Build the unversioned Ecosystem section from the Markdown under site-src/ecosystem/docs."""
from __future__ import annotations

import argparse
import importlib.util
import shutil
import subprocess
import sys
from pathlib import Path
from types import SimpleNamespace

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "site-src" / "build"))

import assemble  # noqa: E402
import yaml  # noqa: E402
from context import BuildError  # noqa: E402

SITE_URL = "https://aindriub.github.io/rig-site/ecosystem/"
SOURCES = HERE / "docs"
COMPANION_NAV = ('<p><a href="../../">rig home</a> &middot; <a href="../../docs/">Documentation</a>'
                 ' &middot; <a href="../">Ecosystem</a></p>\n\n')
NAV_LINKS = {
    "index.md": '<p><a href="../">rig home</a> &middot; <a href="../docs/">Documentation</a></p>\n\n',
    "rig-hq.md": COMPANION_NAV,
    "rig-ui.md": COMPANION_NAV,
}


def _mermaid():
    path = ROOT / "site-src" / "build" / "transforms" / "50_mermaid.py"
    spec = importlib.util.spec_from_file_location("rig_ecosystem_mermaid", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def build(out: Path, theme: Path, work: Path, runner=None) -> None:
    build_dir = work / "ecosystem"
    if build_dir.exists():
        shutil.rmtree(build_dir)
    docs_dir = build_dir / "docs"
    docs_dir.mkdir(parents=True)
    for name, nav in NAV_LINKS.items():
        src = SOURCES / name
        if not src.is_file():
            raise BuildError(f"{src}: page source is missing")
        (docs_dir / name).write_text(nav + src.read_text(encoding="utf-8"), encoding="utf-8")
    shutil.copytree(SOURCES / "preview", docs_dir / "preview")
    _mermaid().apply(SimpleNamespace(docs_dir=docs_dir, cache_dir=work / "cache"), runner)
    assemble.install_theme(build_dir, docs_dir, theme)
    config = {
        "INHERIT": "theme/mkdocs.theme.yml",
        "site_name": "rig",
        "site_url": SITE_URL,
        "repo_url": "https://github.com/AindriuB/rig",
        "edit_uri": "",
        "strict": True,
        "validation": assemble.VALIDATION,
        "plugins": ["search"],
        "extra": {"generator": False},
        "markdown_extensions": assemble.MARKDOWN_EXTENSIONS,
        "nav": [{"Ecosystem": "index.md"}, {"rig-hq": "rig-hq.md"}, {"Rig UI": "rig-ui.md"}],
    }
    cfg = build_dir / "mkdocs.yml"
    cfg.write_text(yaml.safe_dump(config, sort_keys=False, allow_unicode=True),
                   encoding="utf-8")
    r = subprocess.run([sys.executable, "-m", "mkdocs", "build", "-q", "-f", str(cfg),
                        "-d", str(out)], capture_output=True, text=True)
    if r.returncode:
        sys.stdout.write(r.stdout)
        sys.stderr.write(r.stderr)
        raise BuildError(f"{cfg}: mkdocs build failed (exit {r.returncode})")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--theme", type=Path, default=ROOT / "site-src" / "theme")
    ap.add_argument("--build-dir", type=Path, default=ROOT / ".build",
                    help="scratch area for the generated site source and the diagram cache")
    args = ap.parse_args(argv)
    try:
        build(args.out.resolve(), args.theme.resolve(), args.build_dir.resolve())
    except BuildError as exc:
        print(exc, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
