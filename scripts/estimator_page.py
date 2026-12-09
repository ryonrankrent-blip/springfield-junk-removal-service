"""Junk removal cost estimator page.

National ranges only. The page does not publish a Springfield quote.
Imported by build-site.py. Phone, Formspree, and analytics stay in the shared template.
"""

import re
from html import unescape


# Bands copied into the browser config below. Keep the two in sync.
# Angi and HomeAdvisor 2026 junk removal cost guides (same truck table):
# https://www.angi.com/articles/how-much-does-junk-removal-cost.htm
# https://www.homeadvisor.com/cost/cleaning-services/remove-waste/
# LoadUp is used only for its published $10 same-day add-on:
# https://goloadup.com/blog/guides/how-much-junk-removal-cost/


def _words(html):
    text = unescape(re.sub(r"<[^>]+>", " ", html))
    return text.split()


def supporting_html(phone):
    """Honest explainer. Kept in the 400–700 word band the page is built for."""
    return f"""<section id="how-we-estimate">
<div class="wrap">
<h2>How we estimate</h2>
<p>The figures in this tool are published national ranges. They are not a Springfield Junk Removal Service rate card, and the total is a rough estimate, not a quote. <a href="https://www.angi.com/articles/how-much-does-junk-removal-cost.htm">Angi</a> and <a href="https://www.homeadvisor.com/cost/cleaning-services/remove-waste/">HomeAdvisor</a> publish the same 2026 truck table. An eighth of a truck is listed around $75 to $125, a quarter around $125 to $200, a half around $200 to $400, three quarters around $400 to $600, and a full truck around $600 to $800. Minimum here uses $75 to $150, for one bulky item or a few bags. Multiple loads multiply the full-truck band by the number you enter. That step is ours. It is not a second published table.</p>
<p>The same guides price some pieces on their own. A <a href="/mattress-removal-springfield-mo">mattress</a> is about $75 to $150. Major <a href="/appliance-removal-springfield-mo">appliances</a> are about $60 to $250, and refrigerant, often called freon, can push a refrigerator toward the high end. This site does not claim refrigerant recovery. A piano is about $200 to $400. A <a href="/hot-tub-removal-springfield-mo">hot tub</a> is about $200 to $600. Electronics are about $20 to $200. A tire dropped at a recycler is often about $5 to $15. If that item is the whole job, choose Minimum.</p>
<p><a href="/construction-debris-removal-springfield-mo">Construction debris</a> is listed around $100 to $800 per truckload, so heavy material does not add a second fee on top of a full truck. It raises the low end of your band to the midpoint. Stairs are not a separate dollar chart. Angi says hard access adds labor and that a local total can sit about 10 to 20 percent off a national figure. One flight or a longer carry adds 10 percent. Several flights or a long walk adds 20 percent. <a href="https://goloadup.com/blog/guides/how-much-junk-removal-cost/">LoadUp</a> lists a $10 same-day add-on where it offers that day. Checking it here adds $10 and does not hold a truck. We do not promise <a href="/same-day-junk-removal-springfield-mo">same-day</a> service.</p>
<h2>What changes the cost of a real job</h2>
<p>Volume comes first. A quarter load is about a couch and a few boxes. A half load is closer to one room of <a href="/furniture-removal-springfield-mo">furniture</a>. A full load is about a one-car garage of household junk. Weight is next. Books, tile, roofing, and wet drywall cost more to dispose of than empty boxes. Access is the rest: stairs, a gate, and a truck parked down the block. The range stays wide because this page has not seen the pile, and the guides themselves publish ranges. Factors without our prices are on the <a href="/junk-removal-cost-springfield-mo">cost and FAQ</a> page.</p>
<h2>What cannot go on the truck</h2>
<p>There is no line for hazardous waste, asbestos, fuel, ammunition, or medical waste. Paint, chemicals, and propane stay off the truck too. Do not hide those inside a load size. Tell us when you call, and we will say what we will not take.</p>
<h2>Donation, recycling, and a dumpster</h2>
<p>We do not promise donation or recycling, and we do not issue a certificate. If something is still useful, ask the shop before pickup day. Habitat ReStore takes some household goods. It is not our partner, and we do not deliver donations. What they refuse can go on the truck. The city mattress program has its own per-piece fee, which is not this estimate. Landfill, yard-waste, and chemical links are on the <a href="/springfield-junk-disposal-guide">pickup or drop-off</a> page.</p>
<p>You load a dumpster. Junk removal means we carry the items out and haul them the same visit. Angi describes a large share of that labor as about $100 to $300, and do-it-yourself landfill hauling around $50 to $100 per ton. That per-ton figure is a national guide, not the Springfield landfill fee. Self-haul can cost less when you have a vehicle and the time. If the junk is upstairs, call {phone} or send the form. Use the range to plan. The amount you pay is the quote you approve.</p>
<h2>Sources for the ranges</h2>
<ul>
<li><a href="https://www.angi.com/articles/how-much-does-junk-removal-cost.htm">Angi, How Much Does Junk Removal Cost? (2026 data)</a>.</li>
<li><a href="https://www.homeadvisor.com/cost/cleaning-services/remove-waste/">HomeAdvisor, How Much Does Junk Removal Cost?</a>, which shares that cost dataset.</li>
<li><a href="https://goloadup.com/blog/guides/how-much-junk-removal-cost/">LoadUp, Junk Removal Cost (2026)</a>, cited only for the $10 same-day add-on.</li>
</ul>
<p>None of those pages is our price. A quote can fall outside this range.</p>
</div>
</section>
"""


