.PHONY: build test demo grafico serve assets check clean
build:
	python3 -c "import ast,pathlib; [ast.parse(p.read_text(encoding='utf-8')) for p in pathlib.Path('src').rglob('*.py')]; print('build ok')"
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1786 demo
grafico:
	./bin/ara1786 grafico assets/grafico.svg
serve:
	./bin/ara1786 serve
assets:
	python3 tools/make_assets.py
check: build test
	./bin/ara1786 grafico /tmp/ara1786-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1786-grafico-check.svg
	./bin/ara1786 demo > /dev/null
	./bin/ara1786 notebook exemplo/edicao.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
