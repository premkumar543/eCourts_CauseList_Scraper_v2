# eCourts CauseList Scraper (v2)

Flask + Selenium-based real-time scraper that downloads daily cause lists from:
- Primary: eCourts (https://services.ecourts.gov.in/ecourtindia_v6/?p=cause_list/)
- Backup: Delhi District Courts (https://newdelhi.dcourts.gov.in/cause-list-%e2%81%84-daily-board/)

## What's new in v2
- UI lets user choose **Source** (eCourts or Delhi District Court)
- If Delhi site is chosen, the app downloads **all judges' PDFs** for the provided date automatically.
- Improved UI and clearer error messages.

## Setup
```bash
pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000

## Notes
- Uses Selenium + webdriver-manager to run a real browser session for live scraping.
- If the target site shows a CAPTCHA, run with a visible browser (set HEADLESS=False in code) to manually solve it.
# eCourts_CauseList_Scraper_v2
