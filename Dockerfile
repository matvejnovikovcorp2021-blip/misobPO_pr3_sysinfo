FROM python:3.9-slim

WORKDIR /app

RUN pip install --no-cache-dir psutil flask

COPY app.py .

EXPOSE 5001

CMD ["python", "app.py"]