FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# O comando "COPY . ." copia todas as pastas do projeto para dentro do container
COPY . .

CMD ["python", "-u", "main.py"]
