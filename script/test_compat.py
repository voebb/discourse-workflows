"""Run the actual compatibility job scripts with fixture refs and a fake GitHub CLI."""
import os
import subprocess
import tempfile
import textwrap
import unittest
from pathlib import Path

from sync_compat import PLUGINS, THEMES, render

SHA = "a" * 40
OLD = "b" * 40
FAKE = r"""
git() {
  [[ "$1" == ls-remote ]] || return 1
  echo "$GITHUB_SHA refs/tags/v2026.9.0"
  echo "$GITHUB_SHA refs/tags/v$STABLE.0"
  echo "$GITHUB_SHA refs/tags/v2026.12.0-beta.1"
  echo "$GITHUB_SHA refs/heads/release/$STABLE"
}
gh() {
  case "$*" in
    *matching-refs*) echo "$EXISTING" ;;
    *git/ref/heads/main*) echo "$HEAD" ;;
    *"POST repos/test/repo/git/refs"*) echo "$*" ;;
    *dispatches*) echo 19 ;;
    *actions/runs/19*) echo "$RUN_SHA completed $RESULT" ;;
    *) return 1 ;;
  esac
}
"""


class CompatTest(unittest.TestCase):
    def execute(self, index, expect=0, project="wiblio-easy-access", **overrides):
        workflow = render(project)
        minimum = workflow.split('MINIMUM: "')[1].split('"')[0]
        script = workflow.split("        run: |\n")[index].split("\n\n")[0]
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "output"
            env = dict(PATH=os.environ["PATH"], GITHUB_REPOSITORY="test/repo",
                       GITHUB_OUTPUT=str(output), GITHUB_STEP_SUMMARY=directory+"/summary",
                       GITHUB_SERVER_URL="https://example.invalid", GITHUB_SHA=SHA,
                       RUN_SHA=SHA, EXPECTED=SHA, HEAD=SHA, EXISTING="", RESULT="success",
                       BRANCH="d-compat/2026.11", DEFAULT_BRANCH="main",
                       MINIMUM=minimum, STABLE="2026.11")
            env.update(overrides)
            proc = subprocess.run(["bash", "-c", FAKE + textwrap.dedent(script)],
                                  env=env, capture_output=True, text=True, timeout=5)
            self.assertEqual(proc.returncode, expect, proc.stdout + proc.stderr)
            return output.read_text() if output.exists() else proc.stdout

    def test_select_latest_stable(self):
        self.assertIn("branch=d-compat/2026.11", self.execute(1))

    def test_preserve_existing(self):
        self.assertIn("existing=" + OLD, self.execute(1, EXISTING=OLD))

    def test_minimum(self):
        self.assertNotIn("branch=", self.execute(1, project="wiblio-pdf-viewer"))

    def test_office_supports_stable_releases_from_october(self):
        result = self.execute(1, project="wiblio-office", STABLE="2026.10")
        self.assertIn("branch=d-compat/2026.10", result)
        self.assertIn("core=" + SHA, result)
        self.assertNotIn("branch=", self.execute(1, project="wiblio-office", STABLE="2026.9"))
        self.assertNotIn("branch=", self.execute(1, STABLE="2026.10"))

    def test_create_only_at_checked_sha(self):
        self.assertIn("ref=refs/heads/d-compat/2026.11 -f sha=" + SHA, self.execute(2))
        self.execute(2, 1, HEAD=OLD)

    def test_branch_ci_conclusion(self):
        self.execute(3, RUN_SHA=OLD, EXPECTED=OLD)
        self.execute(3, 1, RUN_SHA=OLD)
        for conclusion in ("cancelled", "failure", "skipped"):
            self.execute(3, 1, RESULT=conclusion)

    def test_wiblio_plugins_use_release_gated_ci_from_2026_11(self):
        for plugin in (
            "wiblio-easy-access",
            "wiblio-imprint",
            "wiblio-reviews",
            "wiblio-topic-type-selection",
        ):
            with self.subTest(plugin=plugin):
                workflow = render(plugin)
                self.assertIn('MINIMUM: "2026.11"', workflow)
                self.assertIn("uses: ./.github/workflows/discourse-plugin.yml", workflow)
                self.assertIn("candidate_core: ${{ needs.release.outputs.core }}", workflow)

    def test_projects_requiring_december_core(self):
        for name in ("discourse-theme-wiblio", "wiblio", "wiblio-logo-generator", "wiblio-pdf-viewer"):
            with self.subTest(name=name):
                self.assertNotIn("branch=", self.execute(1, project=name, STABLE="2026.11"))
                self.assertIn("branch=d-compat/2026.12", self.execute(1, project=name, STABLE="2026.12"))

    def test_target_workflow_and_gate(self):
        for name in THEMES + PLUGINS:
            text = render(name)
            ci = "discourse-theme.yml" if name in THEMES else "discourse-plugin.yml"
            self.assertIn("uses: ./.github/workflows/" + ci, text)
            self.assertIn("workflows/" + ci + "/dispatches", text)
            self.assertIn("needs.candidate.result == 'success' && needs.release.outputs.existing == ''", text)
            self.assertNotIn("slack", text.lower())
            self.assertNotIn("webhook", text.lower())
        with self.assertRaises(ValueError):
            render("unmanaged")


if __name__ == "__main__":
    unittest.main()
