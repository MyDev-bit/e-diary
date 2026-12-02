FROM python:3.13

WORKDIR /app


LABEL version=0.1

COPY pyproject.toml .
RUN pip install .

RUN apt install make


COPY . .
RUN python src/core/config/config.py

EXPOSE ${APP_PORT}
LABEL mod=${MODE}
LABEL app_port=${APP_PORT}


CMD make
