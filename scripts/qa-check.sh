#!/usr/bin/env bash
# Springfield Junk Removal Service — local QA for the lean business site
set -uo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

PASS=0
FAIL=0

ok()  { echo "  OK: $1"; PASS=$((PASS + 1)); }
bad() { echo "  FAIL: $1"; FAIL=$((FAIL + 1)); }

echo "=== Springfield Junk Removal QA ==="

EXPECTED_HTML=(
  index.html
  residential-junk-removal-springfield-mo.html
  cleanouts-springfield-mo.html
  apartment-cleanout-springfield-mo.html
  estate-cleanout-springfield-mo.html
  house-cleanout-springfield-mo.html
  garage-cleanout-springfield-mo.html
  commercial-junk-removal-springfield-mo.html
  construction-debris-removal-springfield-mo.html
  yard-waste-removal-springfield-mo.html
  shed-removal-springfield-mo.html
  junk-removal-service-areas-springfield-mo.html
  junk-removal-battlefield-mo.html
  junk-removal-nixa-mo.html
  junk-removal-ozark-mo.html
  junk-removal-republic-mo.html
  junk-removal-willard-mo.html
  junk-removal-cost-springfield-mo.html
  junk-removal-cost-estimator.html
  springfield-junk-disposal-guide.html
  contact.html
  junk-removal-services-springfield-mo.html
  same-day-junk-removal-springfield-mo.html
  furniture-removal-springfield-mo.html
  mattress-removal-springfield-mo.html
  appliance-removal-springfield-mo.html
  trash-removal-springfield-mo.html
  eviction-cleanout-springfield-mo.html
  hoarder-cleanout-springfield-mo.html
  hot-tub-removal-springfield-mo.html
  storage-unit-cleanout-springfield-mo.html
  basement-cleanout-springfield-mo.html
  attic-cleanout-springfield-mo.html
  office-cleanout-springfield-mo.html
  404.html
)

echo
echo "--- Page inventory ---"
HTML_COUNT=$(ls -1 *.html 2>/dev/null | wc -l | tr -d ' ')
if [ "$HTML_COUNT" -eq 35 ]; then ok "35 HTML pages"; else bad "Expected 35 HTML pages, found $HTML_COUNT"; fi
for f in "${EXPECTED_HTML[@]}"; do
  if [ -f "$f" ]; then ok "present $f"; else bad "missing $f"; fi
done

echo
echo "--- Sitemap, robots, llms, redirects ---"
SITEMAP_COUNT=$(grep -c '<loc>' sitemap.xml || true)
if [ "$SITEMAP_COUNT" -eq 34 ]; then ok "sitemap has 34 URLs"; else bad "sitemap has $SITEMAP_COUNT URLs"; fi
if grep -q '404.html' sitemap.xml; then bad "sitemap includes 404"; else ok "sitemap omits 404"; fi
if grep -q 'Allow: /' robots.txt && grep -q 'sitemap.xml' robots.txt; then
  ok "robots.txt allows crawling and lists the sitemap"
else
  bad "robots.txt missing Allow or sitemap"
fi
for bot in Googlebot Bingbot GPTBot OAI-SearchBot ClaudeBot Claude-SearchBot PerplexityBot Google-Extended; do
  if grep -A1 "User-agent: ${bot}$" robots.txt | grep -q 'Allow: /'; then
    ok "robots allows $bot"
  else
    bad "robots missing Allow for $bot"
  fi
done
if grep -c '<lastmod>' sitemap.xml | grep -qx "$SITEMAP_COUNT" && grep -q '<lastmod>2026-12-17</lastmod>' sitemap.xml && ! grep -q '<lastmod>2026-11-22</lastmod>' sitemap.xml && ! grep -q '<lastmod>2026-11-23</lastmod>' sitemap.xml && ! grep -q '<lastmod>2026-12-09</lastmod>' sitemap.xml; then
  ok "sitemap lastmod on every URL"
else
  bad "sitemap lastmod missing or not current"
