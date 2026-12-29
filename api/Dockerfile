mhs@srv-akademik-250660121045:~/proyek-siakad$ cat api/Dockerfile
FROM python:3.11-slim
WORKDIR /app
RUN pip install --no-cache-dir flask gunicorn
COPY app.py .
USER 1000:1000
CMD ["gunicorn", "-b", "0.0.0.0:5000", "app:app"]
