FROM python:3.13-slim
WORKDIR /app
# Install the exact wheel CI tested; never rebuild from source here
COPY dist/*.whl /tmp/
RUN pip install --no-cache-dir /tmp/*.whl && rm /tmp/*.whl
USER nobody
EXPOSE 8000
CMD ["python", "-m", "agent.server"]
