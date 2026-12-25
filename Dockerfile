FROM python:3.12-slim
WORKDIR /demo
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt && mkdir /data && chown 10001 /data
COPY agentfence.py api.py ledger.py ./
ENV AGENTFENCE_DB=/data/audit.db
USER 10001
CMD ["python","-m","uvicorn","api:app","--host","0.0.0.0","--port","8000"]