PAGE_SCRIPT = r"""<script>
(function () {
  "use strict";

  /*
   * Pricing assumptions for the junk removal cost estimator.
   * These are published national ranges, not Springfield Junk Removal Service rates.
   * Do not treat the result as a quote.
   *
   * Truck fractions and item bands match the 2026 Angi / HomeAdvisor junk removal
   * cost guides (they publish the same table):
   *   https://www.angi.com/articles/how-much-does-junk-removal-cost.htm
   *   https://www.homeadvisor.com/cost/cleaning-services/remove-waste/
   *   1/8 truck (2–3 cu yd): $75–$125
   *   1/4 truck (3–4.5 cu yd): $125–$200
   *   1/2 truck (4.5–11 cu yd): $200–$400
   *   3/4 truck (11–13 cu yd): $400–$600
   *   Full truck (13–17 cu yd): $600–$800
   *   Single item on that guide: about $60–$150
   *   Mattress: $75–$150
   *   Major appliance: $60–$250 (guides say refrigerant can push this up)
   *   Piano: $200–$400
   *   Hot tub: $200–$600
   *   Electronics: $20–$200
   *   Tire drop-off at a recycler: about $5–$15 each
   *   Construction debris truckload: about $100–$800
   *
   * Minimum here is $75–$150 so it covers the 1/8 band and a single bulky item.
   * Multiple loads multiply the full-truck band. That step is ours, not a published table.
   *
   * Heavy material does NOT add $100–$800 on top of the household band. Those
   * debris figures already describe a truckload. Checking it raises the low end
   * of the chosen band to the midpoint (weight leaves the light-junk side) and
   * keeps the published high end.
   *
   * Stairs: the guides do not publish a per-step fee. Angi says hard access adds
   * labor and that local totals can run about 10% to 20% above or below a
   * national figure. We apply 10% or 20% to the load plus bulky items, not to
   * tire disposal amounts.
   *
   * Same-day: LoadUp lists a $10 add-on where it offers same-day service.
   *   https://goloadup.com/blog/guides/how-much-junk-removal-cost/
   * Checking the box adds $10. It does not reserve a truck, and same-day
   * service is not promised.
   *
   * Totals are rounded to the nearest $5 after each line so the breakdown adds up.
   */
  var ESTIMATOR_CONFIG = {
    loads: {
      minimum: { low: 75, high: 150, label: "Minimum (about 1/8 load)" },
      quarter: { low: 125, high: 200, label: "1/4 load" },
      half: { low: 200, high: 400, label: "1/2 load" },
      threeQuarter: { low: 400, high: 600, label: "3/4 load" },
      full: { low: 600, high: 800, label: "Full load" },
      multiple: { low: 600, high: 800, label: "Full load" }
    },
    addons: [
      { id: "mattress-count", label: "Mattress", low: 75, high: 150, max: 10, labor: true },
      { id: "appliance-count", label: "Refrigerator or appliance", low: 60, high: 250, max: 10, labor: true },
      { id: "tv-count", label: "TV or electronics", low: 20, high: 200, max: 10, labor: true },
      { id: "tire-count", label: "Tire", low: 5, high: 15, max: 20, labor: false }
    ],
    toggles: [
      { id: "hot-tub", label: "Hot tub", low: 200, high: 600, labor: true },
      { id: "piano", label: "Piano", low: 200, high: 400, labor: true }
    ],
    access: {
      ground: { pct: 0, label: "Ground floor, short carry" },
      one: { pct: 0.1, label: "One flight or a longer carry (10%)" },
      long: { pct: 0.2, label: "Several flights or a long carry (20%)" }
    },
    sameDayAmount: 10
  };

  var lastResult = null;
  var lastAutoText = "";

  function round5(n) {
    return Math.round(n / 5) * 5;
  }

  function money(n) {
    return "$" + round5(n).toLocaleString("en-US");
  }

  function rangeText(low, high) {
    return money(low) + "\u2013" + money(high);
  }

  function checkedValue(name) {
    var el = document.querySelector("#estimator input[name='" + name + "']:checked");
    return el ? el.value : "";
  }

  function qty(id, max) {
    var el = document.getElementById(id);
    if (!el) return 0;
    var n = parseInt(el.value, 10);
    if (!isFinite(n) || n < 0) n = 0;
    if (n > max) n = max;
    return n;
  }

  function readState() {
    var load = checkedValue("load") || "minimum";
    var count = qty("load-count", 6);
    if (count < 2) count = 2;
    return {
      load: load,
      count: count,
      debris: document.getElementById("debris").checked,
      hottub: document.getElementById("hot-tub").checked,
      piano: document.getElementById("piano").checked,
      access: checkedValue("access") || "ground",
      sameDay: document.getElementById("same-day").checked
    };
  }

  function calculate(state) {
    var cfg = ESTIMATOR_CONFIG;
    var band = cfg.loads[state.load] || cfg.loads.minimum;
    var count = state.load === "multiple" ? state.count : 1;
    var low = band.low;
    var high = band.high;
    if (state.debris) low = (low + high) / 2;
    low = round5(low * count);
    high = round5(high * count);

    var loadLabel = band.label;
    if (count > 1) loadLabel += " \u00d7 " + count;
    if (state.debris) loadLabel += ", heavy material";

    var lines = [{ label: loadLabel, low: low, high: high }];
    var laborLow = low;
    var laborHigh = high;

    cfg.addons.forEach(function (item) {
      var n = qty(item.id, item.max);
      if (!n) return;
      var itemLow = round5(item.low * n);
      var itemHigh = round5(item.high * n);
      var label = item.label + (n > 1 ? " \u00d7 " + n : "");
      lines.push({ label: label, low: itemLow, high: itemHigh });
      if (item.labor) {
        laborLow += itemLow;
        laborHigh += itemHigh;
      }
    });

    cfg.toggles.forEach(function (item) {
      var on = item.id === "hot-tub" ? state.hottub : state.piano;
      if (!on) return;
      lines.push({ label: item.label, low: item.low, high: item.high });
      if (item.labor) {
        laborLow += item.low;
        laborHigh += item.high;
      }
    });

    var access = cfg.access[state.access] || cfg.access.ground;
    if (access.pct) {
      lines.push({
        label: access.label,
        low: round5(laborLow * access.pct),
        high: round5(laborHigh * access.pct)
      });
    }

    if (state.sameDay) {
      lines.push({
        label: "Same-day request ($10 published add-on)",
        low: cfg.sameDayAmount,
        high: cfg.sameDayAmount
      });
    }

    var totalLow = 0;
    var totalHigh = 0;
    lines.forEach(function (line) {
      totalLow += line.low;
      totalHigh += line.high;
    });
    if (totalHigh < totalLow) totalHigh = totalLow;

    return { low: totalLow, high: totalHigh, lines: lines, state: state };
  }

  function summaryText(result) {
    var parts = ["Cost estimator (rough national range, not a quote)."];
    result.lines.forEach(function (line) {
      parts.push(line.label + ": " + rangeText(line.low, line.high) + ".");
    });
    parts.push("Rough total: " + rangeText(result.low, result.high) + ".");
    parts.push("Please quote the actual load. This is not a booking.");
    return parts.join(" ");
  }

  function renderEstimate() {
    var state = readState();
    var result = calculate(state);
    lastResult = result;

    document.querySelectorAll("#estimator .load-option").forEach(function (label) {
      var input = label.querySelector("input");
      label.classList.toggle("is-selected", !!(input && input.checked));
    });
    document.getElementById("load-count-wrap").hidden = state.load !== "multiple";

    document.getElementById("estimate-range").textContent = rangeText(result.low, result.high);
    document.getElementById("estimate-plain").textContent =
      "About " + money(result.low) + " to " + money(result.high) + ".";

    var list = document.getElementById("estimate-breakdown");
    list.replaceChildren();
    result.lines.forEach(function (line) {
      var li = document.createElement("li");
      li.textContent = line.label + ": " + rangeText(line.low, line.high);
      list.appendChild(li);
    });

    var caution = document.getElementById("estimate-caution");
    var cautionText = "Weight, parking, stairs we cannot see, and local disposal fees can move a real quote outside this range.";
    if (state.debris) {
      cautionText = "Heavy material uses the upper half of the same published truck band. It does not add a second debris fee. " + cautionText;
    }
    caution.textContent = cautionText;

    var overlap = document.getElementById("estimate-overlap");
    var showOverlap = (state.hottub || state.piano) && state.load !== "minimum";
    overlap.hidden = !showOverlap;
    if (showOverlap) {
      overlap.textContent = "A hot tub or piano is often the whole job. If that is most of what you have, choose Minimum so this does not add a truck of other junk on top of the item.";
    }

    var quoteForm = document.querySelector("#quote form");
    if (quoteForm) {
      var hidden = quoteForm.querySelector("input[name='estimator_summary']");
      if (!hidden) {
        hidden = document.createElement("input");
        hidden.type = "hidden";
        hidden.name = "estimator_summary";
        quoteForm.appendChild(hidden);
      }
      hidden.value = summaryText(result);
    }
  }

  function clampField(event) {
    var el = event.target;
    if (!el || el.type !== "number") return;
    if (el.value === "") return;
    var max = parseInt(el.getAttribute("max") || "99", 10);
    var min = parseInt(el.getAttribute("min") || "0", 10);
    var n = parseInt(el.value, 10);
    if (!isFinite(n)) return;
    if (n > max) el.value = String(max);
    if (n < min) el.value = String(min);
  }

  var form = document.getElementById("estimator");
  form.addEventListener("submit", function (event) {
    event.preventDefault();
    renderEstimate();
    var result = document.getElementById("estimate-result");
    if (result) result.focus();
  });
  form.addEventListener("input", function (event) {
    clampField(event);
    renderEstimate();
  });
  form.addEventListener("change", renderEstimate);

  var useLink = document.getElementById("use-estimate");
  useLink.addEventListener("click", function () {
    renderEstimate();
    var quoteForm = document.querySelector("#quote form");
    if (!quoteForm || !lastResult) return;
    var box = quoteForm.querySelector("textarea[name='message']");
    if (!box) return;
    var text = summaryText(lastResult);
    var current = box.value || "";
    if (current === "" || box.getAttribute("data-estimator-filled") === "1") {
      box.value = text;
    } else if (current.indexOf("Cost estimator (rough national range") === -1) {
      box.value = text + "\n\n" + current;
    }
    lastAutoText = box.value;
    box.setAttribute("data-estimator-filled", "1");
  });

  var messageBox = document.querySelector("#quote textarea[name='message']");
  if (messageBox) {
    messageBox.addEventListener("input", function () {
      if (messageBox.value !== lastAutoText) {
        messageBox.removeAttribute("data-estimator-filled");
      }
    });
  }

  renderEstimate();
})();
</script>
"""


