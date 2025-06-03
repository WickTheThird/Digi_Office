.PHONY: run server install clean format help

PYTHON = python
PIP = pip
SRC_DIR = src
MAIN_MODULE = main.py

NPM = npm
SERVICES_DIR = services

help:
	@echo "Available targets:"
	@echo "  run        - Run the Digital Office game"
	@echo "  server     - Run the authentication server"
	@echo "  install    - Install all dependencies (Python and Node.js)"
	@echo "  format     - Format Python code using Black and isort"
	@echo "  clean      - Remove generated files"
	@echo "  help       - Show this help message"

run:
	cd $(SRC_DIR) && $(PYTHON) $(MAIN_MODULE)

server:
	cd $(SERVICES_DIR) && $(NPM) start

install: install-py install-node

install-py:
	$(PIP) install -r requirements.txt

install-node:
	cd $(SERVICES_DIR) && $(NPM) install

format:
	black $(SRC_DIR)
	isort $(SRC_DIR)

clean:
	find . -name "__pycache__" -type d -exec rm -rf {} +
	find . -name "*.pyc" -delete
	find . -name "*.pyo" -delete
	find . -name "*.pyd" -delete
	find . -name ".DS_Store" -delete