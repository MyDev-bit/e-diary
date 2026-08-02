FROM python:3.13

WORKDIR /app
COPY deps.txt .
RUN pip install -r deps.txt
RUN apt install make

COPY . .


CMD make