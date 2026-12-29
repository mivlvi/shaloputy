FROM python:3.12-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 ROOM_DATA=/data
WORKDIR /app
COPY src/requirements.txt src/requirements.txt
COPY hosting/requirements.txt hosting/requirements.txt
RUN pip install --no-cache-dir -r hosting/requirements.txt && mkdir /data && chown 10001:10001 /data
COPY src/ src/
COPY hosting/server.py hosting/
COPY hosting/templates/ hosting/templates/
USER 10001:10001
CMD ["python","hosting/server.py"]
