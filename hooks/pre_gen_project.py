from __future__ import annotations

import re
import sys

PROJECT_NAME_REGEX = r"^[-a-z][-a-z0-9]+$"
project_name = "{{cookiecutter.project_name}}"
if not re.match(PROJECT_NAME_REGEX, project_name):
    print(f"ERROR: The project name {project_name} is not valid. Please use lowercase letters and hyphens (-).")
    sys.exit(1)

PROJECT_SLUG_REGEX = r"^[_a-z][_a-z0-9]+$"
project_slug = "{{cookiecutter.project_slug}}"
if not re.match(PROJECT_SLUG_REGEX, project_slug):
    print(f"ERROR: The project slug {project_slug} is not valid. Please use lowercase letters and underscores (_).")
    sys.exit(1)
