# 🌾 FarmHub — all-in-one farm toolkit

Free, open-source tools for small and mid-size farms. Plain HTML and JavaScript: no build step, no server, no accounts. Records are saved in your browser, so they stay on your own computer.

| Tool | File | What it does |
|---|---|---|
| 📈 **Crop Markets** | `market.html` | Monthly USDA prices for corn, soybeans, wheat, cattle and hogs, with trend chart, history table, CSV download, and a log of your local elevator bids with basis |
| 🐄 **Livestock Tracker** | `livestock-tracker.html` | Herd records, weights with average daily gain, health and vaccination log with **withdrawal-period alerts**, breeding records with **automatic due dates**, CSV import and export, backup and restore. **One standalone file you can download and use offline.** |
| 🚜 **Equipment Maintenance** | `equipment.html` | Machines with service intervals (hours, miles or days), service log with parts and labor cost, overdue and due-soon badges, printable record sheet per machine |
| 🧮 **Calculators** | `calculators.html` | Breakeven price, seed bags, fertilizer product rate, grain bin bushels, birth due date, pasture stocking rate, sprayer tank mix, winter hay needs |

### Downloadable templates (`templates/`)
- `livestock-template.csv`: blank herd sheet. You can import it into the tracker.
- `equipment-maintenance-log.csv`: blank maintenance log for Excel or Google Sheets
- `equipment-record-sheet.html`: printable paper record sheet for the shop wall

---

## Put it on GitHub Pages

1. Create a new repository on GitHub and push this folder to it.
2. In the repo, go to **Settings → Pages**, then **Source: Deploy from a branch**, select branch `main` and folder `/ (root)`.
3. Your site will be live at `https://<your-username>.github.io/<repo-name>/`.

## Turn on live market data

The repo ships with **sample placeholder prices** (the page shows a banner saying so). To load real USDA prices:

1. Get a free API key at <https://quickstats.nass.usda.gov/api>.
2. In your repo, go to **Settings → Secrets and variables → Actions → New repository secret**, name it `NASS_API_KEY`, and paste the key.
3. Go to **Actions → Update market data → Run workflow**.

After that, the workflow refreshes `data/market.json` every Monday. To run it on your own computer:

```bash
NASS_API_KEY=your_key python scripts/update_market.py
```

## Run locally

The livestock tracker, equipment log and calculators work by double-clicking the HTML file. The market page loads a JSON file, so serve the folder first:

```bash
python -m http.server 8000
# then open http://localhost:8000
```

## Your data

- Livestock and equipment records are stored in your browser's local storage, on this computer and in this browser only.
- Use **Backup** in each tool to download a `.json` file, and **Restore** to load it on another computer.
- Clearing your browser data erases your records. Back up regularly.

## Project layout

```
index.html                 home page
market.html                crop and livestock market dashboard
livestock-tracker.html     standalone offline livestock tracker
equipment.html             equipment maintenance log
calculators.html           farm calculators
assets/style.css           shared styles
data/market.json           market prices (updated by GitHub Action)
scripts/update_market.py   USDA NASS fetcher
templates/                 CSV and printable templates
.github/workflows/         weekly market-data update
```

## License

MIT. See [LICENSE](LICENSE). Market data from the USDA National Agricultural Statistics Service. Calculator results are estimates, not agronomic, veterinary or financial advice.
