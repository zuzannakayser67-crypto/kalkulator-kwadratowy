# Użyj Pythona jako bazy (nasz "system operacyjny" w pudełku)
FROM python:3.11-slim

# Stwórz folder /app wewnątrz kontenera
WORKDIR /app

# Skopiuj listę bibliotek i zainstaluj je
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Skopiuj całą resztę plików (Twoje app.py i foldery)[cite: 1]
COPY . .

# Powiedz Dockerowi, że będziemy korzystać z portu 5000[cite: 1]
EXPOSE 5000

# Uruchom aplikację za pomocą Gunicorn (serwer produkcyjny)[cite: 1]
CMD ["gunicorn", "-b", "0.0.0.0:5000", "app:app"]