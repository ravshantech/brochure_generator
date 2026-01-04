# AI Company Brochure Generator 🚀 / AI Kompaniya Broshurasi Generatori 🚀

[English](#english) | [O'zbek](#ozbek)

---

<a name="english"></a>

## 🇬🇧 English Description

An autonomous Python agent that scrapes company websites, intelligently navigates to relevant sub-pages (Careers, Investors, About), and generates a professional brochure using GPT-4o.

It includes automatic localization, producing both **English** and **Uzbek** versions of the brochure.

### ✨ Features

- **Smart Navigation:** Does not just scrape the homepage. The AI analyzes links and decides which sub-pages to read for a complete picture.
- **Agentic Workflow:** Uses a "Router" AI to pick paths and a "Writer" AI to generate content.
- **Dual-Language Support:** Automatically translates the final brochure into Uzbek while preserving Markdown formatting.
- **Streamed Output:** Real-time text streaming to the console.

### 🛠️ Tech Stack

- **Python 3.10+**
- **OpenAI API** (GPT-4o / GPT-4o-mini)
- **BeautifulSoup4** (Web Scraping)

### 🚀 How to Run

1.  **Clone the repository**
    ```bash
    git clone [https://github.com/ravshantech/brochure-generator.git](https://github.com/ravshantech/brochure-generator.git)
    cd brochure-generator
    ```
2.  **Install Dependencies**
    ```bash
    pip install -r requirements.txt
    ```
3.  **Set up Environment Variables**
    Create a `.env` file and add your OpenAI Key:
    ```text
    OPENAI_API_KEY=sk-your-key-here
    ```
4.  **Run the Generator**
    ```bash
    python generator.py
    ```

---

<a name="ozbek"></a>

## 🇺🇿 O'zbekcha Tavsif

Kompaniya veb-saytlarini tahlil qiluvchi va professional broshuralar yaratuvchi avtonom Python agenti. Bu dastur shunchaki bosh sahifani o'qibgina qolmay, sun'iy intellekt yordamida "Karyera", "Investorlar" yoki "Biz haqimizda" kabi muhim bo'limlarni o'zi topadi va tahlil qiladi.

Dastur natijani avtomatik ravishda **Ingliz** va **O'zbek** tillarida taqdim etadi.

### ✨ Imkoniyatlari

- **Aqlli Navigatsiya:** AI havolalarni tahlil qiladi va eng muhim sahifalarni o'zi tanlaydi.
- **Agent Tizimi:** "Router" (yo'naltiruvchi) va "Writer" (yozuvchi) modullari birgalikda ishlaydi.
- **Ikki Tilli Qo'llab-quvvatlash:** Broshurani avtomatik tarzda o'zbek tiliga tarjima qiladi (Markdown formatini saqlagan holda).
- **Jonli Efir:** Matn yozilayotgan paytda terminalda jonli ko'rinib turadi.

### 🛠️ Texnologiyalar

- **Python 3.10+**
- **OpenAI API** (GPT-4o / GPT-4o-mini)
- **BeautifulSoup4** (Veb Scraping)

### 🚀 Qanday Ishlatiladi

1.  **Repozitoriyni yuklab oling**
    ```bash
    git clone [https://github.com/ravshantech/brochure-generator.git](https://github.com/ravshantech/brochure-generator.git)
    cd brochure-generator
    ```
2.  **Kutubxonalarni o'rnating**
    ```bash
    pip install -r requirements.txt
    ```
3.  **API Kalitni sozlang**
    `.env` faylini yarating va OpenAI kalitingizni kiriting:
    ```text
    OPENAI_API_KEY=sk-sizning-kalitingiz
    ```
4.  **Dasturni ishga tushiring**
    ```bash
    python generator.py
    ```

---

_Created by Ravshan_
