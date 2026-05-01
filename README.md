# 📺 Teletext 101 - Nederlands Nieuwsschraper

Een moderne Teletext 101-geïnspireerde app die live headlines scraped van **NU.nl**, **NOS.nl** en **RTL Nieuws**.

## ✨ Features

- 🔴 **Live scraping** - Haalt echte headlines van Nederlandse nieuwssites
- 📱 **Responsive design** - Werkt op desktop, tablet en mobiel
- 🎨 **Retro Teletekst styling** - Zwarte achtergrond, monospace font, klassieke look
- 🔄 **Auto-refresh** - Automatisch bijwerken elke 5 minuten
- 🌐 **Web-based** - Geen installatie nodig, draait in browser
- ⚡ **Caching** - Voorkomt overmatig scrapen

## 🚀 Quick Start

### 1. Clone & Setup

```bash
# Clone repository
git clone https://github.com/JOUW_USERNAME/teletext-101.git
cd teletext-101

# Install dependencies
pip install -r requirements.txt
```

### 2. Run Streamlit App

```bash
streamlit run app.py
```

App opent op: `http://localhost:8501`

## 📦 Requirements

- Python 3.8+
- Streamlit
- BeautifulSoup4
- Requests

## 🏗️ Deployment

### Deploy op Streamlit Cloud (Gratis!)

1. Push naar GitHub
2. Ga naar [streamlit.io/cloud](https://streamlit.io/cloud)
3. Klik "New app"
4. Selecteer repo, branch `main`, file `app.py`
5. Deploy! ✨

### Deploy op andere platforms

**Heroku:**
```bash
heroku create teletext-101
git push heroku main
```

**Railway:**
Connect je GitHub repo en het werkt automatisch

**Replit:**
Importeer GitHub repo en run `streamlit run app.py`

## 🔧 Techniek

- **Web Scraping**: BeautifulSoup4 + Requests
- **Frontend**: Streamlit met custom CSS
- **Caching**: Streamlit's @st.cache_data (5 minuten)
- **User-Agent**: Geloofwaardige browser headers

## 📝 Structuur

```
teletext-101/
├── app.py              # Streamlit app
├── requirements.txt    # Python dependencies
├── README.md          # Dit bestand
└── .gitignore         # Git ignore file
```

## ⚠️ Disclaimers

- Dit project scraped publieke webpagina's
- Respecteer robots.txt en ToS van nieuwssites
- Cache beperkt requests naar ~1 per 5 minuten
- Mocht dit breken: HTML-structuur van sites wijzigt

## 🤝 Bijdragen

Bugs gevonden? Verbeteringen? Pull requests welkom!

## 📜 Licentie

MIT License - Vrij te gebruiken en aan te passen

## 👨‍💻 Auteur

Gemaakt met ❤️ en nostalgie naar echte Teletekst
