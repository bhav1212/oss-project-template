"""Seed the current repository on explicit workflow dispatch; never reopen closed issues."""

import json
import os
import subprocess

repo = os.environ["GH_REPO"]


def gh(*args):
    return subprocess.check_output(["gh", *args], text=True)


existing = set(
    json.loads(
        gh(
            "api",
            "--paginate",
            "--slurp",
            f"repos/{repo}/issues?state=all&per_page=100",
            "--jq",
            '[.[][] | select(has("pull_request") | not) | .title]',
        )
    )
)
labels = json.loads(gh("label", "list", "-R", repo, "--limit", "100", "--json", "name"))
if not any(label["name"] == "good first issue" for label in labels):
    gh(
        "label",
        "create",
        "good first issue",
        "-R",
        repo,
        "--color",
        "7057ff",
        "--description",
        "A scoped starting point for contributors",
    )
for title, body in [
    (
        "Add a second synthetic quickstart example",
        "Demonstrate a different supported input and include its actual output. Do not use personal or employer data.",
    ),
    (
        "Document one important input limit",
        "Reproduce a real limit, document what the user sees, and add a focused regression test if behavior changes.",
    ),
    (
        "Improve the first-run troubleshooting guide",
        "Start from a clean clone, identify one reproducible setup problem, and document a verified recovery step.",
    ),
]:
    if title not in existing:
        print(
            gh(
                "issue",
                "create",
                "-R",
                repo,
                "--label",
                "good first issue",
                "--title",
                title,
                "--body",
                body,
            ).strip()
        )
