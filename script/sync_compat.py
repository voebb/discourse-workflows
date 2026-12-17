"""Keep public and private Wiblio compatibility jobs identical without cross-repository access."""
import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
THEMES = (
    "discourse-theme-wiblio",
    "wiblio-calendar-event-hover",
    "wiblio-chat-bubbles",
    "wiblio-composer-improvements",
    "wiblio-status-update",
    "wiblio-topic-draft-confirmation",
)
PLUGINS = (
    "wiblio",
    "wiblio-easy-access",
    "wiblio-imprint",
    "wiblio-logo-generator",
    "wiblio-office",
    "wiblio-pdf-viewer",
    "wiblio-reviews",
    "wiblio-topic-type-selection",
)
MINIMUM_RELEASES = {
    "discourse-theme-wiblio": "2026.12",
    "wiblio": "2026.12",
    "wiblio-logo-generator": "2026.12",
    "wiblio-office": "2026.10",
    "wiblio-pdf-viewer": "2026.12",
}


def render(name):
    if name not in THEMES + PLUGINS:
        raise ValueError(name)
    ci = "discourse-theme.yml" if name in THEMES else "discourse-plugin.yml"
    floor = MINIMUM_RELEASES.get(name, "2026.11")
    template = (ROOT / "templates/d-compat-branch.yml.in").read_text()
    return template.replace("__CI__", ci).replace("__MINIMUM__", floor)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    drift = []
    for name in THEMES + PLUGINS:
        target = ROOT.parent / name / ".github/workflows/d-compat-branch.yml"
        expected = render(name)
        if target.is_file() and target.read_text() == expected:
            continue
        if args.check:
            drift.append(name)
        else:
            target.write_text(expected)
    if drift:
        raise SystemExit("Outdated workflows in " + ", ".join(drift))


if __name__ == "__main__":
    main()
