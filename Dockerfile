# SPDX-License-Identifier: Apache-2.0
FROM python:3.12-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
RUN useradd --create-home --uid 1000 podtap
WORKDIR /app
COPY podtap ./podtap
COPY manifest ./manifest
COPY llms.txt ./llms.txt
COPY schemas ./schemas
USER podtap
EXPOSE 8805
HEALTHCHECK --interval=15s --timeout=5s --retries=3 CMD python3 -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8805/health', timeout=3)"
CMD ["python3", "-m", "podtap.cli", "serve", "--host", "0.0.0.0", "--port", "8805"]
