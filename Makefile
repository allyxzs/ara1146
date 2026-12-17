.PHONY: test demo grafico serve assets check clean
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1146 demo
grafico:
	./bin/ara1146 grafico assets/grafico.svg
serve:
	./bin/ara1146 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1146 grafico /tmp/ara1146-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1146-grafico-check.svg
	./bin/ara1146 demo > /dev/null
	./bin/ara1146 guide exemplo/tema.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
