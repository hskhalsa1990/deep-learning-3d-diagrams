.PHONY: all diagrams gifs test ml web examples check coverage clean

all: diagrams gifs

diagrams:
	python generate.py

gifs:
	python make_gifs.py

test:
	python run_tests.py

web:
	npm install && npm run typecheck && npm run build

ml:
	python ml_run.py

examples:
	python run_examples.py

check:
	python check_artifacts.py

coverage:
	python measure_coverage.py --min 80

clean:
	find . -name __pycache__ -prune -exec rm -rf {} +
