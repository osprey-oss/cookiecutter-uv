<p align="center">
  <img width="600" src="https://raw.githubusercontent.com/prism-oncology/cookiecutter-level-2/main/docs/static/prism_logo.svg">
</p style = "margin-bottom: 2rem;">

---

This is a template that can be used to initiate a Python project with all the necessary tools for the requirements needed for a [PRISM maturity-level-2 package](https://github.com/prism-oncology/contributing-guidelines/tree/main/maturity2_industrialized_package).

It supports the following features:

- [uv](https://docs.astral.sh/uv/) for dependency management
- CI/CD with [GitHub Actions](https://github.com/features/actions)
- Pre-commit hooks with [pre-commit](https://pre-commit.com/)
- Code quality with [ruff](https://github.com/charliermarsh/ruff) and [ty](https://docs.astral.sh/ty/)
- Publishing to [PyPI](https://pypi.org) by creating a new release on GitHub
- Testing and coverage with [pytest](https://docs.pytest.org/en/7.1.x/) and [codecov](https://about.codecov.io/)
- Documentation with [MkDocs](https://www.mkdocs.org/)

## Usage

### Requirements

Make sure to [install `uv`](https://docs.astral.sh/uv/getting-started/installation/) on your machine, as we will use it as a dependency manager.

### Template initialization

On your local machine, navigate to the directory in which you want to
create a project directory, and run the following command:

```bash
uvx cookiecutter https://github.com/prism-oncology/cookiecutter-level-2.git
```

Follow the prompts to configure your project.

### Setup finalization

Once completed, a new directory containing your project will be created. Then navigate into your newly created project directory and follow the instructions in the `README.md` to complete the setup of your project.

## Acknowledgements

This project is based on the [cookiecutter-uv](https://github.com/osprey-oss/cookiecutter-uv)
repository.
