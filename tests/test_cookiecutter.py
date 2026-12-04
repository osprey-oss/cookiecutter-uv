from __future__ import annotations


def test_bake_project(bake):
    project = bake(project_name="my-project")
    assert project.path.name == "my-project"
    assert project.path.is_dir()


def test_cicd_contains_pypi_secrets(bake):
    project = bake()
    assert project.is_valid_yaml(".github/workflows/on-release-main.yml")
    assert project.file_contains(".github/workflows/on-release-main.yml", "PYPI_TOKEN")
    assert project.file_contains("Makefile", "build-and-publish")
