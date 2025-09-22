PYTHON := python3

.PHONY: install format lint refactor test

install:
	$(PYTHON) -m pip install -U pip
	$(PYTHON) -m pip install -r requirements.txt

format:
	$(PYTHON) -m black src test

lint:
	$(PYTHON) -m flake8 src test

refactor: format lint

test:
	$(PYTHON) -m pytest -q


