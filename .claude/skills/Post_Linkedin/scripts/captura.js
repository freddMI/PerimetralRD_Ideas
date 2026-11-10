#!/usr/bin/env node
// Guarda una captura de pantalla completa de una URL en PNG.
// Uso: node captura.js <url> [salida.png]
// Si no se indica salida, se guarda junto al script como captura_<dominio>.png
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');

(async () => {
  let url = process.argv[2];
  if (!url) {
    console.error('Uso: node captura.js <url> [salida.png]');
    process.exit(1);
  }
  if (!/^https?:\/\//.test(url)) url = 'https://' + url;

  const salida = process.argv[3]
    ? path.resolve(process.argv[3])
    : path.join(__dirname, `captura_${new URL(url).hostname.replace(/^www\./, '')}.png`);
  fs.mkdirSync(path.dirname(salida), { recursive: true });

  const browser = await chromium.launch();
  try {
    const page = await browser.newPage({ viewport: { width: 1440, height: 900 } });
    await page.goto(url, { waitUntil: 'networkidle', timeout: 60000 });
    await page.screenshot({ path: salida, fullPage: true });
    console.log(salida);
  } finally {
    await browser.close();
  }
})().catch((e) => {
  console.error(e.message);
  process.exit(1);
});
