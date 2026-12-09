# Springfield Junk Removal Service

Static business site for junk removal in Springfield, MO. Cloudflare Pages deploys `main`. This repo does not change production deploy settings.

## Protected values

- Phone: `(417) 242-5370` / `tel:4172425370` (existing CallRail number)
- Formspree: `https://formspree.io/f/mojzdkvg`
- GTM: `GTM-GDJF54DV`
- Domain: `https://springfieldjunkremovalservice.com`
- GA4 property `541475893`: measurement ID was not in the repo. `analytics-events.js` leaves `GA4_MEASUREMENT_ID_PROPERTY_541475893` empty on purpose.

## Pages

Thirty-five public URLs, plus `404.html` for unknown paths. Retired URLs 301 in `_redirects`. These paths are real pages and must not be redirected: apartment, estate, house, garage, storage-unit, basement, attic, eviction, and hoarder cleanouts; office cleanout; furniture, mattress, appliance, trash, same-day, and hot tub removal; `/junk-removal-springfield-mo` and `/junk-removal-services-springfield-mo`; shed removal; construction debris; Battlefield, Nixa, Ozark, Republic, and Willard.

- `/` — Junk Removal in Springfield, MO
- `/junk-removal-springfield-mo`
- `/junk-removal-services-springfield-mo`
- `/same-day-junk-removal-springfield-mo`
- `/residential-junk-removal-springfield-mo`
- `/furniture-removal-springfield-mo`
- `/mattress-removal-springfield-mo`
- `/appliance-removal-springfield-mo`
- `/trash-removal-springfield-mo`
- `/cleanouts-springfield-mo`
- `/apartment-cleanout-springfield-mo`
- `/estate-cleanout-springfield-mo`
- `/house-cleanout-springfield-mo`
- `/garage-cleanout-springfield-mo`
- `/storage-unit-cleanout-springfield-mo`
- `/basement-cleanout-springfield-mo`
- `/attic-cleanout-springfield-mo`
- `/eviction-cleanout-springfield-mo`
- `/hoarder-cleanout-springfield-mo`
- `/commercial-junk-removal-springfield-mo`
- `/office-cleanout-springfield-mo`
- `/construction-debris-removal-springfield-mo`
- `/yard-waste-removal-springfield-mo`
- `/shed-removal-springfield-mo`
- `/hot-tub-removal-springfield-mo`
- `/junk-removal-service-areas-springfield-mo`
- `/junk-removal-battlefield-mo`
- `/junk-removal-nixa-mo`
- `/junk-removal-ozark-mo`
- `/junk-removal-republic-mo`
- `/junk-removal-willard-mo`
- `/junk-removal-cost-springfield-mo`
- `/junk-removal-cost-estimator`
- `/springfield-junk-disposal-guide`
- `/contact`

Unknown paths serve `404.html` with HTTP 404. Cloudflare Pages does that when a top-level `404.html` exists. Without that file, Pages serves the homepage with HTTP 200.

## Local QA

```bash
python3 scripts/build-site.py
chmod +x scripts/qa-check.sh scripts/link-check.sh
./scripts/qa-check.sh
./scripts/link-check.sh
python3 scripts/preview-server.py
```

Open `http://127.0.0.1:8080/`.

`scripts/fix-claims.py` and `scripts/create-hubs.py` are retired and exit immediately.
