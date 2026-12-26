FROM python:3.12-slim
WORKDIR /app
COPY server.py ./server.py
COPY web ./web
ENV IN_CONTAINER=1 APP_PORT=8000 OLLAMA_URL=http://ollama:11434 OLLAMA_MODEL=qwen3:0.6b
EXPOSE 8000
USER 10001:10001
CMD ["python", "server.py"]
