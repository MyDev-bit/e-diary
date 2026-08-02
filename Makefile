
all:  migration_autogenerate alembic_migrations run_python

add_database:
	python cli database add e_diary

migration_autogenerate:
	python cli migration autogenerate src/analysis/migrations first

alembic_migrations:
	alembic upgrade head

run_python:
	python src/main.py

add_root:
	python src/config.py
	python cli user add --name $(ROOT_NAME) --password $(ROOT_PASS) --status $(ROOT_STATUS)
