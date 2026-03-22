FROM python:3.12-slim
WORKDIR /service
COPY shared-lib /build/shared-lib
RUN pip install --no-cache-dir /build/shared-lib
COPY compliance-service /service
RUN pip install --no-cache-dir -r requirements.txt
EXPOSE 8003
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8003"]
