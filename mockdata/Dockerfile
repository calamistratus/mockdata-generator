FROM python:3.14

WORKDIR .

COPY . .

# install netcat for wait logic
RUN apt-get update

RUN pip install --upgrade pip
RUN pip install poetry

COPY pyproject.toml poetry.lock ./

RUN poetry config virtualenvs.create false
RUN poetry install --no-root

RUN chmod +x entrypoint.sh

CMD ["./entrypoint.sh"]