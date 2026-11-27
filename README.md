# Kickoff Tickets

A concept ticket-ordering web app for **Moses Mabhida Stadium, Durban**. Pick an event, choose your block on the real seat map, pick exact seats, pay (demo), and get tickets that are saved in your browser, with a balloons-and-confetti celebration. This is a student side project and is **not** affiliated with the stadium. No real payments, tickets or QR codes.

## Features

- Event list with real upcoming fixtures, plus made-up sample events as a backup
- Interactive seat map (SVG) with numbered blocks, tier filter and sold-out blocks
- Seat-by-seat picking (row and seat), with a locator mini-map showing where your seat is
- 3D view from your chosen seat (Three.js), with a day/night toggle
- VIP clubs and suites (suites are "price on request", clubs are bookable)
- Mock checkout with parking option, then ticket cards with demo QR codes
- **My tickets**: purchases saved in the browser (`localStorage`), survive reloads
- Purchase celebration (balloons and confetti), skipped if the device prefers reduced motion
- Works on phone widths, light and dark theme

## Run it

It is one static file. Open `index.html` in a browser, or host the repo on GitHub Pages (Settings → Pages → deploy from `main`, root). The 3D view loads Three.js r128 from cdnjs, so it needs internet.

## Project layout

| Path | What it is |
| --- | --- |
| `index.html` | The whole app (HTML, CSS, JS, embedded seat-map SVG and data) |
| `data/venue.json` | Venue data: stands, tiers, prices, VIP units, parking |
| `data/events.json` | Reference copy of the real fixtures and sample events |
| `assets/StadiumMap.original.svg` | The seat-map SVG as supplied, unmodified |
| `tools/preprocess.py` | Script used to number the map blocks, with its `frames.json` input (paths may need adjusting; the app does not need it to run) |

## Events: real and backup

Fixtures were checked on **27 Nov 2026** from [mmstadium.com](https://www.mmstadium.com/events/) and the [Sowetan](https://www.sowetan.co.za/entertainment/2026-11-27-between-meetings-football-friday-moses-mabhida-to-host-carling-knockout-final/):

| Event | Date |
| --- | --- |
| AmaZulu FC vs Milford FC | Sat 28 Nov 2026, 15:30 |
| Carling Knockout Final: Kaizer Chiefs vs Orlando Pirates | Sat 12 Dec 2026, 15:30 |

Gate times were not published, so tickets omit them.

**It is a snapshot, not a live feed.** The page itself has no live API. To update, edit `REAL_EVENTS` in `index.html` (and `data/events.json`). Each event has `id`, `kind`, `title`, `date` (display text), `iso` (`YYYY-MM-DD`, used to hide past events), `gates` and `mult` (price multiplier).

**Backup events:** when every real fixture is in the past, the app automatically shows `SAMPLE_EVENTS` (made-up matches and a concert) so the demo still works. A note on the page says so.

A real version would fetch fixtures from the stadium or a ticketing partner through a small backend that you control (browsers usually block calling those sites directly).

## Known limits

- Block, row and seat numbering is a concept; the official format is not confirmed.
- Prices and "sold out" blocks are generated for the demo.
- The 3D scene is stylised, not an exact model of the stadium.
- Saved tickets live only in one browser; there is no account or server.

## Ideas for next

Parking and shuttle booking, group split payment, accessible seating, gate and queue guide, food pre-order, local payments (instant EFT, vouchers), seat-hold timer.

## Credits

Built by Snethemba Asande Mthembu (UKZN) with Claude. Three.js (MIT). Venue data and seat-map SVG supplied by the author.
