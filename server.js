// server.js - Start met: node server.js
// Zorg dat je eerst hebt: npm install axios cheerio cors express

const express = require('express');
const axios = require('axios');
const cheerio = require('cheerio');
const cors = require('cors');

const app = express();
app.use(cors());

const headers = {
  'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
};

// Cache om niet elke keer opnieuw te scrapen
let cache = {
  data: null,
  time: 0
};

const CACHE_TIME = 5 * 60 * 1000; // 5 minuten

async function scrapeNU() {
  try {
    const { data } = await axios.get('https://www.nu.nl', { headers });
    const $ = cheerio.load(data);
    const headlines = [];

    $('a[data-testid="article-link"]').slice(0, 10).each((i, el) => {
      const title = $(el).find('h3, h2, span').first().text().trim();
      const link = $(el).attr('href');
      if (title && link) {
        headlines.push({
          title: title.substring(0, 100),
          link: link.startsWith('http') ? link : 'https://nu.nl' + link,
          source: 'NU',
          pubDate: new Date(Date.now() - i * 5 * 60 * 1000)
        });
      }
    });

    return headlines;
  } catch (error) {
    console.error('NU.nl scrape error:', error.message);
    return [];
  }
}

async function scrapeNOS() {
  try {
    const { data } = await axios.get('https://nos.nl', { headers });
    const $ = cheerio.load(data);
    const headlines = [];

    $('a[href*="/artikel/"]').slice(0, 10).each((i, el) => {
      const $item = $(el);
      const title = $item.find('h3, h2, span').text().trim() || $item.text().trim();
      const link = $item.attr('href');
      
      if (title && link && title.length > 5) {
        headlines.push({
          title: title.substring(0, 100),
          link: link.startsWith('http') ? link : 'https://nos.nl' + link,
          source: 'NOS',
          pubDate: new Date(Date.now() - i * 5 * 60 * 1000)
        });
      }
    });

    return headlines;
  } catch (error) {
    console.error('NOS.nl scrape error:', error.message);
    return [];
  }
}

async function scrapeRTL() {
  try {
    const { data } = await axios.get('https://www.rtlnieuws.nl', { headers });
    const $ = cheerio.load(data);
    const headlines = [];

    $('a[href*="/artikel/"]').slice(0, 10).each((i, el) => {
      const $item = $(el);
      const title = $item.find('h3, h2, span').text().trim() || $item.text().trim();
      const link = $item.attr('href');
      
      if (title && link && title.length > 5) {
        headlines.push({
          title: title.substring(0, 100),
          link: link.startsWith('http') ? link : 'https://rtlnieuws.nl' + link,
          source: 'RTL',
          pubDate: new Date(Date.now() - i * 5 * 60 * 1000)
        });
      }
    });

    return headlines;
  } catch (error) {
    console.error('RTL scrape error:', error.message);
    return [];
  }
}

app.get('/api/news', async (req, res) => {
  // Check cache
  if (cache.data && Date.now() - cache.time < CACHE_TIME) {
    return res.json(cache.data);
  }

  try {
    console.log('Scraping news...');
    
    const [nu, nos, rtl] = await Promise.all([
      scrapeNU(),
      scrapeNOS(),
      scrapeRTL()
    ]);

    const allNews = [...nu, ...nos, ...rtl]
      .sort((a, b) => b.pubDate - a.pubDate)
      .slice(0, 30);

    // Cache result
    cache.data = allNews;
    cache.time = Date.now();

    res.json(allNews);
    console.log(`Fetched ${allNews.length} articles`);
  } catch (error) {
    console.error('Scrape error:', error);
    res.status(500).json({ error: error.message });
  }
});

const PORT = 3000;
app.listen(PORT, () => {
  console.log(`📺 Teletext scraper running on http://localhost:${PORT}`);
  console.log('Endpoint: GET http://localhost:3000/api/news');
});
