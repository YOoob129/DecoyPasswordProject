FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

RUN mkdir -p /data

ENV PYTHONPATH=/app
ENV DATA_DIR=/data
ENV HONEY_CHECKER_URL=http://127.0.0.1:8000

EXPOSE 7860

CMD ["sh", "-c", "uvicorn src.honeychecker.api:app --host 127.0.0.1 --port 8000 & streamlit run src/interface/app.py --server.address 0.0.0.0 --server.port 7860"]
