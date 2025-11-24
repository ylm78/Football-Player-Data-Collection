.PHONY: help install setup test lint format clean run collect scheduler web docker-up docker-down

help:
	@echo "Football Data Collection - Makefile"
	@echo ""
	@echo "Available commands:"
	@echo "  make install     - Install dependencies"
	@echo "  make setup       - Setup project (install + init db)"
	@echo "  make test        - Run tests"
	@echo "  make lint        - Run linters"
	@echo "  make format      - Format code with black and isort"
	@echo "  make clean       - Clean cache and temporary files"
	@echo "  make run         - Run the application"
	@echo "  make collect     - Run data collection manually"
	@echo "  make scheduler   - Start the scheduler"
	@echo "  make web         - Start the web interface"
	@echo "  make docker-up   - Start Docker containers"
	@echo "  make docker-down - Stop Docker containers"

install:
	pip install -r requirements.txt

setup: install
	python scripts/init_db.py

test:
	pytest

lint:
	flake8 src tests
	mypy src

format:
	black src tests scripts
	isort src tests scripts

clean:
	find . -type d -name __pycache__ -exec rm -r {} +
	find . -type f -name "*.pyc" -delete
	find . -type f -name "*.pyo" -delete
	rm -rf .pytest_cache
	rm -rf .coverage
	rm -rf htmlcov
	rm -rf dist
	rm -rf build
	rm -rf *.egg-info

run:
	python src/main.py

collect:
	python src/main.py collect

scheduler:
	python src/main.py scheduler

web:
	python run_web.py

test-db:
	python src/test_db.py

docker-up:
	docker-compose up -d

docker-down:
	docker-compose down

