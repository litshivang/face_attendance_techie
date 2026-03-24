# ---- Base Image ----
FROM python:3.10-slim

# ---- System Dependencies ----
RUN apt-get update && apt-get install -y \
    build-essential \
    libgl1 \
    && rm -rf /var/lib/apt/lists/*

# ---- Set Working Directory ----
WORKDIR /app

# ---- Copy Requirements ----
COPY requirements.txt .

# ---- Install Dependencies ----
RUN pip install --no-cache-dir -r requirements.txt

# ---- Copy Project ----
COPY . .

# ---- Expose Port ----
EXPOSE 8000

# ---- Run Application ----
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]