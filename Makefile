.PHONY: dev migrate seed

dev:
	docker-compose up --build

migrate:
	docker-compose run --rm backend alembic upgrade head

seed:
	docker-compose run --rm backend python app/data/seed.py
