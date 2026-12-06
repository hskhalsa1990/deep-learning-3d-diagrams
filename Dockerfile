FROM python:3.11-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
RUN pip install --no-cache-dir -e .

ENTRYPOINT ["dl3d-generate"]
CMD ["--gif", "--out", "/out"]
