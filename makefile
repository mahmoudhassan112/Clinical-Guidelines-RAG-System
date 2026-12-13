install:
	pip install --upgrade pip &&\
	pip install -r requirements.txt

format:
	black src/*/*.py

lint:
	pylint --recursive=y --disable=R,C src

ruff-format:
	ruff format --check src

ruff-lint:
	ruff check src tests

test:
	pytest -vv --cov=src --cov-report=term-missing tests

typecheck:
	mypy --ignore-missing-imports --explicit-package-bases src

all: install format lint test typecheck
