FROM python:3.13

WORKDIR /app

COPY . .

RUN python pip install -r deps.txt .

COMMAND ["python","src/main.py"]