def estimator_body():
    return """<section>
<div class="wrap">
<h2>Build a rough range</h2>
<p>Choose how much of a truck the pile will fill, then add items that often cost extra. The result updates as you go. It is a planning range from national cost guides, not a quote for your address.</p>
<form id="estimator" action="#estimate-result" autocomplete="off">
<fieldset>
<legend>How much of a truck will this fill?</legend>
<div class="load-grid">
<label class="load-option">
<input type="radio" name="load" value="minimum" checked>
<span class="load-copy">
<span class="truck" aria-hidden="true"><span class="fill-12"></span></span>
<span class="load-name">Minimum</span>
<span class="hint">One bulky item or a few bags. About an eighth of a truck.</span>
</span>
</label>
<label class="load-option">
<input type="radio" name="load" value="quarter">
<span class="load-copy">
<span class="truck" aria-hidden="true"><span class="fill-25"></span></span>
<span class="load-name">1/4 load</span>
<span class="hint">About a couch and a few boxes.</span>
</span>
</label>
<label class="load-option">
<input type="radio" name="load" value="half">
<span class="load-copy">
<span class="truck" aria-hidden="true"><span class="fill-50"></span></span>
<span class="load-name">1/2 load</span>
<span class="hint">About one room of furniture.</span>
</span>
</label>
<label class="load-option">
<input type="radio" name="load" value="threeQuarter">
<span class="load-copy">
<span class="truck" aria-hidden="true"><span class="fill-75"></span></span>
<span class="load-name">3/4 load</span>
<span class="hint">A packed room, plus boxes and bags.</span>
</span>
</label>
<label class="load-option">
<input type="radio" name="load" value="full">
<span class="load-copy">
<span class="truck" aria-hidden="true"><span class="fill-100"></span></span>
<span class="load-name">Full load</span>
<span class="hint">About a one-car garage of household junk.</span>
</span>
</label>
<label class="load-option">
<input type="radio" name="load" value="multiple">
<span class="load-copy">
<span class="truck" aria-hidden="true"><span class="fill-100"></span></span>
<span class="load-name">Multiple loads</span>
<span class="hint">More than one full truck. Enter how many.</span>
</span>
</label>
</div>
<div id="load-count-wrap" hidden>
<label for="load-count">Number of full loads</label>
<input id="load-count" name="loadCount" type="number" min="2" max="6" step="1" value="2" inputmode="numeric" autocomplete="off">
<span class="hint">Each load uses the full-truck band, about 13 to 17 cubic yards.</span>
</div>
</fieldset>
<fieldset>
<legend>Items that often change the range</legend>
<p class="hint">Optional. Leave a box at zero if the truck fraction already describes that junk.</p>
<div class="addon-grid">
<label class="addon-card" for="mattress-count">Mattress
<span class="hint">Often about $75 to $150 each in the national guides.</span>
<input id="mattress-count" name="mattressCount" type="number" min="0" max="10" step="1" value="0" inputmode="numeric" autocomplete="off">
</label>
<label class="addon-card" for="appliance-count">Refrigerator or appliance
<span class="hint">Often about $60 to $250. Refrigerant, often called freon, is why the high end is higher. We do not claim refrigerant recovery.</span>
<input id="appliance-count" name="applianceCount" type="number" min="0" max="10" step="1" value="0" inputmode="numeric" autocomplete="off">
</label>
<label class="addon-card" for="tv-count">TVs or electronics
<span class="hint">Often about $20 to $200 each. We do not wipe data.</span>
<input id="tv-count" name="tvCount" type="number" min="0" max="10" step="1" value="0" inputmode="numeric" autocomplete="off">
</label>
<label class="addon-card" for="tire-count">Tires
<span class="hint">Recycler drop-off is often about $5 to $15 a tire. A tires-only job can have a higher trip minimum.</span>
<input id="tire-count" name="tireCount" type="number" min="0" max="20" step="1" value="0" inputmode="numeric" autocomplete="off">
</label>
</div>
<div class="check-grid">
<label class="check-line"><input id="hot-tub" name="hotTub" type="checkbox"> <span>Hot tub <span class="hint">Often about $200 to $600, and often the whole job.</span></span></label>
<label class="check-line"><input id="piano" name="piano" type="checkbox"> <span>Piano <span class="hint">Often about $200 to $400 for an upright. A grand can cost more than this band.</span></span></label>
<label class="check-line"><input id="debris" name="debris" type="checkbox"> <span>Construction debris or heavy material <span class="hint">Raises the low end of the truck band. Does not add a second truck fee.</span></span></label>
</div>
</fieldset>
<fieldset>
<legend>Stairs and carry distance</legend>
<div class="check-grid">
<label class="check-line"><input type="radio" name="access" value="ground" checked> <span>Ground floor, short carry <span class="hint">The truck can park close to the pile.</span></span></label>
<label class="check-line"><input type="radio" name="access" value="one"> <span>One flight or a longer carry <span class="hint">Adds 10% for the extra labor. One flight of stairs, or a walk across the yard.</span></span></label>
<label class="check-line"><input type="radio" name="access" value="long"> <span>Several flights or a long carry <span class="hint">Adds 20%. A basement, an attic, or a long walk from an alley or courtyard.</span></span></label>
</div>
</fieldset>
<fieldset>
<legend>Timing</legend>
<label class="check-line"><input id="same-day" name="sameDay" type="checkbox"> <span>Same-day request <span class="hint">Adds $10, from one national hauler's published add-on. We do not promise same-day service. Call and ask which day is open.</span></span></label>
</fieldset>
<button class="btn estimator-update" type="submit">Update estimate</button>
</form>
</div>
</section>
<section aria-labelledby="result-heading">
<div class="wrap">
<h2 id="result-heading">Your rough range</h2>
<div id="estimate-result" class="panel estimate-panel" aria-live="polite" aria-atomic="true" tabindex="-1">
<p class="kicker">Rough estimate, not a quote</p>
<p class="estimate-range" id="estimate-range">$75–$150</p>
<p class="estimate-disclaimer" id="estimate-disclaimer">This is a rough estimate based on typical national prices, not a quote. Your actual price depends on the job, so <a href="tel:4172425370">call</a> or <a href="#quote">request a free quote</a>.</p>
<p id="estimate-plain">About $75 to $150 for a minimum load.</p>
<p class="kicker" id="breakdown-label">Breakdown</p>
<ul id="estimate-breakdown" aria-labelledby="breakdown-label">
<li>Minimum (about 1/8 load): $75–$150</li>
</ul>
<p id="estimate-overlap" class="note" hidden></p>
<p class="hint" id="estimate-caution">Weight, parking, stairs we cannot see, and local disposal fees can move a real quote outside this range.</p>
<noscript><p>JavaScript is off, so the inputs above will not update this figure. The amount shown is only the minimum-load band. You can still call or send the quote form.</p></noscript>
</div>
<!-- DISPLAY AD SLOT: estimator-below-result.
     Empty on purpose. No ad network script. This template does not render.
     A future display unit can replace this comment. Do not add a third-party tag here. -->
<template id="ad-slot-estimator" data-ad-placement="estimator-below-result"></template>
<div class="cta">
<a class="btn" href="tel:4172425370">Call (417) 242-5370</a>
<a class="btn dark" id="use-estimate" href="#quote">Use this estimate in the quote form</a>
</div>
<p class="hint"><a href="#how-we-estimate">How we estimate</a> this range, what we cannot haul, and how a dumpster compares.</p>
</div>
</section>
"""


