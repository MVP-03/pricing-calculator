.PHONY: test install clean run

install:
	pip install pytest

test:
	pytest

run:
	python -m src data/sample_input.json

clean:
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -name '*.pyc' -delete
