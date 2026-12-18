# India Climate Hazard Atlas (2000–2026)

[**🗺️ Open the interactive dashboard →**](https://binaywwb.github.io/india-climate-hazards/)

Which climate hazards have been recorded in your district? When did they occur, and how long did they last? The India Climate Hazard Atlas brings together an interactive district map, a year-by-year timeline and an event calendar to explore these questions using [EM-DAT](https://www.emdat.be/).

**Try it out.** Select **Odisha → Puri → Calendar**, then choose **March 2025** and click **22 March**. The event details show the five-day severe weather event reported across Ganjam, Puri and Mayurbhanj.

## 🔎 Features

- **Interactive map** — Select a district on the map or use the state, district, year and hazard filters.
- **Four map views** — Compare event counts, unique event dates, hazard types and years with recorded events.
- **Historical timeline** — Click a year to see the events active during that year.
- **Event calendar** — Select a highlighted day to explore event dates, duration, locations and reported impacts.

## 📊 Data and coverage

The December 2026 extract covers floods, storms, extreme temperatures, droughts, wildfires, wet mass movements and glacial lake outburst floods.

| Coverage | Count |
| --- | ---: |
| Climate-related events recorded in India | 400 |
| Events linked to at least one district | 223 |
| District-linked events with complete start and end dates | 208 |
| Districts with at least one linked event | 532 of 735 |

The map uses a fixed set of district boundaries. Historical names and boundaries have changed, so district matches are provisional. Grey areas indicate missing data for the selected measure. The 2026 record may be incomplete.

**Reading the calendar.** Overlapping events count once per day in the unique dates measure. Dates describe the reported event period, which may differ from the duration in a particular district. Deaths, people affected and economic losses are India-wide figures for each event.

## 🛠️ How it works

Python prepares the event records and district boundaries. The dashboard runs in the browser using HTML, CSS, JavaScript and SVG, with hosting through GitHub Pages. To explore it offline, download the repository and open `index.html` in a browser.

## Sources

- [EM-DAT, the International Disaster Database](https://www.emdat.be/) — Centre for Research on the Epidemiology of Disasters (CRED), UCLouvain. [Data use terms](https://doc.emdat.be/docs/legal/terms-of-use/)
- [India district boundaries (2020)](https://github.com/abhatia08/india_shp_2020) — Abhishek Bhatia

Developed by **[Binay Shankar](https://binayshankar.weebly.com/)**.
