.PHONY: build lint test
build:
	python3 -m compileall -q ./*.py
lint:
	@set -eu; out=$$(python3 -m tabnanny ./*.py); test -z "$$out" || { echo "$$out"; exit 1; }
test:
	python3 -c 'import unittest as u, sys; s=u.defaultTestLoader.discover("."); assert s.countTestCases() > 0; r=u.TextTestRunner(verbosity=2).run(s); sys.exit(not r.wasSuccessful() or bool(r.skipped))'
