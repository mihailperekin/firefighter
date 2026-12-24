FROM ollama/ollama:latest AS ollama
FROM python:3.12-slim-trixie AS dependencies
ENV PIP_NO_CACHE_DIR=1
RUN apt-get update && apt-get install -y --no-install-recommends libgl1 libglib2.0-0 libgomp1 git ca-certificates && rm -rf /var/lib/apt/lists/*
COPY requirements/ /requirements/
RUN pip install --index-url https://download.pytorch.org/whl/cpu torch==2.8.0 torchvision==0.23.0
RUN pip install -r /requirements/app.txt -r /requirements/yolo.txt

FROM dependencies
RUN pip install 'gunicorn>=23,<26' 'whitenoise>=6.8,<7'
COPY --from=ollama /bin/ollama /bin/ollama
COPY --from=ollama /usr/lib/ollama/*.so* /usr/lib/ollama/llama-server /usr/lib/ollama/*LICENSE* /usr/lib/ollama/
WORKDIR /app
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 MPLBACKEND=Agg YOLO_AUTOINSTALL=false YOLO_OFFLINE=true TORCH_FORCE_NO_WEIGHTS_ONLY_LOAD=1 OLLAMA_HOST=127.0.0.1:11434 OLLAMA_MODELS=/data/models OLLAMA_NUM_PARALLEL=1 OLLAMA_NO_CLOUD=1
RUN useradd -m -u 10001 firefighter && mkdir /data && chown firefighter /data
COPY Firefighter/ Firefighter/
COPY FIREFIGHTERAI/ FIREFIGHTERAI/
COPY manage.py docker/start.sh ./
RUN sed -i 's/\r$//' start.sh && DJANGO_SECRET_KEY=collect-only python manage.py collectstatic --noinput
COPY models/ models/
RUN test "$(wc -c < models/best.pt)" -gt 100000000
USER firefighter
EXPOSE 8000
CMD ["bash","start.sh"]

