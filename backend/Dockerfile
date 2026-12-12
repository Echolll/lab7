FROM python:3.12

WORKDIR /app

RUN pip install --no-cache-dir pdm

COPY pyproject.toml pdm.lock README.md ./
COPY src/ ./src/

RUN python -c "from pathlib import Path; p=Path('README.md'); p.write_text(p.read_bytes().decode('cp1251'), encoding='utf-8')"

RUN pdm install --prod

EXPOSE 8080

ENTRYPOINT ["pdm","run","python","-m","user_backend"]