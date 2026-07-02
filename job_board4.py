from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from bs4 import BeautifulSoup
import time

def scrape_all_pages(job_query):
    # Przygotowanie zapytania: spacje zamieniamy na myślniki
    base_query = job_query.strip().lower().replace(" ", "-")
    base_url = f"https://www.olx.pl/praca/q-{base_query}/"
    
    # Konfiguracja Selenium
    chrome_options = Options()
    # Jeśli chcesz uruchomić w trybie headless, odkomentuj poniższą linię
    chrome_options.add_argument("--headless")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    
    service = Service("chromedriver.exe")  # Upewnij się, że chromedriver.exe jest w folderze lub w PATH
    driver = webdriver.Chrome(service=service, options=chrome_options)
    
    # Najpierw pobieramy stronę podstawową, żeby wyłuskać maksymalną liczbę stron
    driver.get(base_url)
    try:
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "ul.pagination-list"))
        )
    except Exception as e:
        print(f"Nie udało się załadować paska paginacji dla '{job_query}': {e}")
    
    time.sleep(5)  # Dodatkowy czas na załadowanie dynamicznych treści
    page_source = driver.page_source
    soup = BeautifulSoup(page_source, "html.parser")
    
    # Szukamy wszystkich linków paginacyjnych (np. "1", "2", ..., "25")
    page_links = soup.select("ul.pagination-list a[data-testid^='pagination-link-']")
    max_page = 1
    if page_links:
        try:
            pages = [int(link.get_text(strip=True)) for link in page_links if link.get_text(strip=True).isdigit()]
            if pages:
                max_page = max(pages)
        except Exception as e:
            print("Błąd przy parsowaniu numerów stron:", e)
    
    print(f"Maksymalna liczba stron dla '{job_query}': {max_page}")
    
    all_offers = []
    
    # Iterujemy po stronach od 1 do max_page
    for page in range(1, max_page + 1):
        if page == 1:
            current_url = base_url
        else:
            current_url = base_url + f"?page={page}"
        
        print(f"Scraping strony {page}: {current_url}")
        driver.get(current_url)
        
        try:
            WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "div[data-cy='l-card']"))
            )
        except Exception as e:
            print(f"Oferty nie zostały załadowane poprawnie na stronie {page}: {e}")
            continue
        
        time.sleep(2)
        page_source = driver.page_source
        soup = BeautifulSoup(page_source, "html.parser")
        
        # Znajdujemy wszystkie oferty – elementy z atrybutem data-cy="l-card"
        job_cards = soup.select("div[data-cy='l-card']")
        print(f"Znaleziono {len(job_cards)} ofert na stronie {page}")
        
        for card in job_cards:
            # Tytuł: szukamy <h4 class="css-1eb6or2"> wewnątrz <a class="css-13gxtrp">
            title_tag = card.select_one("a.css-13gxtrp h4.css-1eb6or2")
            title = title_tag.get_text(strip=True) if title_tag else "Brak tytułu"

            # Link: pobieramy href z <a class="css-13gxtrp"> i dopełniamy domeną OLX
            link_tag = card.select_one("a.css-13gxtrp")
            link = "https://www.olx.pl" + link_tag["href"] if link_tag and link_tag.has_attr("href") else "Brak linku"
            
            # Wynagrodzenie: zazwyczaj w <p class="css-zgm539">
            salary_tag = card.select_one("p.css-zgm539")
            salary = salary_tag.get_text(strip=True) if salary_tag else "Brak wynagrodzenia"

            # Lokalizacja i rodzaj umowy: zakładamy, że są w dwóch elementach <p class="css-15khyzd">
            p_tags = card.select("p.css-15khyzd")
            if len(p_tags) >= 2:
                location = p_tags[0].get_text(strip=True)
                contract = p_tags[1].get_text(strip=True)
            else:
                location = "Brak lokalizacji"
                contract = "Brak rodzaju umowy"
            
            # Data publikacji: zwykle znajduje się w <div class="css-znslth"> <p class="css-996jis">
            date_tag = card.select_one("div.css-znslth p.css-996jis")
            date_posted = date_tag.get_text(strip=True) if date_tag else "Brak daty"
            
            result_line = (
                f"Tytuł: {title}\n"
                f"Link: {link}\n"
                f"Wynagrodzenie: {salary}\n"
                f"Lokalizacja: {location}\n"
                f"Rodzaj umowy: {contract}\n"
                f"Data publikacji: {date_posted}\n"
            )
            all_offers.append(result_line)
    
    driver.quit()
    return all_offers

# Lista zapytań – dodaj tutaj stanowiska, dla których chcesz przeszukiwać OLX
job_queries = ["programista cnc", "elektromechanik"]

for job in job_queries:
    offers = scrape_all_pages(job)
    # Tworzymy nazwę pliku, zamieniając spacje na podkreślenia
    file_name = job.strip().lower().replace(" ", "_") + ".txt"
    with open(file_name, "w", encoding="utf-8") as f:
        for offer in offers:
            f.write(offer + "\n" + "-" * 50 + "\n")
    print(f"Dane dla '{job}' zostały zapisane do {file_name}")
