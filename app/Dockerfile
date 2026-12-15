FROM python:3.12-slim
WORKDIR /app
COPY server.py .
RUN useradd -m app && chown app:app /app/server.py
USER app
EXPOSE 8080
HEALTHCHECK --interval=10s --timeout=3s CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8080/healthz')"
CMD ["python", "server.py"]
