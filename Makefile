.PHONY: help install dev run test lint format check docker-build docker-up docker-down clean

PYTHON=python
PIP=pip
UVICORN=uvicorn

help:
	@echo "Available commands:"
	@echo "  make install       Install project dependencies"
	@echo "  make dev           Run development server"
	@echo "  make run           Run production server"
	@echo "  make test          Run test suite"
	@echo "  make lint          Run Ruff linter"
	@echo "  make format        Format code with Black"
	@echo "  make check         Run lint and tests"
	@echo "  make docker-build  Build Docker image"
	@echo "  make docker-up     Start Docker containers"
	@echo "  make docker-down   Stop Docker containers"
	@echo "  make clean         Remove cache files"

install:
	$(PIP) install -r requirements.txt

dev:
	$(UVICORN) app.main:app --reload

run:
	$(UVICORN) app.main:app --host 0.0.0.0 --port 8000

test:
	pytest

lint:
	ruff check .

format:
	black .

check: lint test

docker-build:
	docker compose build

docker-up:
	docker compose up

docker-down:
	docker compose down

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	find . -type d -name ".pytest_cache" -exec rm -rf {} +
	find . -type d -name ".ruff_cache" -exec rm -rf {} +
	find . -type d -name "htmlcov" -exec rm -rf {} +