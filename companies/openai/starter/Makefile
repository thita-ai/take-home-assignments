test:
	python3 -m unittest discover -s tests -v

check:
	python3 -m compileall -q .
	python3 -m unittest discover -s tests

requirements:
	CHECK=1 python3 -m unittest discover -s tests -v
