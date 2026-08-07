FROM python:3.13

WORKDIR /app


LABEL version=0.1

COPY deps.txt .
RUN pip install -r deps.txt

RUN apt install make


COPY . .
RUN python src/config.py

EXPOSE ${APP_PORT}
LABEL mod=${MODE}
LABEL app_port=${APP_PORT}


CMD make