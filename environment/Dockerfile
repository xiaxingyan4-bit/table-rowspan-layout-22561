FROM python:3.8.15-slim
WORKDIR /exercise
COPY engine.py checks.py fixtures.json ./
CMD ["python", "-B", "-c", "import json, engine; print(engine.solve(json.load(open('fixtures.json'))['examples'][0]))"]
