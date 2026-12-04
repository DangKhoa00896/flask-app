FROM python:3.12-slim

WORKDIR /app

# Không tạo file .pyc, in log ra ngay
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

# Cài thư viện trước để tận dụng cache (chỉ cài lại khi requirements.txt đổi)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Chép mã nguồn
COPY . .

EXPOSE 5000
CMD ["python", "app.py"]
