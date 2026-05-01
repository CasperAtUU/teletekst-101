import streamlit as st
import requests
from bs4 import BeautifulSoup
from datetime import datetime
import time
from functools import lru_cache
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Page config
st.set_page_config(
    page_title="Teletext 101 - Nieuws",
    page_icon="📺",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS for Teletext styling
st.markdown("""
    <style>
        :root {
            --bg: #000000;
            --fg: #ffffff;
            --yellow: #ffff00;
            --cyan: #00ffff;
            --magenta: #ff00ff;
            --green: #00ff00;
        }
        
        body {
            background-color: #000000;
            color: #ffffff;
            font-family: 'Courier New', monospace;
        }
        
        .main {
            background-color: #000000;
            color: #ffffff;
        }
        
        .stMarkdown {
            font-family: 'Courier New', monospace;
        }
        
        /* Scanlines effect */
        .main::before {
            content: '';
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background: repeating-linear-gradient(
                0deg,
                rgba(0,0,0,0.15),
                rgba(0,0,0,0.15) 1px,
                transparent 1px,
                transparent 2px
            );
            pointer-events: none;
            z-index: 1;
        }
        
        .headline {
            border-left: 3px solid #ff00ff;
            padding-left: 12px;
            margin: 6px 0;
            font-size: 14px;
        }
        
        .headline:hover {
            background-color: rgba(255, 255, 0, 0.1);
            border-left-color: #ffff00;
        }
        
        .source-nu {
            color: #ff9900;
            font-weight: bold;
            font-size: 11px;
        }
        
        .source-nos {
            color: #ff6600;
            font-weight: bold;
            font-size: 11px;
        }
        
        .source-rtl {
            color: #ff0066;
            font-weight: bold;
            font-size: 11px;
        }
    </style>
""", unsafe_allow_html=True)

# Cache scraping functions
@lru_cache(maxsize=1)
def get_cached_time():
    return time.time()

def scrape_nu():
    """Scrape NU.nl homepage"""
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        response = requests.get('https://www.nu.nl', headers=headers, timeout=10)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.content, 'html.parser')
        headlines = []
        
        # Find article links
        for link in soup.find_all('a', limit=15):
            title = link.get_text(strip=True)
            url = link.get('href', '')
            
            if title and len(title) > 10 and url and len(title) < 150:
                if not url.startswith('http'):
                    url = 'https://nu.nl' + url
                
                headlines.append({
                    'title': title,
                    'url': url,
                    'source': 'NU',
                    'source_color': '#ff9900'
                })
        
        return headlines[:12]
    except Exception as e:
        logger.error(f"NU.nl scrape error: {e}")
        return []

def scrape_nos():
    """Scrape NOS.nl homepage"""
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        response = requests.get('https://nos.nl', headers=headers, timeout=10)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.content, 'html.parser')
        headlines = []
        
        for link in soup.find_all('a', limit=15):
            title = link.get_text(strip=True)
            url = link.get('href', '')
            
            if title and len(title) > 10 and url and len(title) < 150:
                if not url.startswith('http'):
                    url = 'https://nos.nl' + url
                
                headlines.append({
                    'title': title,
                    'url': url,
                    'source': 'NOS',
                    'source_color': '#ff6600'
                })
        
        return headlines[:12]
    except Exception as e:
        logger.error(f"NOS.nl scrape error: {e}")
        return []

def scrape_rtl():
    """Scrape RTL Nieuws homepage"""
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        response = requests.get('https://www.rtlnieuws.nl', headers=headers, timeout=10)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.content, 'html.parser')
        headlines = []
        
        for link in soup.find_all('a', limit=15):
            title = link.get_text(strip=True)
            url = link.get('href', '')
            
            if title and len(title) > 10 and url and len(title) < 150:
                if not url.startswith('http'):
                    url = 'https://rtlnieuws.nl' + url
                
                headlines.append({
                    'title': title,
                    'url': url,
                    'source': 'RTL',
                    'source_color': '#ff0066'
                })
        
        return headlines[:12]
    except Exception as e:
        logger.error(f"RTL scrape error: {e}")
        return []

@st.cache_data(ttl=300)  # Cache 5 minutes
def fetch_all_news():
    """Fetch news from all sources"""
    with st.spinner('📡 Headlines aan het laden...'):
        nu = scrape_nu()
        nos = scrape_nos()
        rtl = scrape_rtl()
        
        all_headlines = nu + nos + rtl
        
        # Remove duplicates (simple check)
        seen = set()
        unique = []
        for hl in all_headlines:
            title_lower = hl['title'].lower()
            if title_lower not in seen:
                seen.add(title_lower)
                unique.append(hl)
        
        return unique

# Layout
col1, col2 = st.columns([0.3, 0.7])

with col1:
    st.write("")
    st.markdown(
        "<h1 style='color: #ffff00; font-size: 32px; letter-spacing: 2px; font-family: Courier New;'>101</h1>",
        unsafe_allow_html=True
    )

with col2:
    st.write("")
    now = datetime.now()
    date_str = now.strftime("%a %d-%m-%Y")
    time_str = now.strftime("%H:%M:%S")
    st.markdown(
        f"<h3 style='color: #ffff00; text-align: right; font-family: Courier New;'>{date_str} {time_str}</h3>",
        unsafe_allow_html=True
    )

st.markdown("<hr style='border-color: #00ffff;'>", unsafe_allow_html=True)

st.markdown(
    "<h2 style='color: #00ffff; text-align: center; text-transform: uppercase; letter-spacing: 2px; font-family: Courier New;'>TELETEXT NIEUWS</h2>",
    unsafe_allow_html=True
)

# Refresh button
col1, col2, col3 = st.columns(3)
with col2:
    if st.button('🔄 Verversen', use_container_width=True):
        st.cache_data.clear()
        st.rerun()

st.markdown("<hr style='border-color: #00ffff;'>", unsafe_allow_html=True)

# Fetch and display news
headlines = fetch_all_news()

if headlines:
    for i, hl in enumerate(headlines[:30]):
        source_color = hl['source_color']
        st.markdown(
            f"""
            <div class='headline'>
                <a href='{hl['url']}' target='_blank' style='color: white; text-decoration: none;'>
                    {hl['title']}
                    <span style='color: {source_color}; font-size: 10px;'>[{hl['source']}]</span>
                </a>
            </div>
            """,
            unsafe_allow_html=True
        )
else:
    st.error("❌ Geen berichten beschikbaar. Controleer je internetverbinding.")

st.markdown("<hr style='border-color: #00ffff;'>", unsafe_allow_html=True)

# Footer
col1, col2 = st.columns(2)
with col1:
    st.caption("🔄 Auto-refresh: 5 minuten")
with col2:
    st.caption(f"⏰ Bijgewerkt: {datetime.now().strftime('%H:%M:%S')}")