fi
if [ -f llms.txt ] && grep -q 'Springfield Junk Removal Service' llms.txt; then
  ok "llms.txt present"
else
  bad "llms.txt missing"
fi
if grep -q ' 301' _redirects; then ok "_redirects has 301s"; else bad "_redirects missing 301"; fi
if grep -q '^/junk-removal-springfield-mo / 301$' _redirects && grep -q '^/junk-removal-springfield-mo.html / 301$' _redirects && grep -q '^/junk-removal-springfield-mo/ / 301$' _redirects && ! grep -q 'https://springfieldjunkremovalservice.com/junk-removal-springfield-mo<' sitemap.xml && [ ! -f junk-removal-springfield-mo.html ]; then
  ok "junk-removal-springfield-mo 301s to / and is not a page"
else
  bad "junk-removal-springfield-mo should 301 to /"
fi
if grep -q '/junk-removal-springfield-mo' llms.txt && ! grep -q 'redirects here' llms.txt; then
  bad "llms.txt still lists junk-removal-springfield-mo as a page"
else
  ok "llms.txt does not list junk-removal-springfield-mo as a live page"
fi

# Every retired path in _redirects should not still be an HTML file, and the target should exist.
echo
echo "--- Redirect targets ---"
while read -r src dest code; do
  [[ "$src" == \#* || -z "${src:-}" ]] && continue
  [ "$code" = "301" ] || bad "redirect is not 301: $src"
  base="${src#/}"
  base="${base%.html}"
  base="${base%/}"
  if [ -f "${base}.html" ]; then bad "redirect source still exists as HTML: $base.html"; fi
  if [ "$dest" = "/" ]; then
    [ -f index.html ] || bad "redirect target / missing index.html"
  else
    t="${dest#/}"
    [ -f "${t}.html" ] || bad "redirect target missing: $dest"
  fi
done < _redirects
ok "redirect file parsed"

RESTORED=(
  apartment-cleanout-springfield-mo
  estate-cleanout-springfield-mo
  house-cleanout-springfield-mo
  garage-cleanout-springfield-mo
  shed-removal-springfield-mo
  construction-debris-removal-springfield-mo
  junk-removal-battlefield-mo
  junk-removal-nixa-mo
  junk-removal-ozark-mo
  junk-removal-republic-mo
  junk-removal-willard-mo
  junk-removal-services-springfield-mo
  same-day-junk-removal-springfield-mo
  furniture-removal-springfield-mo
  mattress-removal-springfield-mo
  appliance-removal-springfield-mo
  trash-removal-springfield-mo
  eviction-cleanout-springfield-mo
  hoarder-cleanout-springfield-mo
  hot-tub-removal-springfield-mo
  storage-unit-cleanout-springfield-mo
  basement-cleanout-springfield-mo
  attic-cleanout-springfield-mo
  office-cleanout-springfield-mo
)
for slug in "${RESTORED[@]}"; do
  if grep -q "/${slug}" _redirects; then bad "restored URL still redirected: $slug"; else ok "no redirect for $slug"; fi
  if grep -q "https://springfieldjunkremovalservice.com/${slug}" sitemap.xml; then ok "sitemap lists $slug"; else bad "sitemap missing $slug"; fi
  if grep -q "href=\"https://springfieldjunkremovalservice.com/${slug}\"" "${slug}.html"; then
    ok "$slug self canonical"
  else
    bad "$slug canonical is not itself"
  fi
done
echo
echo "--- Per-page technical ---"
TITLES=""
H1S=""
for f in *.html; do
  if [ "$f" = "404.html" ]; then
    grep -q 'noindex' "$f" && ok "404 noindex" || bad "404 missing noindex"
    if grep -q 'rel="canonical"' "$f"; then bad "404 has a canonical"; else ok "404 has no canonical"; fi
    grep -q 'tel:4172425370' "$f" && ok "404 tel" || bad "404 missing tel"
    grep -q 'GTM-GDJF54DV' "$f" && ok "404 GTM" || bad "404 missing GTM"
    h1=$(grep -c '<h1>' "$f" || true)
    if [ "$h1" -eq 1 ]; then ok "404 one H1"; else bad "404 H1 count=$h1"; fi
    continue
  fi
  gtm=$(grep -c 'GTM-GDJF54DV' "$f" || true)
  if [ "$gtm" -ge 2 ]; then ok "$f GTM"; else bad "$f GTM hits=$gtm"; fi
  grep -q 'tel:4172425370' "$f" && ok "$f tel" || bad "$f missing tel"
  grep -q 'rel="canonical"' "$f" && ok "$f canonical" || bad "$f missing canonical"
  grep -q 'favicon.ico' "$f" && ok "$f favicon" || bad "$f missing favicon"
  grep -q 'analytics-events.js' "$f" && ok "$f analytics" || bad "$f missing analytics"
  grep -q '541475893' "$f" && ok "$f GA4 placeholder note" || bad "$f missing GA4 placeholder"
  grep -q 'formspree.io/f/mojzdkvg' "$f" && ok "$f Formspree" || bad "$f missing Formspree"
  grep -q '"@type": "LocalBusiness"' "$f" && ok "$f LocalBusiness" || bad "$f missing LocalBusiness"
  grep -q 'areaServed' "$f" && ok "$f areaServed" || bad "$f missing areaServed"
  grep -q 'Strafford' "$f" && grep -q 'Rogersville' "$f" && ok "$f Strafford and Rogersville" || bad "$f missing Strafford or Rogersville"
  grep -q '"@type": "FAQPage"' "$f" && ok "$f FAQPage" || bad "$f missing FAQPage"
  grep -q 'What do you take for' "$f" && grep -q 'What changes the price for' "$f" && grep -q 'the same day?' "$f" && grep -q 'donate or recycle' "$f" && grep -q 'What can you not take for' "$f" && ok "$f answer FAQs" || bad "$f missing answer FAQs"
  if [ "$f" = "contact.html" ]; then
    if grep -q '"@type": "Service"' "$f"; then bad "$f unexpected Service schema"; else ok "$f no Service schema"; fi
  else
    grep -q '"@type": "Service"' "$f" && ok "$f Service" || bad "$f missing Service"
  fi
  h1=$(grep -c '<h1>' "$f" || true)
  if [ "$h1" -eq 1 ]; then ok "$f one H1"; else bad "$f H1 count=$h1"; fi
  if grep -q 'streetAddress\|PostalAddress\|AggregateRating' "$f"; then bad "$f has forbidden schema"; else ok "$f no address/rating schema"; fi
  title=$(sed -n 's/.*<title>\(.*\)<\/title>.*/\1/p' "$f" | head -1)
  h1text=$(sed -n 's/.*<h1>\(.*\)<\/h1>.*/\1/p' "$f" | head -1)
  TITLES="$TITLES|$title"
  H1S="$H1S|$h1text"
done

# Homepage title leads with the query. H1 stays a readable sentence.
if grep -q '<title>Junk Removal Springfield, MO | Call for a Quote</title>' index.html \
  && grep -q 'Call (417) 242-5370 or request a quote.' index.html \
  && grep -q '<h1>Junk Removal in Springfield, MO</h1>' index.html; then
  ok "homepage title leads with Junk Removal Springfield, MO and asks for a call or quote"
else
  bad "homepage title, meta CTA, or H1 missing"
fi
if grep -q 'id="apartment-garage-cleanout"' cleanouts-springfield-mo.html \
  && grep -q 'Apartment &amp; garage cleanout in Springfield, MO' cleanouts-springfield-mo.html \
  && grep -q 'href="/cleanouts-springfield-mo#apartment-garage-cleanout"' index.html \
  && grep -q '>Apartment &amp; Garage</a>' index.html \
  && grep -q '"name": "Do you do apartment and garage cleanouts in Springfield, MO?"' cleanouts-springfield-mo.html \
  && grep -q '<h3>Do you do apartment and garage cleanouts in Springfield, MO?</h3>' cleanouts-springfield-mo.html \
  && grep -q '"name": "Do you clean out apartments and garages in Springfield?"' index.html \
  && grep -q '<h3>Do you clean out apartments and garages in Springfield?</h3>' index.html; then
  ok "apartment and garage section is linked and has matching FAQ JSON-LD"
else
  bad "apartment and garage section, nav link, or FAQ JSON-LD missing"
fi
if grep -q '<title>Apartment Junk Removal &amp; Cleanout | Springfield, MO</title>' apartment-cleanout-springfield-mo.html \
  && grep -q '<h1>Apartment Junk Removal and Cleanouts in Springfield, MO</h1>' apartment-cleanout-springfield-mo.html \
  && grep -q 'Springfield, MO' apartment-cleanout-springfield-mo.html; then
  ok "apartment title and H1 include junk removal and Springfield"
else
  bad "apartment title or H1 missing junk removal or Springfield"
fi
if grep -q '<title>Commercial Junk Removal in Springfield, MO | Offices &amp; Retail</title>' commercial-junk-removal-springfield-mo.html; then
  ok "commercial title names offices and retail in Springfield"
else
  bad "commercial title missing Springfield offices and retail"
fi
if grep -q '<title>Junk Removal Battlefield MO | Springfield Area</title>' junk-removal-battlefield-mo.html; then
  ok "battlefield title includes Springfield"
else
  bad "battlefield title missing Springfield"
fi
if grep -q '<h1>Junk Pickup in Springfield, MO</h1>' springfield-junk-disposal-guide.html \
  && ! grep -q 'Guide' springfield-junk-disposal-guide.html; then
  ok "pickup page is not titled as a guide"
else
  bad "pickup page still reads as a guide"
fi

python3 - << 'PY'
import html, json, re, collections, pathlib, sys
titles=[]
h1s=[]
bad=False
DOMAIN='https://springfieldjunkremovalservice.com'
OFFER_DESCRIPTION=(
    'Request a free quote by phone or the quote form. This site does not publish a price list. '
    'Volume, weight, material, and access change the price. Sending the form does not book the job. '
    'The job is booked when you approve the quote.'
)
for p in sorted(pathlib.Path('.').glob('*.html')):
    t=p.read_text()
    titles.append(re.search(r'<title>(.*?)</title>', t).group(1))
    h1s.append(re.search(r'<h1>(.*?)</h1>', t).group(1))
    blocks=re.findall(r'<script type="application/ld\+json">\s*(.*?)\s*</script>', t, re.S)
    graphs=[]
    for b in blocks:
        graphs.append(json.loads(b))
    services=[g for g in graphs if g.get('@type')=='Service']
    offers=[g for g in graphs if g.get('@type')=='Offer']
    crumbs=re.search(r'<p class="crumbs">(.*?)</p>', t)
    lists=[g for g in graphs if g.get('@type')=='BreadcrumbList']
    if p.name=='index.html':
        if crumbs or lists:
            print('HOMEPAGE CRUMB', p.name)
            bad=True
    elif not crumbs or len(lists)!=1:
        print('CRUMB MISMATCH', p.name, bool(crumbs), len(lists))
        bad=True
    else:
        parts=crumbs.group(1).split(' / ')
        visible=[html.unescape(re.sub(r'<[^>]+>', '', part)) for part in parts]
        hrefs=[]
        for part in parts:
            link=re.search(r'href="([^"]+)"', part)
            hrefs.append(link.group(1) if link else None)
        elements=lists[0]['itemListElement']
        names=[el.get('name') for el in elements]
        if names!=visible:
            print('CRUMB NAMES', p.name, names, visible)
            bad=True
        canonical=re.search(r'rel="canonical" href="([^"]+)"', t)
        for index, el in enumerate(elements):
            if el.get('position')!=index+1:
                print('CRUMB POSITION', p.name, el)
                bad=True
            href=hrefs[index]
            if href:
                expected=DOMAIN+'/' if href=='/' else DOMAIN+href.split('#',1)[0]
                if el.get('item')!=expected:
                    print('CRUMB URL', p.name, el.get('item'), expected)
                    bad=True
            elif canonical and index==len(elements)-1:
                if el.get('item')!=canonical.group(1):
                    print('CRUMB CANONICAL', p.name, el.get('item'), canonical.group(1))
                    bad=True
            elif p.name!='404.html' or index!=len(elements)-1 or 'item' in el:
                print('CRUMB ITEM', p.name, index, el)
                bad=True
    if p.name in ('contact.html','404.html'):
        if services or any(g.get('@type')=='Offer' or 'offers' in g for g in graphs):
            print('UNEXPECTED OFFER', p.name)
            bad=True
    else:
        if len(services)!=1:
            print('SERVICE COUNT', p.name, len(services))
            bad=True
        else:
            offer=services[0].get('offers')
            if not isinstance(offer, dict) or offer.get('@type')!='Offer':
                print('MISSING OFFER', p.name)
                bad=True
            elif offer.get('name')!='Free quote' or offer.get('description')!=OFFER_DESCRIPTION or offer.get('url')!=DOMAIN+'/contact':
                print('OFFER TEXT', p.name)
                bad=True
            elif any(key in offer for key in ('price','priceCurrency','lowPrice','highPrice')):
                print('OFFER PRICE', p.name)
                bad=True
    if offers:
        print('TOPLEVEL OFFER', p.name)
        bad=True
    if p.name=='junk-removal-service-areas-springfield-mo.html':
        if '<h2>Towns we cover</h2>' not in t:
            print('MISSING TOWNS H2')
            bad=True
        h2=t.find('<h2>Towns we cover</h2>')
        grid=t.find('<div class="wrap grid">', h2)
        h3=t.find('<h3>', h2)
        if not (0<=h2<grid<h3):
            print('TOWNS HEADING ORDER', h2, grid, h3)
            bad=True
for label, vals in (('title', titles), ('h1', h1s)):
    dup=[k for k,v in collections.Counter(vals).items() if v>1]
    if dup:
        print('DUP', label, dup)
        bad=True
if bad:
    sys.exit(1)
print('unique titles and h1s; JSON-LD parses; offers and breadcrumbs match the pages')
PY
if [ $? -eq 0 ]; then ok "unique titles, H1s, valid JSON-LD"; else bad "duplicate titles/H1s or bad JSON-LD"; fi

echo
echo "--- Claim and tracking guardrails ---"
if grep -R 'formspree.io/f/' --include='*.html' -n . | grep -v mojzdkvg | grep -q .; then
  bad "unexpected Formspree id"
else
  ok "Formspree id only mojzdkvg"
fi
if grep -R 'GTM-' --include='*.html' -n . | grep -v 'GTM-GDJF54DV' | grep -q .; then
  bad "unexpected GTM id"
else
  ok "GTM id unchanged"
fi
if grep -R -E -i 'licensed|insured|aggregateRating|5-star|years in business|same-day guarantee' --include='*.html' . | grep -q .; then
  bad "unsupported claim language found"
else
  ok "no license, rating, or guarantee claims"
fi
if grep -R -E -i 'text us|sms' --include='*.html' . | grep -q .; then
  bad "SMS language found"
else
  ok "no SMS"
fi
if grep -q 'GA4_MEASUREMENT_ID_PROPERTY_541475893 = ""' analytics-events.js; then
  ok "GA4 measurement ID left blank (property 541475893 not in repo)"
else
  bad "GA4 placeholder constant missing or filled"
fi
if grep -q 'click_call' analytics-events.js && grep -q 'submit_lead_form' analytics-events.js; then
  ok "tel and form events present"
else
  bad "missing click or form events"
fi

echo
echo "=== Summary: $PASS passed, $FAIL failed ==="
if [ "$FAIL" -gt 0 ]; then exit 1; fi
