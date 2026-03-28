FROM python:3.11-slim

WORKDIR /app

COPY pyproject.toml .
RUN pip install --no-cache-dir -e .

COPY llm_model_duel/ llm_model_duel/

ENTRYPOINT ["llm-model-duel"]
