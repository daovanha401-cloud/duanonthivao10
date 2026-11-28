FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PORT=10000

WORKDIR /app

COPY ung_dung_thi_vao_10.py ./ung_dung_thi_vao_10.py
COPY de_thi ./de_thi

RUN mkdir -p /app/data \
    && useradd --create-home --uid 10001 appuser \
    && chown -R appuser:appuser /app

USER appuser

EXPOSE 10000

CMD ["python", "ung_dung_thi_vao_10.py"]
