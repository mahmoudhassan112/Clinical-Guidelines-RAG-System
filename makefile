install:
	pip install --upgrade pip &&\
	pip install -r requirements.txt

install-azure:
	pip install --upgrade pip &&\
	pip install -r requirements-azure.txt

format:
	black src/*/*.py


lint:
	pylint --recursive=y --disable=R,C src

test:
	pytest -vv --cov=src --cov-report=term-missing tests

all: install format lint test