def web_application_ld():
    return {
        "@context": "https://schema.org",
        "@type": "WebApplication",
        "name": "Junk Removal Cost Estimator",
        "url": "https://springfieldjunkremovalservice.com/junk-removal-cost-estimator",
        "applicationCategory": "BusinessApplication",
        "operatingSystem": "Web",
        "browserRequirements": "Requires JavaScript to update the range. The quote form works without it.",
        "isAccessibleForFree": True,
        "description": (
            "Free junk removal cost estimator for Springfield, MO. "
            "It turns published national ranges into a low-to-high estimate. "
            "The result is not a quote."
        ),
        "provider": {"@id": "https://springfieldjunkremovalservice.com/#business"},
        "offers": {
            "@type": "Offer",
            "name": "Free estimate",
            "description": "The calculator is free to use. The result is a rough national range, not a quote.",
            "url": "https://springfieldjunkremovalservice.com/junk-removal-cost-estimator",
        },
    }


def estimator_page(phone):
    article = supporting_html(phone)
    count = len(_words(article))
    if not 400 <= count <= 700:
        raise SystemExit(f"estimator supporting copy is {count} words; expected 400-700")
    page = {
        "file": "junk-removal-cost-estimator.html",
        "href": "/junk-removal-cost-estimator",
        "lastmod": "2026-12-09",
        "parents": [("/junk-removal-cost-springfield-mo", "Cost & FAQ")],
        "crumb": "Cost estimator",
        "title": "Junk Removal Cost Calculator | Springfield MO",
        "description": (
            "Free junk removal cost calculator for Springfield, MO. "
            "See a low-to-high national range by truck load. Rough estimate, not a quote. "
            "Call (417) 242-5370."
        ),
        "h1": "Junk Removal Cost Estimator for Springfield, MO",
        "lede": (
            "Estimate junk removal cost in Springfield, MO before you call. "
            "Pick a truck fraction and any heavy items. The low-to-high range uses published national guides. "
            f"It is a rough estimate, not a quote. Call {phone} for a price on your pile."
        ),
        "service": "Other",
        "service_name": "Junk Removal Cost Estimator",
        "quote_heading": "Get a quote for this load",
        "quote_copy": (
            "<p>The range above is not a price for your address. Tell us the town, the items, and the access. "
            "We will quote the job. Sending the form does not book it.</p>"
        ),
        "quote_before_related": True,
        "extra_ld": [web_application_ld()],
        "page_script": PAGE_SCRIPT,
        "faqs": [
            (
                "Is this junk removal cost estimator a quote for Springfield, MO?",
                "No. It adds published national ranges for the truck fraction and the items you check. It cannot see the pile, the weight, the parking, or the local disposal fee. Call (417) 242-5370 or send the form for a quote. The job is booked when you approve that quote.",
            ),
            (
                "How much does a quarter load of junk removal cost?",
                "National guides put a quarter of a truck, about 3 to 4.5 cubic yards, around $125 to $200. On this page that is the starting band before stairs or extra items. A couch and a few boxes is a fair picture of a quarter load. Your quote can differ.",
            ),
            (
                "Why is the junk removal estimate a range instead of one number?",
                "The guides publish ranges. A half load is listed around $200 to $400 before anything else. Mattresses, appliances, pianos, and hot tubs have their own wide bands. A single number would pretend we had already seen the job.",
            ),
            (
                "Does the junk removal cost estimator include Springfield landfill fees?",
                'No. The guides describe national patterns. They are not the City of Springfield fee schedule. Noble Hill and the Yardwaste Recycling Center publish their own rules. Those city charges are not this estimate. See the <a href="/springfield-junk-disposal-guide">pickup or drop-off page</a>.',
            ),
            (
                "What if I only have a mattress, a piano, or a hot tub?",
                "Choose Minimum, then check that item. Minimum is the small-load band, about $75 to $150, and the item range is added on top. A full truck plus a piano counts both, which fits only when you also have a truckload of other junk.",
            ),
        ],
        "body": estimator_body(),
        "after_quote": article,
    }
    blob = page["body"] + page["after_quote"] + page["page_script"]
    if '"price"' in blob or '"priceCurrency"' in blob:
        raise SystemExit("estimator page must not emit a quoted price key")
    return page
