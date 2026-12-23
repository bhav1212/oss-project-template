# Open-source project template

![Status: alpha](https://img.shields.io/badge/status-alpha-205782)

A working Python starter for an honest, reproducible open-source release.

![Actual terminal output from the starter reading-time example](docs/demo.png)

## The problem

A new repository often starts with a pitch but no runnable example. This template includes a tiny local CLI, focused tests and CI so you can replace a working loop with your own.

## Features

Python 3.12 + uv lockfile, tested example, lint/test workflow on pushes and pull requests, contribution guide, bug/feature templates, ignored local secrets, and an optional manual workflow that seeds three `good first issue` tickets. No account, model or external service is needed to run the example.

## Quickstart

```sh
git clone https://github.com/bhav1212/oss-project-template.git
cd oss-project-template
uv run --locked oss-example "A local-first reading tool." --wpm 3
uv run --locked pytest -q
```

Install [uv](https://docs.astral.sh/uv/) first. The example prints four words and a two-minute estimate at the deliberately slow example rate.

### If the shell cannot find `oss-example`

A fresh clone contains the source, but the command is installed in the
project environment. Even after setup, a separate terminal may report
`command not found` or “the term 'oss-example' is not recognized”.

From the folder containing `uv.lock`, run the full `uv run --locked oss-example`
command from the quickstart. It uses the project's environment without a
global install or a PATH change.

Expected output is `4 words / approximately 2 min at 3 words per minute`.
If the shell cannot find `uv` itself, install [uv](https://docs.astral.sh/uv/)
and reopen the terminal first.

## Configuration

The CLI accepts `--wpm` or the `WORDS_PER_MINUTE` environment variable. `.env.example` documents the setting; copying the file does not automatically load it. Never commit actual `.env` files, API keys, personal documents or employer data.

## Architecture

```mermaid
flowchart LR
  Input[User text and reading speed] --> Validation
  Validation --> Count[Local word count]
  Count --> Output[Reading-time estimate]
```

## Using this template

1. Select **Use this template → Create a new repository**. Set it public when ready.
2. Replace the starter with your actual MVP. Update the package name, entry point, pitch, problem, features, quickstart, configuration, diagram, roadmap, screenshot and license. Put only working features under Features.
3. Use a matching badge and topic: `status-alpha`, `status-beta` or `status-stable`. Add `portfolio` plus at least one of `agents`, `germany`, `research`, `education`, `data`, `music`, `travel`. Set a one-sentence repo description and `https://bhaveshjain.com/projects#YOUR-REPO` as its homepage if publishing in Bhavesh's portfolio.
4. GitHub copies files, **not** topics, issues or secrets. Run **Actions → Seed three starter issues → Run workflow** once or create three better project-specific tickets. Replace the example screenshot with your own real output.
5. Verify the clean-clone quickstart and green CI. The [Projects directory](https://bhaveshjain.com/projects) refreshes daily; optional title, featured order, demo, writing link and screenshot overrides live in the website source.

## Roadmap

Optional alternate license guidance and additional starter stacks. This template itself is intentionally not tagged `portfolio`.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Keep the starter dependency-light.

## License

[MIT](LICENSE). When deriving a project, update the copyright holder and choose a license appropriate for the new work.
