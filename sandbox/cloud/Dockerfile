FROM python:3.12-slim
WORKDIR /app
RUN pip install --no-cache-dir gunicorn==23.0.0
COPY sandbox/responder.py sandbox/responder.py
COPY sandbox/cloud/app.py sandbox/cloud/app.py
USER 65534:65534
ENV PORT=8080
CMD ["sh", "-c", "exec gunicorn --bind 0.0.0.0:$PORT sandbox.cloud.app:application"]
