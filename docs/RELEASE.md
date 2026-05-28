# Felix Release Guide

Felix ships as the `eidos-felix` package on PyPI because the plain `felix`
package name is already owned by another project. The installed command remains
`felix`.

This guide follows the Eidos Marketplace Standard and Ship Forge release rules:
test the built artifacts, publish through GitHub trusted publishing, and verify
the package from PyPI before calling the release complete.

## Preflight

Run these from the repo root:

```bash
git status --short --branch
python3 -m pytest -q
ruff check .
ruff format --check .
rm -rf dist/
python3 -m build
twine check dist/*
```

Then install the exact artifacts in clean virtual environments:

```bash
python3 -m venv /tmp/felix-wheel
/tmp/felix-wheel/bin/pip install dist/*.whl
/tmp/felix-wheel/bin/felix --help
/tmp/felix-wheel/bin/felix agent-template

python3 -m venv /tmp/felix-sdist
/tmp/felix-sdist/bin/pip install dist/*.tar.gz
/tmp/felix-sdist/bin/felix --help
```

The release is blocked if the wheel or sdist cannot install and run outside the
working tree.

## PyPI Trusted Publisher

Publishing uses GitHub OIDC. Do not create or store a long-lived `PYPI_TOKEN`.

Configure PyPI with:

- PyPI project name: `eidos-felix`
- GitHub owner: `eidos-agi`
- GitHub repository: `felix`
- Workflow: `publish.yml`
- Environment: `pypi`

GitHub also needs an environment named `pypi` for this repository.

## Release

After preflight passes and the trusted publisher is configured:

```bash
git tag -a v0.1.0 -m "Release v0.1.0"
git push origin main
git push origin v0.1.0
gh run watch --repo eidos-agi/felix --exit-status
```

Then verify from PyPI, not from the local dist directory:

```bash
python3 -m venv /tmp/felix-pypi
/tmp/felix-pypi/bin/pip install eidos-felix==0.1.0
/tmp/felix-pypi/bin/python -c "import felix; print(felix.__version__)"
/tmp/felix-pypi/bin/felix --help
```

Only after that verification should the release be announced as published.
