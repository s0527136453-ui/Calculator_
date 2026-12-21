FROM python:3.13-slim
WORKDIR /app
COPY requirements.txt .

RUN pip install -r requirements.txt
COPY calculator.py .
CMD ["python", "calculator.py", "add", "4", "6"]