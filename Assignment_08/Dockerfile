FROM python:3.12.10-slim-bookworm@sha256:fd95fa221297a88e1cf49c55ec1828edd7c5a428187e67b5d1805692d11588db
WORKDIR /app
ENV POETRY_VIRTUALENVS_CREATE=false PIP_DISABLE_PIP_VERSION_CHECK=1
COPY poetry-toolchain.txt .
RUN pip install --no-cache-dir -r poetry-toolchain.txt
COPY pyproject.toml poetry.lock ./
RUN poetry install --only main --no-root --no-interaction
COPY pipeline.py .
CMD ["python", "-u", "pipeline.py"]
