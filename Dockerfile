# Użyj oficjalnego obrazu Python z zainstalowanym Chrome i Chromedriverem
# To jest bazowy obraz, który ma już skonfigurowane Selenium
FROM selenium/standalone-chrome:latest

# Ustaw katalog roboczy w kontenerze
WORKDIR /app

# Skopiuj plik requirements.txt do kontenera
COPY requirements.txt .

# Zainstaluj zależności Pythona
# Pamiętaj, że środowisko selenium/standalone-chrome ma już swoje zależności
# Musimy zainstalować tylko te specyficzne dla naszego skryptu
RUN pip install --no-cache-dir -r requirements.txt

# Skopiuj skrypt scrapujący do kontenera
COPY job_board_estetic_1.py .

# Utwórz katalog 'output'
RUN mkdir -p output

# Komenda do uruchomienia skryptu Pythona
# Używamy ENTRYPOINT, ponieważ będziemy to wywoływać przez docker-compose
ENTRYPOINT ["python", "job_board_estetic_1.py"]