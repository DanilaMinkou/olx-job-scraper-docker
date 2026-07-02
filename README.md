# olx-job-scraper-docker
Automated job offer scraper for OLX platform utilizing Python, Selenium, and BeautifulSoup, fully containerized with Docker and PostgreSQL.

# Containerized OLX Job Board Scraper

A professional, fully containerized data extraction tool designed to automate the process of scraping and structuring job offers from the Polish classifieds platform OLX. 

The application uses an advanced workflow to handle dynamic pagination, extract key financial/location metrics, and synchronize execution with a relational database.

## 🚀 Key Features

* **Dynamic Content Handling:** Utilizes **Selenium WebDriver** in headless mode to bypass initial JavaScript renders and successfully interact with dynamic elements (e.g., cookie banners and pagination lists).
* **Data Parsing:** Leverages **BeautifulSoup4** for precise DOM traversal, extracting attributes such as job title, direct URLs, salaries, contract types, and posting dates.
* **Docker Multi-Container Orchestration:** Features a multi-stage architecture powered by `docker-compose`. The scraper waits to initiate until the **PostgreSQL** database service passes its internal health checks (`service_healthy`).
* **Persistent Data Infrastructure:** Features automated local directory mapping (`./output`) to persist scraped data on the host machine directly from the running container.

## 🛠️ Tech Stack & Libraries

* **Language:** Python 3.11
* **Automation & Scraping:** Selenium (Chrome Standalone), BeautifulSoup4
* **DevOps & Infrastructure:** Docker, Docker Compose
* **Database:** PostgreSQL

## ⚙️ Local Development Setup

To inspect the system architecture locally, ensure you have Docker Desktop installed, then run:

```bash
# Build and run the entire ecosystem
docker compose up --build
```

---

## ⚖️ Prawa autorskie / Copyright & Intellectual Property

**Wszelkie prawa zastrzeżone / All rights reserved.**

Kod źródłowy tego projektu został udostępniony publicznie **wyłącznie w celach prezentacji portfolio kandydata** oraz weryfikacji jego umiejętności technicznych podczas procesów rekrutacyjnych. 

* Kopiowanie, powielanie, modyfikowanie, dystrybucja lub komercyjne wykorzystywanie całości lub fragmentów tego kodu bez wyraźnej, pisemnej zgody autora jest **surowo zabronione**.
* Projekt nie posiada dołączonej otwartej licencji (No License) – prawa autorskie pozostają w 100% przy autorze.

