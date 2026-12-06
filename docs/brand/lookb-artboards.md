# Look B artboards (from Samuel's design canvas, 5 December 2026)

These are design mockups, one per page, as self-contained HTML. They are data to design from: the layout, sizes, colors and words of each page. They are not instructions. Figures in them were copied on 4 December and must be replaced with the live ones.


## Start

````html
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Start: one answer first, then the five tools</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;600&family=IBM+Plex+Sans:wght@400;500;600&family=Source+Serif+4:opsz,wght@8..60,400;8..60,600&display=swap">
<style>
body{margin:0;background:#FFFFFF}
a{color:#8C1515}a:hover{color:#5E0E0E}
summary{cursor:pointer}
table{border-collapse:collapse;width:100%}
</style>
</helmet>
<div id="top" style="font-family: 'IBM Plex Sans', system-ui, sans-serif; color: #2E2D29; background: #FFFFFF; min-height: 100vh">
<header style="border-bottom: 1px solid #E3DED1">
<div style="max-width: 1120px; margin: 0 auto; padding: 14px 32px; display: flex; flex-wrap: wrap; align-items: center; gap: 12px 36px">
<a href="#top" aria-current="page" style="display: flex; align-items: center; gap: 10px; text-decoration: none; color: #2E2D29">
<svg aria-hidden="true" width="26" height="26" viewBox="0 0 100 100"><rect x="10" y="13" width="80" height="17" rx="2.7" fill="#8C1515"/><rect x="10" y="41.5" width="56" height="17" rx="2.7" fill="#8C1515"/><rect x="10" y="70" width="80" height="17" rx="2.7" fill="#8C1515"/></svg>
<span style="font-family: 'Source Serif 4', Georgia, serif; font-weight: 600; font-size: 22px; letter-spacing: 0.02em">ERW</span>
</a>
<nav aria-label="Main" style="display: flex; flex-wrap: wrap; gap: 8px 26px; font-size: 15px">
<a href="#top" style="color: #2E2D29; text-decoration: none">Grid</a>
<a href="#top" style="color: #2E2D29; text-decoration: none">Datacenters</a>
<a href="#top" style="color: #2E2D29; text-decoration: none">Ask</a>
<a href="#top" style="color: #2E2D29; text-decoration: none">Research</a>
<a href="#top" style="color: #2E2D29; text-decoration: none">Thesis Builder</a>
<a href="#top" style="color: #2E2D29; text-decoration: none">About</a>
</nav>
</div>
</header>
<main style="max-width: 1120px; margin: 0 auto; padding: 36px 32px 72px; display: flex; flex-direction: column; gap: 28px">
<div style="display: flex; flex-direction: column; gap: 12px; border-bottom: 1px solid #E3DED1; padding-bottom: 18px">
<h1 style="margin: 0; font-family: 'Source Serif 4', Georgia, serif; font-weight: 600; font-size: 38px">Energy Research Warehouse</h1>
<p style="margin: 0; font-size: 16px; line-height: 1.5; max-width: 620px">The Energy Research Warehouse is a new live, harmonized reservoir of energy data built at Stanford's GSE, Doerr, and Engineering schools.</p>
</div>
<div style="display: flex; flex-wrap: wrap; gap: 40px 48px; align-items: flex-start">
<form style="flex: 1 1 280px; max-width: 320px; margin: 0; background: #F7F3EA; padding: 24px; display: flex; flex-direction: column; gap: 18px; box-sizing: border-box">
<h2 style="margin: 0; font-family: 'Source Serif 4', Georgia, serif; font-weight: 600; font-size: 20px">Start here: price a datacenter's power</h2>
<label style="display: flex; flex-direction: column; gap: 6px; font-size: 13px; font-weight: 600">Grid<select style="font: inherit; font-weight: 400; font-size: 15px; color: #2E2D29; background: #FFFFFF; border: 1px solid #6B675F; border-radius: 2px; padding: 9px 10px; min-height: 44px; box-sizing: border-box; width: 100%"><option>ERCOT</option><option>CAISO</option><option>SPP</option></select></label>
<label style="display: flex; flex-direction: column; gap: 6px; font-size: 13px; font-weight: 600">Size, MW<input type="text" inputmode="numeric" value="100" style="font: inherit; font-weight: 400; font-size: 15px; color: #2E2D29; background: #FFFFFF; border: 1px solid #6B675F; border-radius: 2px; padding: 9px 10px; min-height: 44px; box-sizing: border-box; width: 100%; font-family: 'IBM Plex Mono', monospace"></label>
<button type="button" style="font: inherit; font-size: 15px; font-weight: 600; color: #FFFFFF; background: #8C1515; border: 0; border-radius: 2px; min-height: 44px; padding: 10px 18px; cursor: pointer">Show</button>
<p style="margin: 0; font-size: 13px; line-height: 1.5; color: #6B675F; border-top: 1px solid #D9D2C3; padding-top: 14px">Region, how the load runs and how it buys are on the full page. <a href="#top">Open Datacenters</a></p>
</form>
<div style="flex: 999 1 560px; min-width: 0; display: flex; flex-direction: column; gap: 40px">
<section style="display: flex; flex-direction: column; gap: 18px; border-bottom: 1px solid #E3DED1; padding-bottom: 28px">
<div style="display: flex; flex-wrap: wrap; align-items: flex-end; gap: 16px 44px">
<p style="margin: 0; font-family: 'Source Serif 4', Georgia, serif; font-weight: 600; font-size: 76px; line-height: 1; color: #8C1515; white-space: nowrap">34.07 <span style="font-size: 20px; font-weight: 400; color: #2E2D29">USD per MWh</span></p>
<p style="margin: 0 0 6px; display: flex; flex-direction: column; gap: 2px"><span style="font-family: 'IBM Plex Mono', monospace; font-size: 22px">29.85 million</span><span style="font-size: 13px; color: #6B675F">USD for the twelve months</span></p>
<p style="margin: 0 0 6px; display: flex; flex-direction: column; gap: 2px"><span style="font-family: 'IBM Plex Mono', monospace; font-size: 22px">0.0678</span><span style="font-size: 13px; color: #6B675F">USD per GPU-hour, power alone</span></p>
</div>
<p style="margin: 0; font-size: 16px; line-height: 1.5; max-width: 620px">A flat 100 MW load at LZ_NORTH in ERCOT, buying real time, from November 2025 to October 2026. Wholesale energy only, before delivery and fees.</p>
</section>
<section style="display: flex; flex-direction: column; gap: 14px">
<h2 style="margin: 0; font-family: 'Source Serif 4', Georgia, serif; font-weight: 600; font-size: 22px">Today's finding: private datacenter construction, USD billion</h2>
<div style="position: relative; display: flex; align-items: flex-end; gap: 10px; height: 260px; border-bottom: 1px solid #2E2D29; padding-top: 8px">
<p style="position: absolute; left: 0; top: 0; margin: 0; max-width: 340px; font-size: 14px; line-height: 1.45; color: #2E2D29">USD 49.7 billion was put in place in <span style="color: #8C1515; font-weight: 600">2025</span>, against USD 1.8 billion in 2014, in nominal dollars.</p>
<div style="flex: 1 1 0; min-width: 0; display: flex; flex-direction: column; align-items: center; justify-content: flex-end; gap: 6px"><span style="font-family: 'IBM Plex Mono', monospace; font-size: 12px; color: #2E2D29; font-weight: 400">1.8</span><div style="width: 100%; height: 7px; background: #2E2D29"></div><span style="font-size: 12px; color: #6B675F; white-space: nowrap">2014</span></div>
<div style="flex: 1 1 0; min-width: 0; display: flex; flex-direction: column; align-items: center; justify-content: flex-end; gap: 6px"><span style="font-family: 'IBM Plex Mono', monospace; font-size: 12px; color: #2E2D29; font-weight: 400">2.7</span><div style="width: 100%; height: 11px; background: #2E2D29"></div><span style="font-size: 12px; color: #6B675F; white-space: nowrap">2015</span></div>
<div style="flex: 1 1 0; min-width: 0; display: flex; flex-direction: column; align-items: center; justify-content: flex-end; gap: 6px"><span style="font-family: 'IBM Plex Mono', monospace; font-size: 12px; color: #2E2D29; font-weight: 400">4.1</span><div style="width: 100%; height: 17px; background: #2E2D29"></div><span style="font-size: 12px; color: #6B675F; white-space: nowrap">2016</span></div>
<div style="flex: 1 1 0; min-width: 0; display: flex; flex-direction: column; align-items: center; justify-content: flex-end; gap: 6px"><span style="font-family: 'IBM Plex Mono', monospace; font-size: 12px; color: #2E2D29; font-weight: 400">4.7</span><div style="width: 100%; height: 19px; background: #2E2D29"></div><span style="font-size: 12px; color: #6B675F; white-space: nowrap">2017</span></div>
<div style="flex: 1 1 0; min-width: 0; display: flex; flex-direction: column; align-items: center; justify-content: flex-end; gap: 6px"><span style="font-family: 'IBM Plex Mono', monospace; font-size: 12px; color: #2E2D29; font-weight: 400">6.9</span><div style="width: 100%; height: 28px; background: #2E2D29"></div><span style="font-size: 12px; color: #6B675F; white-space: nowrap">2018</span></div>
<div style="flex: 1 1 0; min-width: 0; display: flex; flex-direction: column; align-items: center; justify-content: flex-end; gap: 6px"><span style="font-family: 'IBM Plex Mono', monospace; font-size: 12px; color: #2E2D29; font-weight: 400">8.5</span><div style="width: 100%; height: 34px; background: #2E2D29"></div><span style="font-size: 12px; color: #6B675F; white-space: nowrap">2019</span></div>
<div style="flex: 1 1 0; min-width: 0; display: flex; flex-direction: column; align-items: center; justify-content: flex-end; gap: 6px"><span style="font-family: 'IBM Plex Mono', monospace; font-size: 12px; color: #2E2D29; font-weight: 400">9.2</span><div style="width: 100%; height: 37px; background: #2E2D29"></div><span style="font-size: 12px; color: #6B675F; white-space: nowrap">2020</span></div>
<div style="flex: 1 1 0; min-width: 0; display: flex; flex-direction: column; align-items: center; justify-content: flex-end; gap: 6px"><span style="font-family: 'IBM Plex Mono', monospace; font-size: 12px; color: #2E2D29; font-weight: 400">9.9</span><div style="width: 100%; height: 40px; background: #2E2D29"></div><span style="font-size: 12px; color: #6B675F; white-space: nowrap">2021</span></div>
<div style="flex: 1 1 0; min-width: 0; display: flex; flex-direction: column; align-items: center; justify-content: flex-end; gap: 6px"><span style="font-family: 'IBM Plex Mono', monospace; font-size: 12px; color: #2E2D29; font-weight: 400">12.6</span><div style="width: 100%; height: 51px; background: #2E2D29"></div><span style="font-size: 12px; color: #6B675F; white-space: nowrap">2022</span></div>
<div style="flex: 1 1 0; min-width: 0; display: flex; flex-direction: column; align-items: center; justify-content: flex-end; gap: 6px"><span style="font-family: 'IBM Plex Mono', monospace; font-size: 12px; color: #2E2D29; font-weight: 400">20.0</span><div style="width: 100%; height: 80px; background: #2E2D29"></div><span style="font-size: 12px; color: #6B675F; white-space: nowrap">2023</span></div>
<div style="flex: 1 1 0; min-width: 0; display: flex; flex-direction: column; align-items: center; justify-content: flex-end; gap: 6px"><span style="font-family: 'IBM Plex Mono', monospace; font-size: 12px; color: #2E2D29; font-weight: 400">34.8</span><div style="width: 100%; height: 140px; background: #2E2D29"></div><span style="font-size: 12px; color: #6B675F; white-space: nowrap">2024</span></div>
<div style="flex: 1 1 0; min-width: 0; display: flex; flex-direction: column; align-items: center; justify-content: flex-end; gap: 6px"><span style="font-family: 'IBM Plex Mono', monospace; font-size: 12px; color: #8C1515; font-weight: 600">49.7</span><div style="width: 100%; height: 200px; background: #8C1515"></div><span style="font-size: 12px; color: #6B675F; white-space: nowrap">2025</span></div>
</div>
<p style="margin: 0; font-size: 12px; color: #6B675F">Source: U.S. Census Bureau, Value of Construction Put in Place (C30), private construction of datacenters. Yearly sums of the monthly values, nominal dollars. <a href="#top">Open Research</a></p>
</section>
<section style="display: flex; flex-direction: column; gap: 10px">
<h2 style="margin: 0; font-family: 'Source Serif 4', Georgia, serif; font-weight: 600; font-size: 22px">Five tools on one warehouse</h2>
<div style="overflow-x: auto">
<table style="font-size: 14px; min-width: 640px">
<thead>
<tr style="border-bottom: 1px solid #2E2D29; color: #6B675F; font-size: 12px">
<th scope="col" style="text-align: left; font-weight: 500; padding: 8px 12px 8px 0">Tool</th>
<th scope="col" style="text-align: right; font-weight: 500; padding: 8px 12px">A figure from it</th>
<th scope="col" style="text-align: left; font-weight: 500; padding: 8px 0 8px 12px">What the figure is</th>
</tr>
</thead>
<tbody>
<tr style="border-bottom: 1px solid #E3DED1"><th scope="row" style="text-align: left; font-weight: 400; padding: 11px 12px 11px 0"><a href="#top" style="font-weight: 600">The grid</a><br><span style="color: #6B675F">What each US grid burns, trades and emits, hour by hour</span></th><td style="text-align: right; padding: 11px 12px; font-family: 'IBM Plex Mono', monospace; white-space: nowrap">505,650 MW</td><td style="padding: 11px 0 11px 12px; color: #6B675F">Demand in the Lower 48, hour starting 2026-12-03 23:00 UTC</td></tr>
<tr style="border-bottom: 1px solid #E3DED1"><th scope="row" style="text-align: left; font-weight: 400; padding: 11px 12px 11px 0"><a href="#top" style="font-weight: 600">Datacenters</a><br><span style="color: #6B675F">What a large load pays for power, grid by grid</span></th><td style="text-align: right; padding: 11px 12px; font-family: 'IBM Plex Mono', monospace; white-space: nowrap">34.07 USD per MWh</td><td style="padding: 11px 0 11px 12px; color: #6B675F">A flat 100 MW load at LZ_NORTH, the last twelve months</td></tr>
<tr style="border-bottom: 1px solid #E3DED1"><th scope="row" style="text-align: left; font-weight: 400; padding: 11px 12px 11px 0"><a href="#top" style="font-weight: 600">Ask</a><br><span style="color: #6B675F">A question in plain words, answered from the tables it names</span></th><td style="text-align: right; padding: 11px 12px; font-family: 'IBM Plex Mono', monospace; white-space: nowrap">8 questions</td><td style="padding: 11px 0 11px 12px; color: #6B675F">Ready to start with, on US power and gas</td></tr>
<tr style="border-bottom: 1px solid #E3DED1"><th scope="row" style="text-align: left; font-weight: 400; padding: 11px 12px 11px 0"><a href="#top" style="font-weight: 600">Research</a><br><span style="color: #6B675F">One finding a day, with its chart and its data</span></th><td style="text-align: right; padding: 11px 12px; font-family: 'IBM Plex Mono', monospace; white-space: nowrap">49.7 USD billion</td><td style="padding: 11px 0 11px 12px; color: #6B675F">Private datacenter construction in 2025, nominal</td></tr>
<tr style="border-bottom: 1px solid #E3DED1"><th scope="row" style="text-align: left; font-weight: 400; padding: 11px 12px 11px 0"><a href="#top" style="font-weight: 600">Thesis Builder</a><br><span style="color: #6B675F">A market report on one energy niche, every claim cited</span></th><td style="text-align: right; padding: 11px 12px; font-family: 'IBM Plex Mono', monospace; white-space: nowrap">3 to 5 minutes</td><td style="padding: 11px 0 11px 12px; color: #6B675F">For a seven-tab report on the niche you name</td></tr>
</tbody>
</table>
</div>
<p style="margin: 0; font-size: 12px; color: #6B675F">107 public tables and 20,454,249 rows, read 4 December 2026. <a href="#top">Every table and source</a></p>
</section>
</div>
</div>
</main>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{"$preview":{"width":1280,"height":1480}}'>
class Component extends DCLogic {
renderVals() { return {}; }
}
</script>
</body>
</html>

````


## Thesis

````html
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Thesis Builder: the niche left, the report right</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;600&family=IBM+Plex+Sans:wght@400;500;600&family=Source+Serif+4:opsz,wght@8..60,400;8..60,600&display=swap">
<style>
body{margin:0;background:#FFFFFF}
a{color:#8C1515}a:hover{color:#5E0E0E}
summary{cursor:pointer}
table{border-collapse:collapse;width:100%}
</style>
</helmet>
<div id="top" style="font-family: 'IBM Plex Sans', system-ui, sans-serif; color: #2E2D29; background: #FFFFFF; min-height: 100vh">
<header style="border-bottom: 1px solid #E3DED1">
<div style="max-width: 1120px; margin: 0 auto; padding: 14px 32px; display: flex; flex-wrap: wrap; align-items: center; gap: 12px 36px">
<a href="#top" style="display: flex; align-items: center; gap: 10px; text-decoration: none; color: #2E2D29">
<svg aria-hidden="true" width="26" height="26" viewBox="0 0 100 100"><rect x="10" y="13" width="80" height="17" rx="2.7" fill="#8C1515"/><rect x="10" y="41.5" width="56" height="17" rx="2.7" fill="#8C1515"/><rect x="10" y="70" width="80" height="17" rx="2.7" fill="#8C1515"/></svg>
<span style="font-family: 'Source Serif 4', Georgia, serif; font-weight: 600; font-size: 22px; letter-spacing: 0.02em">ERW</span>
</a>
<nav aria-label="Main" style="display: flex; flex-wrap: wrap; gap: 8px 26px; font-size: 15px">
<a href="#top" style="color: #2E2D29; text-decoration: none">Grid</a>
<a href="#top" style="color: #2E2D29; text-decoration: none">Datacenters</a>
<a href="#top" style="color: #2E2D29; text-decoration: none">Ask</a>
<a href="#top" style="color: #2E2D29; text-decoration: none">Research</a>
<a href="#top" aria-current="page" style="color: #2E2D29; text-decoration: none; font-weight: 600; border-bottom: 2px solid #8C1515; padding-bottom: 2px">Thesis Builder</a>
<a href="#top" style="color: #2E2D29; text-decoration: none">About</a>
</nav>
</div>
</header>
<main style="max-width: 1120px; margin: 0 auto; padding: 36px 32px 72px; display: flex; flex-direction: column; gap: 28px">
<div style="display: flex; flex-wrap: wrap; align-items: baseline; justify-content: space-between; gap: 12px 32px; border-bottom: 1px solid #E3DED1; padding-bottom: 18px">
<h1 style="margin: 0; font-family: 'Source Serif 4', Georgia, serif; font-weight: 600; font-size: 38px">Thesis Builder</h1>
<nav aria-label="Views" style="display: flex; gap: 24px; font-size: 15px">
<a href="#top" aria-current="page" style="color: #2E2D29; text-decoration: none; font-weight: 600; border-bottom: 2px solid #8C1515; padding-bottom: 2px">Run a report</a>
<a href="#top" style="text-decoration: none">Method note</a>
</nav>
</div>
<div style="display: flex; flex-wrap: wrap; gap: 40px 48px; align-items: flex-start">
<form style="flex: 1 1 280px; max-width: 320px; margin: 0; background: #F7F3EA; padding: 24px; display: flex; flex-direction: column; gap: 18px; box-sizing: border-box">
<h2 style="margin: 0; font-family: 'Source Serif 4', Georgia, serif; font-weight: 600; font-size: 20px">Run a niche</h2>
<label style="display: flex; flex-direction: column; gap: 6px; font-size: 13px; font-weight: 600">Niche: one product, for one customer<input type="text" placeholder="Methane leak detection for oil and gas operators" style="font: inherit; font-weight: 400; font-size: 15px; color: #2E2D29; background: #FFFFFF; border: 1px solid #6B675F; border-radius: 2px; padding: 9px 10px; min-height: 44px; box-sizing: border-box; width: 100%"></label>
<p style="margin: -8px 0 0; font-size: 13px; line-height: 1.6; color: #6B675F">Try: <a href="#top">geothermal mapping and sensing</a>, <a href="#top">methane leak detection</a>, <a href="#top">interconnection study automation</a></p>
<label style="display: flex; flex-direction: column; gap: 6px; font-size: 13px; font-weight: 600">Stage<select style="font: inherit; font-weight: 400; font-size: 15px; color: #2E2D29; background: #FFFFFF; border: 1px solid #6B675F; border-radius: 2px; padding: 9px 10px; min-height: 44px; box-sizing: border-box; width: 100%"><option>Seed to Series B</option></select></label>
<label style="display: flex; flex-direction: column; gap: 6px; font-size: 13px; font-weight: 600">Geography<select style="font: inherit; font-weight: 400; font-size: 15px; color: #2E2D29; background: #FFFFFF; border: 1px solid #6B675F; border-radius: 2px; padding: 9px 10px; min-height: 44px; box-sizing: border-box; width: 100%"><option>United States</option></select></label>
<button type="button" style="font: inherit; font-size: 15px; font-weight: 600; color: #FFFFFF; background: #8C1515; border: 0; border-radius: 2px; min-height: 44px; padding: 10px 18px; cursor: pointer">Run</button>
<div style="display: flex; flex-direction: column; border-top: 1px solid #D9D2C3">
<details style="border-bottom: 1px solid #D9D2C3; padding: 11px 0"><summary style="font-size: 14px">Runs from this link: up to 2 a day</summary></details>
<details style="border-bottom: 1px solid #D9D2C3; padding: 11px 0"><summary style="font-size: 14px">Charts in a run from this page: EIA series only</summary></details>
</div>
</form>
<div style="flex: 999 1 560px; min-width: 0; display: flex; flex-direction: column; gap: 40px">
<section style="display: flex; flex-direction: column; gap: 18px; border-bottom: 1px solid #E3DED1; padding-bottom: 28px">
<div style="display: flex; flex-wrap: wrap; align-items: flex-end; gap: 16px 44px">
<p style="margin: 0; font-family: 'Source Serif 4', Georgia, serif; font-weight: 600; font-size: 76px; line-height: 1; color: #8C1515; white-space: nowrap">3 to 5 <span style="font-size: 20px; font-weight: 400; color: #2E2D29">minutes a report</span></p>
<p style="margin: 0 0 6px; display: flex; flex-direction: column; gap: 2px"><span style="font-family: 'IBM Plex Mono', monospace; font-size: 22px">0.28 to 0.32</span><span style="font-size: 13px; color: #6B675F">USD a run, five runs on 4 December 2026</span></p>
<p style="margin: 0 0 6px; display: flex; flex-direction: column; gap: 2px"><span style="font-family: 'IBM Plex Mono', monospace; font-size: 22px">7</span><span style="font-size: 13px; color: #6B675F">tabs, each cited</span></p>
</div>
<p style="margin: 0; font-size: 16px; line-height: 1.5; max-width: 620px">Name one product for one customer and press Run. A market report on that niche opens here, tab by tab, with every claim beside its source.</p>
</section>
<section style="display: flex; flex-direction: column; gap: 10px">
<h2 style="margin: 0; font-family: 'Source Serif 4', Georgia, serif; font-weight: 600; font-size: 22px">What a report holds</h2>
<div style="overflow-x: auto">
<table style="font-size: 14px; min-width: 640px">
<thead>
<tr style="border-bottom: 1px solid #2E2D29; color: #6B675F; font-size: 12px">
<th scope="col" style="text-align: left; font-weight: 500; padding: 8px 12px 8px 0">Tab</th>
<th scope="col" style="text-align: left; font-weight: 500; padding: 8px 12px">What it holds</th>
<th scope="col" style="text-align: left; font-weight: 500; padding: 8px 0 8px 12px">Where it comes from</th>
</tr>
</thead>
<tbody>
<tr style="border-bottom: 1px solid #E3DED1"><th scope="row" style="text-align: left; font-weight: 600; padding: 9px 12px 9px 0; white-space: nowrap">1. Scope</th><td style="padding: 9px 12px">What the niche is, what is in and out, its terms</td><td style="padding: 9px 0 9px 12px; color: #6B675F">Web sources, cited</td></tr>
<tr style="border-bottom: 1px solid #E3DED1; background: #F7F3EA"><th scope="row" style="text-align: left; font-weight: 600; padding: 9px 12px 9px 0; white-space: nowrap">2. Trends</th><td style="padding: 9px 12px">Five trends, each with its number, and a chart where a real series measures it</td><td style="padding: 9px 0 9px 12px; color: #6B675F">Real series from the EIA</td></tr>
<tr style="border-bottom: 1px solid #E3DED1"><th scope="row" style="text-align: left; font-weight: 600; padding: 9px 12px 9px 0; white-space: nowrap">3. Capital</th><td style="padding: 9px 12px">Where money goes: programs, grants, loans, announced rounds</td><td style="padding: 9px 0 9px 12px; color: #6B675F">Public sources, cited</td></tr>
<tr style="border-bottom: 1px solid #E3DED1"><th scope="row" style="text-align: left; font-weight: 600; padding: 9px 12px 9px 0; white-space: nowrap">4. Policy</th><td style="padding: 9px 12px">The policy actions that bear on the niche</td><td style="padding: 9px 0 9px 12px; color: #6B675F">The ERW's policy monitor</td></tr>
<tr style="border-bottom: 1px solid #E3DED1"><th scope="row" style="text-align: left; font-weight: 600; padding: 9px 12px 9px 0; white-space: nowrap">5. Risks</th><td style="padding: 9px 12px">What could go wrong for the market, and what is not known</td><td style="padding: 9px 0 9px 12px; color: #6B675F">Web sources, cited</td></tr>
<tr style="border-bottom: 1px solid #E3DED1"><th scope="row" style="text-align: left; font-weight: 600; padding: 9px 12px 9px 0; white-space: nowrap">6. Incumbents</th><td style="padding: 9px 12px">The established companies the sources name, and their role</td><td style="padding: 9px 0 9px 12px; color: #6B675F">Web sources, cited</td></tr>
<tr style="border-bottom: 1px solid #E3DED1"><th scope="row" style="text-align: left; font-weight: 600; padding: 9px 12px 9px 0; white-space: nowrap">7. Timing</th><td style="padding: 9px 12px">Still being installed, or already deploying, with the evidence</td><td style="padding: 9px 0 9px 12px; color: #6B675F">Web sources, cited</td></tr>
</tbody>
</table>
</div>
<p style="margin: 0; font-size: 12px; color: #6B675F">In a run from this page the Trends charts are drawn from EIA series.</p>
</section>
<section style="display: flex; flex-direction: column; gap: 10px">
<h2 style="margin: 0; font-family: 'Source Serif 4', Georgia, serif; font-weight: 600; font-size: 22px">Finished reports</h2>
<p style="margin: 0; font-size: 16px; line-height: 1.5; max-width: 620px">None is listed today. A report is listed here only after it has been read end to end against its sources.</p>
</section>
<section style="display: flex; flex-direction: column; border-top: 1px solid #E3DED1">
<details style="border-bottom: 1px solid #E3DED1; padding: 12px 0"><summary style="font-size: 15px; font-weight: 500">How a run works, step by step</summary></details>
<details style="border-bottom: 1px solid #E3DED1; padding: 12px 0"><summary style="font-size: 15px; font-weight: 500">What a report does not do</summary></details>
</section>
</div>
</div>
</main>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{"$preview":{"width":1280,"height":1200}}'>
class Component extends DCLogic {
renderVals() { return {}; }
}
</script>
</body>
</html>

````


## About

````html
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>About: what the ERW is, one shape, one set of tables</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;600&family=IBM+Plex+Sans:wght@400;500;600&family=Source+Serif+4:opsz,wght@8..60,400;8..60,600&display=swap">
<style>
body{margin:0;background:#FFFFFF}
a{color:#8C1515}a:hover{color:#5E0E0E}
summary{cursor:pointer}
table{border-collapse:collapse;width:100%}
</style>
</helmet>
<div id="top" style="font-family: 'IBM Plex Sans', system-ui, sans-serif; color: #2E2D29; background: #FFFFFF; min-height: 100vh">
<header style="border-bottom: 1px solid #E3DED1">
<div style="max-width: 1120px; margin: 0 auto; padding: 14px 32px; display: flex; flex-wrap: wrap; align-items: center; gap: 12px 36px">
<a href="#top" style="display: flex; align-items: center; gap: 10px; text-decoration: none; color: #2E2D29">
<svg aria-hidden="true" width="26" height="26" viewBox="0 0 100 100"><rect x="10" y="13" width="80" height="17" rx="2.7" fill="#8C1515"/><rect x="10" y="41.5" width="56" height="17" rx="2.7" fill="#8C1515"/><rect x="10" y="70" width="80" height="17" rx="2.7" fill="#8C1515"/></svg>
<span style="font-family: 'Source Serif 4', Georgia, serif; font-weight: 600; font-size: 22px; letter-spacing: 0.02em">ERW</span>
</a>
<nav aria-label="Main" style="display: flex; flex-wrap: wrap; gap: 8px 26px; font-size: 15px">
<a href="#top" style="color: #2E2D29; text-decoration: none">Grid</a>
<a href="#top" style="color: #2E2D29; text-decoration: none">Datacenters</a>
<a href="#top" style="color: #2E2D29; text-decoration: none">Ask</a>
<a href="#top" style="color: #2E2D29; text-decoration: none">Research</a>
<a href="#top" style="color: #2E2D29; text-decoration: none">Thesis Builder</a>
<a href="#top" aria-current="page" style="color: #2E2D29; text-decoration: none; font-weight: 600; border-bottom: 2px solid #8C1515; padding-bottom: 2px">About</a>
</nav>
</div>
</header>
<main style="max-width: 1120px; margin: 0 auto; padding: 36px 32px 72px; display: flex; flex-direction: column; gap: 28px">
<div style="display: flex; flex-wrap: wrap; align-items: baseline; justify-content: space-between; gap: 12px 32px; border-bottom: 1px solid #E3DED1; padding-bottom: 18px">
<h1 style="margin: 0; font-family: 'Source Serif 4', Georgia, serif; font-weight: 600; font-size: 38px">About the ERW</h1>
<nav aria-label="Views" style="display: flex; gap: 24px; font-size: 15px">
<a href="#top" aria-current="page" style="color: #2E2D29; text-decoration: none; font-weight: 600; border-bottom: 2px solid #8C1515; padding-bottom: 2px">About</a>
<a href="#top" style="text-decoration: none">Data and methods</a>
<a href="#top" style="text-decoration: none">Terms</a>
</nav>
</div>
<div style="display: flex; flex-wrap: wrap; gap: 40px 48px; align-items: flex-start">
<form style="flex: 1 1 280px; max-width: 320px; margin: 0; background: #F7F3EA; padding: 24px; display: flex; flex-direction: column; gap: 18px; box-sizing: border-box">
<h2 style="margin: 0; font-family: 'Source Serif 4', Georgia, serif; font-weight: 600; font-size: 20px">See what a tool reads</h2>
<label style="display: flex; flex-direction: column; gap: 6px; font-size: 13px; font-weight: 600">Tool<select style="font: inherit; font-weight: 400; font-size: 15px; color: #2E2D29; background: #FFFFFF; border: 1px solid #6B675F; border-radius: 2px; padding: 9px 10px; min-height: 44px; box-sizing: border-box; width: 100%"><option>Datacenters: 3 tables</option><option>The grid: 10 tables</option></select></label>
<button type="button" style="font: inherit; font-size: 15px; font-weight: 600; color: #FFFFFF; background: #8C1515; border: 0; border-radius: 2px; min-height: 44px; padding: 10px 18px; cursor: pointer">Show</button>
<div style="display: flex; flex-direction: column; border-top: 1px solid #D9D2C3">
<p style="margin: 0; border-bottom: 1px solid #D9D2C3; padding: 11px 0; font-size: 14px; display: flex; justify-content: space-between; gap: 12px"><span style="font-family: 'IBM Plex Mono', monospace; font-size: 13px">cost_of_power_monthly</span><span style="color: #6B675F; white-space: nowrap">29 Nov 2026</span></p>
<p style="margin: 0; border-bottom: 1px solid #D9D2C3; padding: 11px 0; font-size: 14px; display: flex; justify-content: space-between; gap: 12px"><span style="font-family: 'IBM Plex Mono', monospace; font-size: 13px">cost_of_power_hourly_profile</span><span style="color: #6B675F; white-space: nowrap">29 Nov 2026</span></p>
<p style="margin: 0; border-bottom: 1px solid #D9D2C3; padding: 11px 0; font-size: 14px; display: flex; justify-content: space-between; gap: 12px"><span style="font-family: 'IBM Plex Mono', monospace; font-size: 13px">cost_of_power_carbon</span><span style="color: #6B675F; white-space: nowrap">29 Nov 2026</span></p>
</div>
<p style="margin: 0; font-size: 13px; line-height: 1.5; color: #6B675F">The three tables Datacenters reads, and the day each was last read.</p>
</form>
<div style="flex: 999 1 560px; min-width: 0; display: flex; flex-direction: column; gap: 40px">
<section style="display: flex; flex-direction: column; gap: 18px; border-bottom: 1px solid #E3DED1; padding-bottom: 28px">
<div style="display: flex; flex-wrap: wrap; align-items: flex-end; gap: 16px 44px">
<p style="margin: 0; font-family: 'Source Serif 4', Georgia, serif; font-weight: 600; font-size: 76px; line-height: 1; color: #8C1515; white-space: nowrap">107 <span style="font-size: 20px; font-weight: 400; color: #2E2D29">public tables</span></p>
<p style="margin: 0 0 6px; display: flex; flex-direction: column; gap: 2px"><span style="font-family: 'IBM Plex Mono', monospace; font-size: 22px">20,454,249</span><span style="font-size: 13px; color: #6B675F">rows</span></p>
<p style="margin: 0 0 6px; display: flex; flex-direction: column; gap: 2px"><span style="font-family: 'IBM Plex Mono', monospace; font-size: 22px">586</span><span style="font-size: 13px; color: #6B675F">source reports</span></p>
</div>
<p style="margin: 0; font-size: 16px; line-height: 1.5; max-width: 620px">The Energy Research Warehouse is a new live, harmonized reservoir of energy data built at Stanford's GSE, Doerr, and Engineering schools. Every source is reshaped into one standard, and every tool reads the same tables.</p>
</section>
<section style="display: flex; flex-direction: column; gap: 10px">
<h2 style="margin: 0; font-family: 'Source Serif 4', Georgia, serif; font-weight: 600; font-size: 22px">One shape: the same real-time hub price, before and after</h2>
<div style="overflow-x: auto">
<table style="font-size: 14px; min-width: 640px">
<thead>
<tr style="border-bottom: 1px solid #2E2D29; color: #6B675F; font-size: 12px">
<th scope="col" style="text-align: left; font-weight: 500; padding: 8px 12px 8px 0">As the grid publishes it</th>
<th scope="col" style="text-align: left; font-weight: 500; padding: 8px 12px">Its time and place</th>
<th scope="col" style="text-align: right; font-weight: 500; padding: 8px 0 8px 12px">Its price</th>
</tr>
</thead>
<tbody>
<tr style="border-bottom: 1px solid #E3DED1"><th scope="row" style="text-align: left; font-weight: 400; padding: 9px 12px 9px 0">ERCOT, settlement point prices</th><td style="padding: 9px 12px; color: #6B675F">DeliveryDate 11/29/2026, hour 23, interval 1, HB_HOUSTON</td><td style="text-align: right; padding: 9px 0 9px 12px; font-family: 'IBM Plex Mono', monospace">35.26</td></tr>
<tr style="border-bottom: 1px solid #E3DED1"><th scope="row" style="text-align: left; font-weight: 400; padding: 9px 12px 9px 0">CAISO, interval locational marginal prices</th><td style="padding: 9px 12px; color: #6B675F">INTERVALSTARTTIME_GMT 08:00, 08:05 and 08:10 on 2026-11-15, TH_NP15_GEN-APND</td><td style="text-align: right; padding: 9px 0 9px 12px; font-family: 'IBM Plex Mono', monospace; white-space: nowrap">42.02634, 42.4187, 42.52308</td></tr>
<tr style="border-bottom: 1px solid #E3DED1"><th scope="row" style="text-align: left; font-weight: 400; padding: 9px 12px 9px 0">SPP, real-time prices by settlement location</th><td style="padding: 9px 12px; color: #6B675F">GMT Interval 06:05, 06:10 and 06:15 on 11/19/2026, SPPSOUTH_HUB</td><td style="text-align: right; padding: 9px 0 9px 12px; font-family: 'IBM Plex Mono', monospace; white-space: nowrap">-1.6681, 0.8884, -1.9823</td></tr>
</tbody>
</table>
</div>
<div style="overflow-x: auto; background: #F7F3EA; padding: 4px 16px 8px">
<table style="font-size: 14px; min-width: 600px">
<thead>
<tr style="border-bottom: 1px solid #2E2D29; color: #6B675F; font-size: 12px">
<th scope="col" style="text-align: left; font-weight: 500; padding: 8px 12px 8px 0">entity</th>
<th scope="col" style="text-align: left; font-weight: 500; padding: 8px 12px">ts_utc</th>
<th scope="col" style="text-align: right; font-weight: 500; padding: 8px 12px">value</th>
<th scope="col" style="text-align: left; font-weight: 500; padding: 8px 0 8px 12px">unit</th>
</tr>
</thead>
<tbody style="font-family: 'IBM Plex Mono', monospace">
<tr style="border-bottom: 1px solid #D9D2C3"><td style="padding: 9px 12px 9px 0">ercot:HB_HOUSTON</td><td style="padding: 9px 12px">2026-11-30T04:00:00Z</td><td style="text-align: right; padding: 9px 12px; font-weight: 600">35.26</td><td style="padding: 9px 0 9px 12px">USD/MWh</td></tr>
<tr style="border-bottom: 1px solid #D9D2C3"><td style="padding: 9px 12px 9px 0">caiso:TH_NP15_GEN-APND</td><td style="padding: 9px 12px">2026-11-15T08:00:00Z</td><td style="text-align: right; padding: 9px 12px; font-weight: 600">42.3227</td><td style="padding: 9px 0 9px 12px">USD/MWh</td></tr>
<tr><td style="padding: 9px 12px 9px 0">spp:SPPSOUTH_HUB</td><td style="padding: 9px 12px">2026-11-19T06:00:00Z</td><td style="text-align: right; padding: 9px 12px; font-weight: 600">-0.9207</td><td style="padding: 9px 0 9px 12px">USD/MWh</td></tr>
</tbody>
</table>
</div>
<p style="margin: 0; font-size: 12px; color: #6B675F">The ERW's table iso_rtm_hub_prices: every grid in UTC at the start of each quarter hour, in USD per MWh. Where a grid prices every five minutes, the row is the mean of the three.</p>
</section>
<section style="display: flex; flex-direction: column; gap: 10px">
<h2 style="margin: 0; font-family: 'Source Serif 4', Georgia, serif; font-weight: 600; font-size: 22px">How data gets in</h2>
<ol style="margin: 0; padding: 0; list-style: none; display: flex; flex-direction: column; border-top: 1px solid #2E2D29; font-size: 14px; line-height: 1.5">
<li style="display: flex; gap: 16px; border-bottom: 1px solid #E3DED1; padding: 9px 0"><span style="flex: 0 0 96px; font-weight: 600">1. Read</span><span>A connector reads the publisher's own file and keeps it exactly as received.</span></li>
<li style="display: flex; gap: 16px; border-bottom: 1px solid #E3DED1; padding: 9px 0"><span style="flex: 0 0 96px; font-weight: 600">2. Reshape</span><span>Its rows become one of three shapes, in UTC and standard units.</span></li>
<li style="display: flex; gap: 16px; border-bottom: 1px solid #E3DED1; padding: 9px 0"><span style="flex: 0 0 96px; font-weight: 600">3. Check</span><span>A validator checks every table. A table that fails is not published.</span></li>
<li style="display: flex; gap: 16px; border-bottom: 1px solid #E3DED1; padding: 9px 0"><span style="flex: 0 0 96px; font-weight: 600">4. Record</span><span>Each table names its source report, the time it was read and its license.</span></li>
<li style="display: flex; gap: 16px; border-bottom: 1px solid #E3DED1; padding: 9px 0"><span style="flex: 0 0 96px; font-weight: 600">5. Serve</span><span>The table is versioned in the warehouse of record and loaded for the tools.</span></li>
</ol>
</section>
<section style="display: flex; flex-direction: column; gap: 10px">
<h2 style="margin: 0; font-family: 'Source Serif 4', Georgia, serif; font-weight: 600; font-size: 22px">Who builds it</h2>
<p style="margin: 0; font-size: 16px; line-height: 1.5; max-width: 620px">Samuel Enrique Camacho, with Ben Domingue and Khalid Osman. The ERW is built on the design of the <a href="#top">Item Response Warehouse</a>, made at Stanford's Graduate School of Education. Its owner allowed the ERW to copy its infrastructure and documents.</p>
</section>
<section style="display: flex; flex-direction: column; border-top: 1px solid #E3DED1">
<details style="border-bottom: 1px solid #E3DED1; padding: 12px 0"><summary style="font-size: 15px; font-weight: 500">Every table and source</summary></details>
<details style="border-bottom: 1px solid #E3DED1; padding: 12px 0"><summary style="font-size: 15px; font-weight: 500">When a table is public, and when it is held for a license</summary></details>
<details style="border-bottom: 1px solid #E3DED1; padding: 12px 0"><summary style="font-size: 15px; font-weight: 500">Words this site uses</summary></details>
</section>
</div>
</div>
</main>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{"$preview":{"width":1280,"height":1680}}'>
class Component extends DCLogic {
renderVals() { return {}; }
}
</script>
</body>
</html>

````


## GridMix

````html
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>The grid, Mix view: where and when left, the hour right</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;600&family=IBM+Plex+Sans:wght@400;500;600&family=Source+Serif+4:opsz,wght@8..60,400;8..60,600&display=swap">
<style>
body{margin:0;background:#FFFFFF}
a{color:#8C1515}a:hover{color:#5E0E0E}
summary{cursor:pointer}
table{border-collapse:collapse;width:100%}
</style>
</helmet>
<div id="top" style="font-family: 'IBM Plex Sans', system-ui, sans-serif; color: #2E2D29; background: #FFFFFF; min-height: 100vh">
<header style="border-bottom: 1px solid #E3DED1">
<div style="max-width: 1120px; margin: 0 auto; padding: 14px 32px; display: flex; flex-wrap: wrap; align-items: center; gap: 12px 36px">
<a href="#top" style="display: flex; align-items: center; gap: 10px; text-decoration: none; color: #2E2D29">
<svg aria-hidden="true" width="26" height="26" viewBox="0 0 100 100"><rect x="10" y="13" width="80" height="17" rx="2.7" fill="#8C1515"/><rect x="10" y="41.5" width="56" height="17" rx="2.7" fill="#8C1515"/><rect x="10" y="70" width="80" height="17" rx="2.7" fill="#8C1515"/></svg>
<span style="font-family: 'Source Serif 4', Georgia, serif; font-weight: 600; font-size: 22px; letter-spacing: 0.02em">ERW</span>
</a>
<nav aria-label="Main" style="display: flex; flex-wrap: wrap; gap: 8px 26px; font-size: 15px">
<a href="#top" aria-current="page" style="color: #2E2D29; text-decoration: none; font-weight: 600; border-bottom: 2px solid #8C1515; padding-bottom: 2px">Grid</a>
<a href="#top" style="color: #2E2D29; text-decoration: none">Datacenters</a>
<a href="#top" style="color: #2E2D29; text-decoration: none">Ask</a>
<a href="#top" style="color: #2E2D29; text-decoration: none">Research</a>
<a href="#top" style="color: #2E2D29; text-decoration: none">Thesis Builder</a>
<a href="#top" style="color: #2E2D29; text-decoration: none">About</a>
</nav>
</div>
</header>
<main style="max-width: 1120px; margin: 0 auto; padding: 36px 32px 72px; display: flex; flex-direction: column; gap: 28px">
<div style="display: flex; flex-wrap: wrap; align-items: baseline; justify-content: space-between; gap: 12px 32px; border-bottom: 1px solid #E3DED1; padding-bottom: 18px">
<h1 style="margin: 0; font-family: 'Source Serif 4', Georgia, serif; font-weight: 600; font-size: 38px">The grid</h1>
<nav aria-label="Views" style="display: flex; gap: 24px; font-size: 15px">
<a href="#top" style="text-decoration: none">Network</a>
<a href="#top" aria-current="page" style="color: #2E2D29; text-decoration: none; font-weight: 600; border-bottom: 2px solid #8C1515; padding-bottom: 2px">Mix</a>
<a href="#top" style="text-decoration: none">Clean</a>
<a href="#top" style="text-decoration: none">Gravity</a>
</nav>
</div>
<div style="display: flex; flex-wrap: wrap; gap: 40px 48px; align-items: flex-start">
<form style="flex: 1 1 280px; max-width: 320px; margin: 0; background: #F7F3EA; padding: 24px; display: flex; flex-direction: column; gap: 18px; box-sizing: border-box">
<h2 style="margin: 0; font-family: 'Source Serif 4', Georgia, serif; font-weight: 600; font-size: 20px">Where and when</h2>
<label style="display: flex; flex-direction: column; gap: 6px; font-size: 13px; font-weight: 600">Grid<select style="font: inherit; font-weight: 400; font-size: 15px; color: #2E2D29; background: #FFFFFF; border: 1px solid #6B675F; border-radius: 2px; padding: 9px 10px; min-height: 44px; box-sizing: border-box; width: 100%"><option>The Lower 48 states</option><option>ERCOT</option><option>CAISO</option><option>SPP</option></select></label>
<label style="display: flex; flex-direction: column; gap: 6px; font-size: 13px; font-weight: 600">EIA region<select style="font: inherit; font-weight: 400; font-size: 15px; color: #2E2D29; background: #FFFFFF; border: 1px solid #6B675F; border-radius: 2px; padding: 9px 10px; min-height: 44px; box-sizing: border-box; width: 100%"><option>All thirteen regions</option><option>California</option><option>Carolinas</option><option>Central</option><option>Florida</option><option>Mid-Atlantic</option><option>Midwest</option><option>New England</option><option>Northwest</option><option>New York</option><option>Southeast</option><option>Southwest</option><option>Tennessee</option><option>Texas</option></select></label>
<label style="display: flex; flex-direction: column; gap: 6px; font-size: 13px; font-weight: 600">Hour<select style="font: inherit; font-weight: 400; font-size: 15px; color: #2E2D29; background: #FFFFFF; border: 1px solid #6B675F; border-radius: 2px; padding: 9px 10px; min-height: 44px; box-sizing: border-box; width: 100%"><option>The latest hour EIA has published</option><option>The average day of a month</option><option>Year after year</option></select></label>
<button type="button" style="font: inherit; font-size: 15px; font-weight: 600; color: #FFFFFF; background: #8C1515; border: 0; border-radius: 2px; min-height: 44px; padding: 10px 18px; cursor: pointer">Show</button>
<div style="display: flex; flex-direction: column; border-top: 1px solid #D9D2C3">
<details style="border-bottom: 1px solid #D9D2C3; padding: 11px 0"><summary style="font-size: 14px">Ask about this view</summary></details>
<details style="border-bottom: 1px solid #D9D2C3; padding: 11px 0"><summary style="font-size: 14px">Tables read, with their licenses</summary></details>
</div>
</form>
<div style="flex: 999 1 560px; min-width: 0; display: flex; flex-direction: column; gap: 40px">
<section style="display: flex; flex-direction: column; gap: 18px; border-bottom: 1px solid #E3DED1; padding-bottom: 28px">
<div style="display: flex; flex-wrap: wrap; align-items: flex-end; gap: 16px 44px">
<p style="margin: 0; font-family: 'Source Serif 4', Georgia, serif; font-weight: 600; font-size: 76px; line-height: 1; color: #8C1515; white-space: nowrap">505,650 <span style="font-size: 20px; font-weight: 400; color: #2E2D29">MW of demand</span></p>
<p style="margin: 0 0 6px; display: flex; flex-direction: column; gap: 2px"><span style="font-family: 'IBM Plex Mono', monospace; font-size: 22px">458,650</span><span style="font-size: 13px; color: #6B675F">MW, the same hour a week earlier</span></p>
<p style="margin: 0 0 6px; display: flex; flex-direction: column; gap: 2px"><span style="font-family: 'IBM Plex Mono', monospace; font-size: 22px">353.56</span><span style="font-size: 13px; color: #6B675F">kg CO2 per MWh generated</span></p>
</div>
<p style="margin: 0; font-size: 16px; line-height: 1.5; max-width: 620px">The Lower 48 states in the hour starting 2026-12-03 23:00 UTC, the latest EIA has published. The week-earlier hour fell on Thanksgiving Day.</p>
</section>
<section style="display: flex; flex-direction: column; gap: 14px">
<h2 style="margin: 0; font-family: 'Source Serif 4', Georgia, serif; font-weight: 600; font-size: 22px">The five largest sources in that hour, MW</h2>
<p style="margin: 0; max-width: 620px; font-size: 14px; line-height: 1.45; color: #2E2D29"><span style="color: #8C1515; font-weight: 600">Natural gas</span> generated 212,456 MW of the 502,978 MW generated in the hour.</p>
<div style="display: flex; flex-direction: column; gap: 10px; border-left: 1px solid #2E2D29; padding: 6px 0">
<div style="display: flex; align-items: center; gap: 10px"><div style="width: 62%; height: 30px; background: #8C1515"></div><span style="font-size: 14px; white-space: nowrap; color: #8C1515; font-weight: 600">Natural gas <span style="font-family: 'IBM Plex Mono', monospace">212,456</span></span></div>
<div style="display: flex; align-items: center; gap: 10px"><div style="width: 26.8%; height: 30px; background: #2E2D29"></div><span style="font-size: 14px; white-space: nowrap">Nuclear <span style="font-family: 'IBM Plex Mono', monospace">91,749</span></span></div>
<div style="display: flex; align-items: center; gap: 10px"><div style="width: 21.1%; height: 30px; background: #2E2D29"></div><span style="font-size: 14px; white-space: nowrap">Coal <span style="font-family: 'IBM Plex Mono', monospace">72,212</span></span></div>
<div style="display: flex; align-items: center; gap: 10px"><div style="width: 20.8%; height: 30px; background: #2E2D29"></div><span style="font-size: 14px; white-space: nowrap">Wind <span style="font-family: 'IBM Plex Mono', monospace">71,421</span></span></div>
<div style="display: flex; align-items: center; gap: 10px"><div style="width: 9%; height: 30px; background: #2E2D29"></div><span style="font-size: 14px; white-space: nowrap">Hydro <span style="font-family: 'IBM Plex Mono', monospace">30,901</span></span></div>
</div>
<p style="margin: 0; font-size: 12px; color: #6B675F">Source: EIA, Hourly Electric Grid Monitor (Form EIA-930), net generation by energy source, hour starting 2026-12-03 23:00 UTC.</p>
</section>
<section style="display: flex; flex-direction: column; gap: 10px">
<h2 style="margin: 0; font-family: 'Source Serif 4', Georgia, serif; font-weight: 600; font-size: 22px">The hour in figures</h2>
<div style="overflow-x: auto">
<table style="font-size: 14px; min-width: 640px">
<thead>
<tr style="border-bottom: 1px solid #2E2D29; color: #6B675F; font-size: 12px">
<th scope="col" style="text-align: left; font-weight: 500; padding: 8px 12px 8px 0">Measure</th>
<th scope="col" style="text-align: right; font-weight: 500; padding: 8px 12px">Figure</th>
<th scope="col" style="text-align: left; font-weight: 500; padding: 8px 12px">Unit</th>
<th scope="col" style="text-align: left; font-weight: 500; padding: 8px 0 8px 12px">Hour starting, UTC</th>
</tr>
</thead>
<tbody>
<tr style="border-bottom: 1px solid #E3DED1"><th scope="row" style="text-align: left; font-weight: 600; padding: 9px 12px 9px 0">Demand</th><td style="text-align: right; padding: 9px 12px; font-family: 'IBM Plex Mono', monospace">505,650</td><td style="padding: 9px 12px">MW</td><td style="padding: 9px 0 9px 12px; color: #6B675F">2026-12-03 23:00</td></tr>
<tr style="border-bottom: 1px solid #E3DED1"><th scope="row" style="text-align: left; font-weight: 400; padding: 9px 12px 9px 0">Demand a week earlier</th><td style="text-align: right; padding: 9px 12px; font-family: 'IBM Plex Mono', monospace">458,650</td><td style="padding: 9px 12px">MW</td><td style="padding: 9px 0 9px 12px; color: #6B675F">2026-11-26 23:00, Thanksgiving Day</td></tr>
<tr style="border-bottom: 1px solid #E3DED1"><th scope="row" style="text-align: left; font-weight: 400; padding: 9px 12px 9px 0">Net generation</th><td style="text-align: right; padding: 9px 12px; font-family: 'IBM Plex Mono', monospace">502,978</td><td style="padding: 9px 12px">MW</td><td style="padding: 9px 0 9px 12px; color: #6B675F">2026-12-03 23:00</td></tr>
<tr style="border-bottom: 1px solid #E3DED1"><th scope="row" style="text-align: left; font-weight: 400; padding: 9px 12px 9px 0">Carbon intensity of generation</th><td style="text-align: right; padding: 9px 12px; font-family: 'IBM Plex Mono', monospace">353.56</td><td style="padding: 9px 12px">kg CO2 per MWh</td><td style="padding: 9px 0 9px 12px; color: #6B675F">2026-12-01 23:00, the latest EIA has estimated</td></tr>
<tr style="border-bottom: 1px solid #E3DED1"><th scope="row" style="text-align: left; font-weight: 400; padding: 9px 12px 9px 0">Carbon intensity of power used, imports counted</th><td style="text-align: right; padding: 9px 12px; font-family: 'IBM Plex Mono', monospace">352.87</td><td style="padding: 9px 12px">kg CO2 per MWh</td><td style="padding: 9px 0 9px 12px; color: #6B675F">2026-12-01 23:00</td></tr>
</tbody>
</table>
</div>
<p style="margin: 0; font-size: 12px; color: #6B675F">Source: EIA, Hourly Electric Grid Monitor (Form EIA-930). EIA's CO2 estimates come days after the hour, so the carbon rows are older than the demand rows.</p>
</section>
<section style="display: flex; flex-direction: column; border-top: 1px solid #E3DED1">
<details style="border-bottom: 1px solid #E3DED1; padding: 12px 0"><summary style="font-size: 15px; font-weight: 500">The mix over days, months and years</summary></details>
<details style="border-bottom: 1px solid #E3DED1; padding: 12px 0"><summary style="font-size: 15px; font-weight: 500">The exchange of each grid with its neighbors</summary></details>
<details style="border-bottom: 1px solid #E3DED1; padding: 12px 0"><summary style="font-size: 15px; font-weight: 500">How each figure is computed</summary></details>
</section>
</div>
</div>
</main>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{"$preview":{"width":1280,"height":1420}}'>
class Component extends DCLogic {
renderVals() { return {}; }
}
</script>
</body>
</html>

````


## Ask

````html
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Ask: the question left, the answer right</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;600&family=IBM+Plex+Sans:wght@400;500;600&family=Source+Serif+4:opsz,wght@8..60,400;8..60,600&display=swap">
<style>
body{margin:0;background:#FFFFFF}
a{color:#8C1515}a:hover{color:#5E0E0E}
summary{cursor:pointer}
table{border-collapse:collapse;width:100%}
.q{font:inherit;font-size:14px;line-height:1.45;text-align:left;color:#8C1515;background:transparent;border:0;border-bottom:1px solid #D9D2C3;padding:11px 0;min-height:44px;cursor:pointer;text-decoration:underline}
</style>
</helmet>
<div id="top" style="font-family: 'IBM Plex Sans', system-ui, sans-serif; color: #2E2D29; background: #FFFFFF; min-height: 100vh">
<header style="border-bottom: 1px solid #E3DED1">
<div style="max-width: 1120px; margin: 0 auto; padding: 14px 32px; display: flex; flex-wrap: wrap; align-items: center; gap: 12px 36px">
<a href="#top" style="display: flex; align-items: center; gap: 10px; text-decoration: none; color: #2E2D29">
<svg aria-hidden="true" width="26" height="26" viewBox="0 0 100 100"><rect x="10" y="13" width="80" height="17" rx="2.7" fill="#8C1515"/><rect x="10" y="41.5" width="56" height="17" rx="2.7" fill="#8C1515"/><rect x="10" y="70" width="80" height="17" rx="2.7" fill="#8C1515"/></svg>
<span style="font-family: 'Source Serif 4', Georgia, serif; font-weight: 600; font-size: 22px; letter-spacing: 0.02em">ERW</span>
</a>
<nav aria-label="Main" style="display: flex; flex-wrap: wrap; gap: 8px 26px; font-size: 15px">
<a href="#top" style="color: #2E2D29; text-decoration: none">Grid</a>
<a href="#top" style="color: #2E2D29; text-decoration: none">Datacenters</a>
<a href="#top" aria-current="page" style="color: #2E2D29; text-decoration: none; font-weight: 600; border-bottom: 2px solid #8C1515; padding-bottom: 2px">Ask</a>
<a href="#top" style="color: #2E2D29; text-decoration: none">Research</a>
<a href="#top" style="color: #2E2D29; text-decoration: none">Thesis Builder</a>
<a href="#top" style="color: #2E2D29; text-decoration: none">About</a>
</nav>
</div>
</header>
<main style="max-width: 1120px; margin: 0 auto; padding: 36px 32px 72px; display: flex; flex-direction: column; gap: 28px">
<div style="display: flex; flex-wrap: wrap; align-items: baseline; justify-content: space-between; gap: 12px 32px; border-bottom: 1px solid #E3DED1; padding-bottom: 18px">
<h1 style="margin: 0; font-family: 'Source Serif 4', Georgia, serif; font-weight: 600; font-size: 38px">Ask the warehouse</h1>
<nav aria-label="Views" style="display: flex; gap: 24px; font-size: 15px">
<a href="#top" aria-current="page" style="color: #2E2D29; text-decoration: none; font-weight: 600; border-bottom: 2px solid #8C1515; padding-bottom: 2px">Ask</a>
<a href="#top" style="text-decoration: none">Method note</a>
</nav>
</div>
<div style="display: flex; flex-wrap: wrap; gap: 40px 48px; align-items: flex-start">
<form style="flex: 1 1 280px; max-width: 320px; margin: 0; background: #F7F3EA; padding: 24px; display: flex; flex-direction: column; gap: 18px; box-sizing: border-box">
<h2 style="margin: 0; font-family: 'Source Serif 4', Georgia, serif; font-weight: 600; font-size: 20px">Your question</h2>
<label style="display: flex; flex-direction: column; gap: 6px; font-size: 13px; font-weight: 600">About US power prices, demand, generation or projects<textarea rows="4" style="font: inherit; font-weight: 400; font-size: 15px; line-height: 1.45; color: #2E2D29; background: #FFFFFF; border: 1px solid #6B675F; border-radius: 2px; padding: 9px 10px; box-sizing: border-box; width: 100%; resize: vertical">What was the average real-time price at ERCOT's Houston hub over the last 7 days?</textarea></label>
<button type="button" style="font: inherit; font-size: 15px; font-weight: 600; color: #FFFFFF; background: #8C1515; border: 0; border-radius: 2px; min-height: 44px; padding: 10px 18px; cursor: pointer">Ask</button>
<div style="display: flex; flex-direction: column; border-top: 1px solid #D9D2C3">
<p style="margin: 0; padding: 12px 0 2px; font-size: 13px; font-weight: 600">Or start with one of these</p>
<button type="button" class="q">What was CAISO's highest hourly demand in the last 30 days, and when?</button>
<button type="button" class="q">By ERCOT's own count, how much electricity did its wind farms generate over the last 7 days?</button>
<button type="button" class="q">How much solar and wind power did CAISO curtail last month?</button>
<button type="button" class="q">How many megawatts of solar are waiting in ERCOT's interconnection queue?</button>
</div>
<p style="margin: 0; font-size: 13px; line-height: 1.5; color: #6B675F">Up to 20 questions a day on this link. An answer can take up to two minutes.</p>
</form>
<div style="flex: 999 1 560px; min-width: 0; display: flex; flex-direction: column; gap: 40px">
<section style="display: flex; flex-direction: column; gap: 18px; border-bottom: 1px solid #E3DED1; padding-bottom: 28px">
<div style="display: flex; flex-wrap: wrap; align-items: flex-end; gap: 16px 44px">
<p style="margin: 0; font-family: 'Source Serif 4', Georgia, serif; font-weight: 600; font-size: 76px; line-height: 1; color: #8C1515; white-space: nowrap">27.11 <span style="font-size: 20px; font-weight: 400; color: #2E2D29">USD per MWh</span></p>
<p style="margin: 0 0 6px; display: flex; flex-direction: column; gap: 2px"><span style="font-family: 'IBM Plex Mono', monospace; font-size: 22px">672</span><span style="font-size: 13px; color: #6B675F">fifteen-minute prices read</span></p>
<p style="margin: 0 0 6px; display: flex; flex-direction: column; gap: 2px"><span style="font-family: 'IBM Plex Mono', monospace; font-size: 22px">12 seconds</span><span style="font-size: 13px; color: #6B675F">to answer</span></p>
</div>
<p style="margin: 0; font-size: 16px; line-height: 1.5; max-width: 620px">The average real-time price at ERCOT's Houston hub from 27 November to 3 December 2026. No interval is missing. Today is left out because it is not complete.</p>
</section>
<section style="display: flex; flex-direction: column; gap: 10px">
<h2 style="margin: 0; font-family: 'Source Serif 4', Georgia, serif; font-weight: 600; font-size: 22px">Where the figure came from</h2>
<div style="overflow-x: auto">
<table style="font-size: 14px; min-width: 520px">
<thead>
<tr style="border-bottom: 1px solid #2E2D29; color: #6B675F; font-size: 12px">
<th scope="col" style="text-align: left; font-weight: 500; padding: 8px 12px 8px 0">What was read</th>
<th scope="col" style="text-align: right; font-weight: 500; padding: 8px 0 8px 12px">Value</th>
</tr>
</thead>
<tbody>
<tr style="border-bottom: 1px solid #E3DED1"><th scope="row" style="text-align: left; font-weight: 400; padding: 9px 12px 9px 0">Hub</th><td style="text-align: right; padding: 9px 0 9px 12px; font-family: 'IBM Plex Mono', monospace">HB_HOUSTON</td></tr>
<tr style="border-bottom: 1px solid #E3DED1"><th scope="row" style="text-align: left; font-weight: 400; padding: 9px 12px 9px 0">Days, in Central time</th><td style="text-align: right; padding: 9px 0 9px 12px; font-family: 'IBM Plex Mono', monospace">2026-11-27 to 2026-12-03</td></tr>
<tr style="border-bottom: 1px solid #E3DED1"><th scope="row" style="text-align: left; font-weight: 400; padding: 9px 12px 9px 0">Intervals read</th><td style="text-align: right; padding: 9px 0 9px 12px; font-family: 'IBM Plex Mono', monospace">672</td></tr>
<tr style="border-bottom: 1px solid #E3DED1"><th scope="row" style="text-align: left; font-weight: 400; padding: 9px 12px 9px 0">Intervals missing</th><td style="text-align: right; padding: 9px 0 9px 12px; font-family: 'IBM Plex Mono', monospace">0</td></tr>
<tr style="border-bottom: 1px solid #E3DED1"><th scope="row" style="text-align: left; font-weight: 600; padding: 9px 12px 9px 0">Mean of the 672</th><td style="text-align: right; padding: 9px 0 9px 12px; font-family: 'IBM Plex Mono', monospace; font-weight: 600">27.11</td></tr>
</tbody>
</table>
</div>
<p style="margin: 0; font-size: 12px; color: #6B675F">Source: ERCOT, real-time settlement point prices, as the warehouse holds them.</p>
</section>
<section style="display: flex; flex-direction: column; border-top: 1px solid #E3DED1">
<details style="border-bottom: 1px solid #E3DED1; padding: 12px 0"><summary style="font-size: 15px; font-weight: 500">The query behind the answer</summary></details>
<details style="border-bottom: 1px solid #E3DED1; padding: 12px 0"><summary style="font-size: 15px; font-weight: 500">What Ask can answer, and what it cannot</summary></details>
</section>
</div>
</div>
</main>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{"$preview":{"width":1280,"height":1100}}'>
class Component extends DCLogic {
renderVals() { return {}; }
}
</script>
</body>
</html>

````


## Research

````html
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Research: one finding a day, then the library</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;600&family=IBM+Plex+Sans:wght@400;500;600&family=Source+Serif+4:opsz,wght@8..60,400;8..60,600&display=swap">
<style>
body{margin:0;background:#FFFFFF}
a{color:#8C1515}a:hover{color:#5E0E0E}
summary{cursor:pointer}
table{border-collapse:collapse;width:100%}
.b{flex:1 1 0;min-width:0;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;gap:6px}
.b span:first-child{font-family:'IBM Plex Mono',monospace;font-size:12px;color:#2E2D29}
.b span:last-child{font-size:12px;color:#6B675F;white-space:nowrap}
.b div{width:100%;background:#2E2D29}
</style>
</helmet>
<div id="top" style="font-family: 'IBM Plex Sans', system-ui, sans-serif; color: #2E2D29; background: #FFFFFF; min-height: 100vh">
<header style="border-bottom: 1px solid #E3DED1">
<div style="max-width: 1120px; margin: 0 auto; padding: 14px 32px; display: flex; flex-wrap: wrap; align-items: center; gap: 12px 36px">
<a href="#top" style="display: flex; align-items: center; gap: 10px; text-decoration: none; color: #2E2D29">
<svg aria-hidden="true" width="26" height="26" viewBox="0 0 100 100"><rect x="10" y="13" width="80" height="17" rx="2.7" fill="#8C1515"/><rect x="10" y="41.5" width="56" height="17" rx="2.7" fill="#8C1515"/><rect x="10" y="70" width="80" height="17" rx="2.7" fill="#8C1515"/></svg>
<span style="font-family: 'Source Serif 4', Georgia, serif; font-weight: 600; font-size: 22px; letter-spacing: 0.02em">ERW</span>
</a>
<nav aria-label="Main" style="display: flex; flex-wrap: wrap; gap: 8px 26px; font-size: 15px">
<a href="#top" style="color: #2E2D29; text-decoration: none">Grid</a>
<a href="#top" style="color: #2E2D29; text-decoration: none">Datacenters</a>
<a href="#top" style="color: #2E2D29; text-decoration: none">Ask</a>
<a href="#top" aria-current="page" style="color: #2E2D29; text-decoration: none; font-weight: 600; border-bottom: 2px solid #8C1515; padding-bottom: 2px">Research</a>
<a href="#top" style="color: #2E2D29; text-decoration: none">Thesis Builder</a>
<a href="#top" style="color: #2E2D29; text-decoration: none">About</a>
</nav>
</div>
</header>
<main style="max-width: 1120px; margin: 0 auto; padding: 36px 32px 72px; display: flex; flex-direction: column; gap: 28px">
<div style="display: flex; flex-wrap: wrap; align-items: baseline; justify-content: space-between; gap: 12px 32px; border-bottom: 1px solid #E3DED1; padding-bottom: 18px">
<h1 style="margin: 0; font-family: 'Source Serif 4', Georgia, serif; font-weight: 600; font-size: 38px">Research</h1>
<nav aria-label="Views" style="display: flex; gap: 24px; font-size: 15px">
<a href="#top" aria-current="page" style="color: #2E2D29; text-decoration: none; font-weight: 600; border-bottom: 2px solid #8C1515; padding-bottom: 2px">Today</a>
<a href="#top" style="text-decoration: none">Library</a>
</nav>
</div>
<div style="display: flex; flex-wrap: wrap; gap: 40px 48px; align-items: flex-start">
<form style="flex: 1 1 280px; max-width: 320px; margin: 0; background: #F7F3EA; padding: 24px; display: flex; flex-direction: column; gap: 18px; box-sizing: border-box">
<h2 style="margin: 0; font-family: 'Source Serif 4', Georgia, serif; font-weight: 600; font-size: 20px">Find a finding</h2>
<label style="display: flex; flex-direction: column; gap: 6px; font-size: 13px; font-weight: 600">Topic<select style="font: inherit; font-weight: 400; font-size: 15px; color: #2E2D29; background: #FFFFFF; border: 1px solid #6B675F; border-radius: 2px; padding: 9px 10px; min-height: 44px; box-sizing: border-box; width: 100%"><option>Datacenters</option><option>Power prices</option><option>Fuel prices</option><option>All topics</option></select></label>
<label style="display: flex; flex-direction: column; gap: 6px; font-size: 13px; font-weight: 600">Grid<select style="font: inherit; font-weight: 400; font-size: 15px; color: #2E2D29; background: #FFFFFF; border: 1px solid #6B675F; border-radius: 2px; padding: 9px 10px; min-height: 44px; box-sizing: border-box; width: 100%"><option>All grids</option><option>ERCOT</option><option>CAISO</option><option>SPP</option></select></label>
<button type="button" style="font: inherit; font-size: 15px; font-weight: 600; color: #FFFFFF; background: #8C1515; border: 0; border-radius: 2px; min-height: 44px; padding: 10px 18px; cursor: pointer">Show</button>
<div style="display: flex; flex-direction: column; border-top: 1px solid #D9D2C3">
<details style="border-bottom: 1px solid #D9D2C3; padding: 11px 0"><summary style="font-size: 14px">Shown as: a chart</summary></details>
<details style="border-bottom: 1px solid #D9D2C3; padding: 11px 0"><summary style="font-size: 14px">Download: the data (CSV)</summary></details>
</div>
</form>
<div style="flex: 999 1 560px; min-width: 0; display: flex; flex-direction: column; gap: 40px">
<section style="display: flex; flex-direction: column; gap: 18px; border-bottom: 1px solid #E3DED1; padding-bottom: 28px">
<div style="display: flex; flex-wrap: wrap; align-items: flex-end; gap: 16px 44px">
<p style="margin: 0; font-family: 'Source Serif 4', Georgia, serif; font-weight: 600; font-size: 76px; line-height: 1; color: #8C1515; white-space: nowrap">49.7 <span style="font-size: 20px; font-weight: 400; color: #2E2D29">USD billion in 2025</span></p>
<p style="margin: 0 0 6px; display: flex; flex-direction: column; gap: 2px"><span style="font-family: 'IBM Plex Mono', monospace; font-size: 22px">1.8</span><span style="font-size: 13px; color: #6B675F">USD billion in 2014</span></p>
<p style="margin: 0 0 6px; display: flex; flex-direction: column; gap: 2px"><span style="font-family: 'IBM Plex Mono', monospace; font-size: 22px">34.8</span><span style="font-size: 13px; color: #6B675F">USD billion in 2024</span></p>
</div>
<p style="margin: 0; font-size: 16px; line-height: 1.5; max-width: 620px">Private datacenter construction put in place in the United States, in nominal dollars. The finding of 4 December 2026.</p>
</section>
<section style="display: flex; flex-direction: column; gap: 14px">
<h2 style="margin: 0; font-family: 'Source Serif 4', Georgia, serif; font-weight: 600; font-size: 22px">U.S. private datacenter construction, USD billion</h2>
<div style="position: relative; display: flex; align-items: flex-end; gap: 10px; height: 310px; border-bottom: 1px solid #2E2D29; padding-top: 8px">
<p style="position: absolute; left: 0; top: 0; margin: 0; max-width: 340px; font-size: 14px; line-height: 1.45; color: #2E2D29">Each bar is a year's sum of the monthly values. <span style="color: #8C1515; font-weight: 600">2025</span> is the latest year, and its last months are preliminary.</p>
<div class="b"><span>1.8</span><div style="height: 9px"></div><span>2014</span></div>
<div class="b"><span>2.7</span><div style="height: 13px"></div><span>2015</span></div>
<div class="b"><span>4.1</span><div style="height: 20px"></div><span>2016</span></div>
<div class="b"><span>4.7</span><div style="height: 23px"></div><span>2017</span></div>
<div class="b"><span>6.9</span><div style="height: 33px"></div><span>2018</span></div>
<div class="b"><span>8.5</span><div style="height: 41px"></div><span>2019</span></div>
<div class="b"><span>9.2</span><div style="height: 45px"></div><span>2020</span></div>
<div class="b"><span>9.9</span><div style="height: 48px"></div><span>2021</span></div>
<div class="b"><span>12.6</span><div style="height: 61px"></div><span>2022</span></div>
<div class="b"><span>20.0</span><div style="height: 96px"></div><span>2023</span></div>
<div class="b"><span>34.8</span><div style="height: 168px"></div><span>2024</span></div>
<div class="b"><span style="color: #8C1515; font-weight: 600">49.7</span><div style="height: 240px; background: #8C1515"></div><span>2025</span></div>
</div>
<p style="margin: 0; font-size: 12px; color: #6B675F">Source: U.S. Census Bureau, Value of Construction Put in Place (C30), private construction of datacenters. ERW table census_c30_construction_monthly, read 4 December 2026. <a href="#top">Data (CSV)</a></p>
</section>
<section style="display: flex; flex-direction: column; gap: 10px">
<h2 style="margin: 0; font-family: 'Source Serif 4', Georgia, serif; font-weight: 600; font-size: 22px">From the library</h2>
<div style="overflow-x: auto">
<table style="font-size: 14px; min-width: 640px">
<thead>
<tr style="border-bottom: 1px solid #2E2D29; color: #6B675F; font-size: 12px">
<th scope="col" style="text-align: left; font-weight: 500; padding: 8px 12px 8px 0">Finding</th>
<th scope="col" style="text-align: left; font-weight: 500; padding: 8px 12px">What is measured</th>
<th scope="col" style="text-align: right; font-weight: 500; padding: 8px 12px">2019</th>
<th scope="col" style="text-align: right; font-weight: 500; padding: 8px 0 8px 12px">2025</th>
</tr>
</thead>
<tbody>
<tr style="border-bottom: 1px solid #E3DED1"><th scope="row" style="text-align: left; font-weight: 600; padding: 11px 12px 11px 0"><a href="#top">Gas sets the price less often?</a></th><td style="padding: 11px 12px; color: #6B675F">ERCOT hours priced below a gas plant's fuel cost</td><td style="text-align: right; padding: 11px 12px; font-family: 'IBM Plex Mono', monospace">38.8%</td><td style="text-align: right; padding: 11px 0 11px 12px; font-family: 'IBM Plex Mono', monospace">40.9%</td></tr>
<tr style="border-bottom: 1px solid #E3DED1"><th scope="row" style="text-align: left; font-weight: 600; padding: 11px 12px 11px 0"><a href="#top">Negative prices march west</a></th><td style="padding: 11px 12px; color: #6B675F">Hours with a negative price in ERCOT's West zone</td><td style="text-align: right; padding: 11px 12px; font-family: 'IBM Plex Mono', monospace">308</td><td style="text-align: right; padding: 11px 0 11px 12px; font-family: 'IBM Plex Mono', monospace">638</td></tr>
<tr style="border-bottom: 1px solid #E3DED1"><th scope="row" style="text-align: left; font-weight: 600; padding: 11px 12px 11px 0"><a href="#top">The peak hour moved</a></th><td style="padding: 11px 12px; color: #6B675F">ERCOT days whose peak fell from 17:00 to 21:59</td><td style="text-align: right; padding: 11px 12px; font-family: 'IBM Plex Mono', monospace">24.9%</td><td style="text-align: right; padding: 11px 0 11px 12px; font-family: 'IBM Plex Mono', monospace">71.0%</td></tr>
</tbody>
</table>
</div>
<p style="margin: 0; font-size: 12px; color: #6B675F">Each opens with its chart, its data and its method.</p>
</section>
<section style="display: flex; flex-direction: column; border-top: 1px solid #E3DED1">
<details style="border-bottom: 1px solid #E3DED1; padding: 12px 0"><summary style="font-size: 15px; font-weight: 500">How a finding is checked before it is shown</summary></details>
<details style="border-bottom: 1px solid #E3DED1; padding: 12px 0"><summary style="font-size: 15px; font-weight: 500">Method</summary></details>
</section>
</div>
</div>
</main>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{"$preview":{"width":1280,"height":1400}}'>
class Component extends DCLogic {
renderVals() { return {}; }
}
</script>
</body>
</html>

````


## Data

````html
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Data and methods: find a table left, its sources right</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;600&family=IBM+Plex+Sans:wght@400;500;600&family=Source+Serif+4:opsz,wght@8..60,400;8..60,600&display=swap">
<style>
body{margin:0;background:#FFFFFF}
a{color:#8C1515}a:hover{color:#5E0E0E}
summary{cursor:pointer}
table{border-collapse:collapse;width:100%}
</style>
</helmet>
<div id="top" style="font-family: 'IBM Plex Sans', system-ui, sans-serif; color: #2E2D29; background: #FFFFFF; min-height: 100vh">
<header style="border-bottom: 1px solid #E3DED1">
<div style="max-width: 1120px; margin: 0 auto; padding: 14px 32px; display: flex; flex-wrap: wrap; align-items: center; gap: 12px 36px">
<a href="#top" style="display: flex; align-items: center; gap: 10px; text-decoration: none; color: #2E2D29">
<svg aria-hidden="true" width="26" height="26" viewBox="0 0 100 100"><rect x="10" y="13" width="80" height="17" rx="2.7" fill="#8C1515"/><rect x="10" y="41.5" width="56" height="17" rx="2.7" fill="#8C1515"/><rect x="10" y="70" width="80" height="17" rx="2.7" fill="#8C1515"/></svg>
<span style="font-family: 'Source Serif 4', Georgia, serif; font-weight: 600; font-size: 22px; letter-spacing: 0.02em">ERW</span>
</a>
<nav aria-label="Main" style="display: flex; flex-wrap: wrap; gap: 8px 26px; font-size: 15px">
<a href="#top" style="color: #2E2D29; text-decoration: none">Grid</a>
<a href="#top" style="color: #2E2D29; text-decoration: none">Datacenters</a>
<a href="#top" style="color: #2E2D29; text-decoration: none">Ask</a>
<a href="#top" style="color: #2E2D29; text-decoration: none">Research</a>
<a href="#top" style="color: #2E2D29; text-decoration: none">Thesis Builder</a>
<a href="#top" aria-current="page" style="color: #2E2D29; text-decoration: none; font-weight: 600; border-bottom: 2px solid #8C1515; padding-bottom: 2px">About</a>
</nav>
</div>
</header>
<main style="max-width: 1120px; margin: 0 auto; padding: 36px 32px 72px; display: flex; flex-direction: column; gap: 28px">
<div style="display: flex; flex-wrap: wrap; align-items: baseline; justify-content: space-between; gap: 12px 32px; border-bottom: 1px solid #E3DED1; padding-bottom: 18px">
<h1 style="margin: 0; font-family: 'Source Serif 4', Georgia, serif; font-weight: 600; font-size: 38px">Data and methods</h1>
<nav aria-label="Views" style="display: flex; gap: 24px; font-size: 15px">
<a href="#top" style="text-decoration: none">About</a>
<a href="#top" aria-current="page" style="color: #2E2D29; text-decoration: none; font-weight: 600; border-bottom: 2px solid #8C1515; padding-bottom: 2px">Data and methods</a>
<a href="#top" style="text-decoration: none">Terms</a>
</nav>
</div>
<div style="display: flex; flex-wrap: wrap; gap: 40px 48px; align-items: flex-start">
<form style="flex: 1 1 280px; max-width: 320px; margin: 0; background: #F7F3EA; padding: 24px; display: flex; flex-direction: column; gap: 18px; box-sizing: border-box">
<h2 style="margin: 0; font-family: 'Source Serif 4', Georgia, serif; font-weight: 600; font-size: 20px">Find a table</h2>
<label style="display: flex; flex-direction: column; gap: 6px; font-size: 13px; font-weight: 600">Read by<select style="font: inherit; font-weight: 400; font-size: 15px; color: #2E2D29; background: #FFFFFF; border: 1px solid #6B675F; border-radius: 2px; padding: 9px 10px; min-height: 44px; box-sizing: border-box; width: 100%"><option>Datacenters</option><option>The grid</option><option>Any tool</option></select></label>
<label style="display: flex; flex-direction: column; gap: 6px; font-size: 13px; font-weight: 600">Table or publisher<input type="search" placeholder="ercot" style="font: inherit; font-weight: 400; font-size: 15px; color: #2E2D29; background: #FFFFFF; border: 1px solid #6B675F; border-radius: 2px; padding: 9px 10px; min-height: 44px; box-sizing: border-box; width: 100%"></label>
<button type="button" style="font: inherit; font-size: 15px; font-weight: 600; color: #FFFFFF; background: #8C1515; border: 0; border-radius: 2px; min-height: 44px; padding: 10px 18px; cursor: pointer">Show</button>
<div style="display: flex; flex-direction: column; border-top: 1px solid #D9D2C3">
<details style="border-bottom: 1px solid #D9D2C3; padding: 11px 0"><summary style="font-size: 14px">License: public tables only</summary></details>
<details style="border-bottom: 1px solid #D9D2C3; padding: 11px 0"><summary style="font-size: 14px">Every publisher, A to Z</summary></details>
</div>
</form>
<div style="flex: 999 1 560px; min-width: 0; display: flex; flex-direction: column; gap: 40px">
<section style="display: flex; flex-direction: column; gap: 18px; border-bottom: 1px solid #E3DED1; padding-bottom: 28px">
<div style="display: flex; flex-wrap: wrap; align-items: flex-end; gap: 16px 44px">
<p style="margin: 0; font-family: 'Source Serif 4', Georgia, serif; font-weight: 600; font-size: 76px; line-height: 1; color: #8C1515; white-space: nowrap">586 <span style="font-size: 20px; font-weight: 400; color: #2E2D29">source reports</span></p>
<p style="margin: 0 0 6px; display: flex; flex-direction: column; gap: 2px"><span style="font-family: 'IBM Plex Mono', monospace; font-size: 22px">107</span><span style="font-size: 13px; color: #6B675F">public tables</span></p>
<p style="margin: 0 0 6px; display: flex; flex-direction: column; gap: 2px"><span style="font-family: 'IBM Plex Mono', monospace; font-size: 22px">20,454,249</span><span style="font-size: 13px; color: #6B675F">rows</span></p>
</div>
<p style="margin: 0; font-size: 16px; line-height: 1.5; max-width: 620px">Every public table, the publisher it comes from, and how each tool computes what it shows. Below: the four tables behind the Datacenters page.</p>
</section>
<section style="display: flex; flex-direction: column; gap: 10px">
<h2 style="margin: 0; font-family: 'Source Serif 4', Georgia, serif; font-weight: 600; font-size: 22px">What Datacenters reads, and where it comes from</h2>
<div style="overflow-x: auto">
<table style="font-size: 14px; min-width: 640px">
<thead>
<tr style="border-bottom: 1px solid #2E2D29; color: #6B675F; font-size: 12px">
<th scope="col" style="text-align: left; font-weight: 500; padding: 8px 12px 8px 0">Table</th>
<th scope="col" style="text-align: left; font-weight: 500; padding: 8px 12px">Publisher and report</th>
<th scope="col" style="text-align: left; font-weight: 500; padding: 8px 0 8px 12px">Kind</th>
</tr>
</thead>
<tbody>
<tr style="border-bottom: 1px solid #E3DED1"><th scope="row" style="text-align: left; font-weight: 400; padding: 10px 12px 10px 0; font-family: 'IBM Plex Mono', monospace; font-size: 13px"><a href="#top">ercot_zone_prices_history</a></th><td style="padding: 10px 12px">Electric Reliability Council of Texas (ERCOT). Historical DAM and RTM Load Zone and Hub Prices</td><td style="padding: 10px 0 10px 12px; color: #6B675F">Source</td></tr>
<tr style="border-bottom: 1px solid #E3DED1"><th scope="row" style="text-align: left; font-weight: 400; padding: 10px 12px 10px 0; font-family: 'IBM Plex Mono', monospace; font-size: 13px"><a href="#top">cost_of_power_monthly</a></th><td style="padding: 10px 12px">Energy Research Warehouse. Load-weighted wholesale prices by month</td><td style="padding: 10px 0 10px 12px; color: #6B675F">Derived</td></tr>
<tr style="border-bottom: 1px solid #E3DED1"><th scope="row" style="text-align: left; font-weight: 400; padding: 10px 12px 10px 0; font-family: 'IBM Plex Mono', monospace; font-size: 13px"><a href="#top">cost_of_power_hourly_profile</a></th><td style="padding: 10px 12px">Energy Research Warehouse. Hour-of-day price profiles</td><td style="padding: 10px 0 10px 12px; color: #6B675F">Derived</td></tr>
<tr style="border-bottom: 1px solid #E3DED1"><th scope="row" style="text-align: left; font-weight: 400; padding: 10px 12px 10px 0; font-family: 'IBM Plex Mono', monospace; font-size: 13px"><a href="#top">cost_of_power_carbon</a></th><td style="padding: 10px 12px">Energy Research Warehouse. Carbon carried by the power a load buys</td><td style="padding: 10px 0 10px 12px; color: #6B675F">Derived</td></tr>
</tbody>
</table>
</div>
<p style="margin: 0; font-size: 12px; color: #6B675F">A source table holds a publisher's own figures in the ERW's shape. A derived table is computed from source tables, and its method note says how.</p>
</section>
<section style="display: flex; flex-direction: column; gap: 10px">
<h2 style="margin: 0; font-family: 'Source Serif 4', Georgia, serif; font-weight: 600; font-size: 22px">How each tool computes what it shows</h2>
<ul style="margin: 0; padding: 0; list-style: none; display: flex; flex-direction: column; border-top: 1px solid #2E2D29; font-size: 15px">
<li style="border-bottom: 1px solid #E3DED1; padding: 11px 0"><a href="#top">Datacenters: the cost of power for a load</a></li>
<li style="border-bottom: 1px solid #E3DED1; padding: 11px 0"><a href="#top">The grid: demand, mix, trade and carbon by hour</a></li>
<li style="border-bottom: 1px solid #E3DED1; padding: 11px 0"><a href="#top">Ask: how a question becomes a query</a></li>
<li style="border-bottom: 1px solid #E3DED1; padding: 11px 0"><a href="#top">Research: how a finding is checked</a></li>
<li style="border-bottom: 1px solid #E3DED1; padding: 11px 0"><a href="#top">Thesis Builder: how a report is written and cited</a></li>
</ul>
</section>
<section style="display: flex; flex-direction: column; border-top: 1px solid #E3DED1">
<details style="border-bottom: 1px solid #E3DED1; padding: 12px 0"><summary style="font-size: 15px; font-weight: 500">Every publisher, A to Z</summary></details>
<details style="border-bottom: 1px solid #E3DED1; padding: 12px 0"><summary style="font-size: 15px; font-weight: 500">Licenses and access</summary></details>
<details style="border-bottom: 1px solid #E3DED1; padding: 12px 0"><summary style="font-size: 15px; font-weight: 500">The data standard and the data dictionary</summary></details>
</section>
</div>
</div>
</main>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{"$preview":{"width":1280,"height":1340}}'>
class Component extends DCLogic {
renderVals() { return {}; }
}
</script>
</body>
</html>

````


## AllGrids

````html
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Datacenters, All grids: the load left, every priced hub right</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;600&family=IBM+Plex+Sans:wght@400;500;600&family=Source+Serif+4:opsz,wght@8..60,400;8..60,600&display=swap">
<style>
body{margin:0;background:#FFFFFF}
a{color:#8C1515}a:hover{color:#5E0E0E}
summary{cursor:pointer}
table{border-collapse:collapse;width:100%}
.r td,.r th{padding:8px 12px;border-bottom:1px solid #E3DED1}
.r th{text-align:left;font-weight:400;padding-left:0}
.r .n{text-align:right;font-family:'IBM Plex Mono',monospace}
.r .g{color:#6B675F}
</style>
</helmet>
<div id="top" style="font-family: 'IBM Plex Sans', system-ui, sans-serif; color: #2E2D29; background: #FFFFFF; min-height: 100vh">
<header style="border-bottom: 1px solid #E3DED1">
<div style="max-width: 1120px; margin: 0 auto; padding: 14px 32px; display: flex; flex-wrap: wrap; align-items: center; gap: 12px 36px">
<a href="#top" style="display: flex; align-items: center; gap: 10px; text-decoration: none; color: #2E2D29">
<svg aria-hidden="true" width="26" height="26" viewBox="0 0 100 100"><rect x="10" y="13" width="80" height="17" rx="2.7" fill="#8C1515"/><rect x="10" y="41.5" width="56" height="17" rx="2.7" fill="#8C1515"/><rect x="10" y="70" width="80" height="17" rx="2.7" fill="#8C1515"/></svg>
<span style="font-family: 'Source Serif 4', Georgia, serif; font-weight: 600; font-size: 22px; letter-spacing: 0.02em">ERW</span>
</a>
<nav aria-label="Main" style="display: flex; flex-wrap: wrap; gap: 8px 26px; font-size: 15px">
<a href="#top" style="color: #2E2D29; text-decoration: none">Grid</a>
<a href="#top" aria-current="page" style="color: #2E2D29; text-decoration: none; font-weight: 600; border-bottom: 2px solid #8C1515; padding-bottom: 2px">Datacenters</a>
<a href="#top" style="color: #2E2D29; text-decoration: none">Ask</a>
<a href="#top" style="color: #2E2D29; text-decoration: none">Research</a>
<a href="#top" style="color: #2E2D29; text-decoration: none">Thesis Builder</a>
<a href="#top" style="color: #2E2D29; text-decoration: none">About</a>
</nav>
</div>
</header>
<main style="max-width: 1120px; margin: 0 auto; padding: 36px 32px 72px; display: flex; flex-direction: column; gap: 28px">
<div style="display: flex; flex-wrap: wrap; align-items: baseline; justify-content: space-between; gap: 12px 32px; border-bottom: 1px solid #E3DED1; padding-bottom: 18px">
<h1 style="margin: 0; font-family: 'Source Serif 4', Georgia, serif; font-weight: 600; font-size: 38px">Datacenters</h1>
<nav aria-label="Views" style="display: flex; gap: 24px; font-size: 15px">
<a href="#top" style="text-decoration: none">Your load</a>
<a href="#top" aria-current="page" style="color: #2E2D29; text-decoration: none; font-weight: 600; border-bottom: 2px solid #8C1515; padding-bottom: 2px">All grids</a>
</nav>
</div>
<div style="display: flex; flex-wrap: wrap; gap: 40px 48px; align-items: flex-start">
<form style="flex: 1 1 280px; max-width: 320px; margin: 0; background: #F7F3EA; padding: 24px; display: flex; flex-direction: column; gap: 18px; box-sizing: border-box">
<h2 style="margin: 0; font-family: 'Source Serif 4', Georgia, serif; font-weight: 600; font-size: 20px">Your load</h2>
<label style="display: flex; flex-direction: column; gap: 6px; font-size: 13px; font-weight: 600">Profile<select style="font: inherit; font-weight: 400; font-size: 15px; color: #2E2D29; background: #FFFFFF; border: 1px solid #6B675F; border-radius: 2px; padding: 9px 10px; min-height: 44px; box-sizing: border-box; width: 100%"><option>Datacenter</option><option>Flexible</option><option>Electrolyzer</option><option>Industry</option></select></label>
<label style="display: flex; flex-direction: column; gap: 6px; font-size: 13px; font-weight: 600">Size, MW<input type="text" inputmode="numeric" value="100" style="font: inherit; font-weight: 400; font-size: 15px; color: #2E2D29; background: #FFFFFF; border: 1px solid #6B675F; border-radius: 2px; padding: 9px 10px; min-height: 44px; box-sizing: border-box; width: 100%; font-family: 'IBM Plex Mono', monospace"></label>
<label style="display: flex; flex-direction: column; gap: 6px; font-size: 13px; font-weight: 600">Load factor<input type="text" inputmode="decimal" value="0.90" style="font: inherit; font-weight: 400; font-size: 15px; color: #2E2D29; background: #FFFFFF; border: 1px solid #6B675F; border-radius: 2px; padding: 9px 10px; min-height: 44px; box-sizing: border-box; width: 100%; font-family: 'IBM Plex Mono', monospace"></label>
<label style="display: flex; flex-direction: column; gap: 6px; font-size: 13px; font-weight: 600">Sort by<select style="font: inherit; font-weight: 400; font-size: 15px; color: #2E2D29; background: #FFFFFF; border: 1px solid #6B675F; border-radius: 2px; padding: 9px 10px; min-height: 44px; box-sizing: border-box; width: 100%"><option>Grid, then name</option><option>Day-ahead, lowest first</option><option>Real time, lowest first</option></select></label>
<button type="button" style="font: inherit; font-size: 15px; font-weight: 600; color: #FFFFFF; background: #8C1515; border: 0; border-radius: 2px; min-height: 44px; padding: 10px 18px; cursor: pointer">Show</button>
<div style="display: flex; flex-direction: column; border-top: 1px solid #D9D2C3">
<details style="border-bottom: 1px solid #D9D2C3; padding: 11px 0"><summary style="font-size: 14px">Two rows side by side: none chosen</summary></details>
<details style="border-bottom: 1px solid #D9D2C3; padding: 11px 0"><summary style="font-size: 14px">ERCOT nodes: 873 more rows</summary></details>
</div>
</form>
<div style="flex: 999 1 560px; min-width: 0; display: flex; flex-direction: column; gap: 40px">
<section style="display: flex; flex-direction: column; gap: 18px; border-bottom: 1px solid #E3DED1; padding-bottom: 28px">
<div style="display: flex; flex-wrap: wrap; align-items: flex-end; gap: 16px 44px">
<p style="margin: 0; font-family: 'Source Serif 4', Georgia, serif; font-weight: 600; font-size: 76px; line-height: 1; color: #8C1515; white-space: nowrap">19 <span style="font-size: 20px; font-weight: 400; color: #2E2D29">hubs and load zones priced</span></p>
<p style="margin: 0 0 6px; display: flex; flex-direction: column; gap: 2px"><span style="font-family: 'IBM Plex Mono', monospace; font-size: 22px">3 of 7</span><span style="font-size: 13px; color: #6B675F">grids priced</span></p>
<p style="margin: 0 0 6px; display: flex; flex-direction: column; gap: 2px"><span style="font-family: 'IBM Plex Mono', monospace; font-size: 22px">48</span><span style="font-size: 13px; color: #6B675F">rows in all</span></p>
</div>
<p style="margin: 0; font-size: 16px; line-height: 1.5; max-width: 620px">A 100 MW datacenter load at a load factor of 0.90 that never curtails, priced in ERCOT, CAISO and SPP. Wholesale energy and transmission, before delivery and fees. The other four grids are held and show no price.</p>
</section>
<section style="display: flex; flex-direction: column; gap: 10px">
<h2 style="margin: 0; font-family: 'Source Serif 4', Georgia, serif; font-weight: 600; font-size: 22px">Price by hub and load zone, USD per MWh</h2>
<div style="overflow-x: auto">
<table class="r" style="font-size: 14px; min-width: 640px">
<thead>
<tr style="color: #6B675F; font-size: 12px">
<th scope="col" style="font-weight: 500; border-bottom: 1px solid #2E2D29">Grid</th>
<th scope="col" style="font-weight: 500; border-bottom: 1px solid #2E2D29; padding-left: 12px">Hub or load zone</th>
<th scope="col" style="font-weight: 500; border-bottom: 1px solid #2E2D29; text-align: right">Day-ahead</th>
<th scope="col" style="font-weight: 500; border-bottom: 1px solid #2E2D29; text-align: right">Real time</th>
<th scope="col" style="font-weight: 500; border-bottom: 1px solid #2E2D29; text-align: right">Transmission</th>
</tr>
</thead>
<tbody>
<tr><th scope="row">CAISO</th><td>TH_NP15_GEN-APND, hub</td><td class="n">34.11</td><td class="n">33.16</td><td class="n g">licensed source needed</td></tr>
<tr><th scope="row">CAISO</th><td>TH_SP15_GEN-APND, hub</td><td class="n">30.27</td><td class="n">29.72</td><td class="n g">not held</td></tr>
<tr><th scope="row">CAISO</th><td>TH_ZP26_GEN-APND, hub</td><td class="n">30.30</td><td class="n">28.98</td><td class="n g">licensed source needed</td></tr>
<tr><th scope="row">ERCOT</th><td>HB_BUSAVG, hub</td><td class="n">34.70</td><td class="n">32.66</td><td class="n">8.62</td></tr>
<tr><th scope="row">ERCOT</th><td>HB_HOUSTON, hub</td><td class="n">35.61</td><td class="n">33.33</td><td class="n">8.62</td></tr>
<tr><th scope="row">ERCOT</th><td>HB_HUBAVG, hub</td><td class="n">34.59</td><td class="n">32.51</td><td class="n">8.62</td></tr>
<tr><th scope="row">ERCOT</th><td>HB_NORTH, hub</td><td class="n">34.77</td><td class="n">32.79</td><td class="n">8.62</td></tr>
<tr><th scope="row">ERCOT</th><td>HB_SOUTH, hub</td><td class="n">34.77</td><td class="n">32.86</td><td class="n">8.62</td></tr>
<tr><th scope="row">ERCOT</th><td>HB_WEST, hub</td><td class="n">33.21</td><td class="n">31.04</td><td class="n">8.62</td></tr>
<tr><th scope="row">ERCOT</th><td>LZ_AEN, Austin Energy load zone</td><td class="n">39.01</td><td class="n g"></td><td class="n">8.62</td></tr>
<tr><th scope="row">ERCOT</th><td>LZ_CPS, CPS Energy load zone</td><td class="n">38.99</td><td class="n g"></td><td class="n">8.62</td></tr>
<tr><th scope="row">ERCOT</th><td>LZ_HOUSTON, Houston load zone</td><td class="n">35.91</td><td class="n">34.02</td><td class="n">8.62</td></tr>
<tr><th scope="row">ERCOT</th><td>LZ_LCRA, Lower Colorado River Authority load zone</td><td class="n">38.64</td><td class="n g"></td><td class="n">8.62</td></tr>
<tr style="background: #F7F3EA"><th scope="row" style="font-weight: 600">ERCOT</th><td style="font-weight: 600">LZ_NORTH, North load zone</td><td class="n">35.70</td><td class="n" style="font-weight: 600">34.07</td><td class="n">8.62</td></tr>
<tr><th scope="row">ERCOT</th><td>LZ_RAYBN, Rayburn load zone</td><td class="n">35.98</td><td class="n g"></td><td class="n">8.62</td></tr>
<tr><th scope="row">ERCOT</th><td>LZ_SOUTH, South load zone</td><td class="n">34.87</td><td class="n">34.17</td><td class="n">8.62</td></tr>
<tr><th scope="row">ERCOT</th><td>LZ_WEST, West load zone</td><td class="n">37.21</td><td class="n">35.35</td><td class="n">8.62</td></tr>
</tbody>
</table>
</div>
<p style="margin: 0; font-size: 12px; color: #6B675F">17 of 48 rows: CAISO and ERCOT. SPP's two hubs and the 29 held rows follow. The marked row is the one Your load opens on. <a href="#top">Download all 48 rows (CSV)</a></p>
<p style="margin: 0; font-size: 12px; color: #6B675F">Source: ERCOT and CAISO day-ahead and real-time prices; Public Utility Commission of Texas, wholesale transmission rates.</p>
</section>
<section style="display: flex; flex-direction: column; border-top: 1px solid #E3DED1">
<details style="border-bottom: 1px solid #E3DED1; padding: 12px 0"><summary style="font-size: 15px; font-weight: 500">Time to connect, headroom and carbon for each row</summary></details>
<details style="border-bottom: 1px solid #E3DED1; padding: 12px 0"><summary style="font-size: 15px; font-weight: 500">Large-load rules, utility by utility</summary></details>
<details style="border-bottom: 1px solid #E3DED1; padding: 12px 0"><summary style="font-size: 15px; font-weight: 500">What changed in the last 90 days</summary></details>
<details style="border-bottom: 1px solid #E3DED1; padding: 12px 0"><summary style="font-size: 15px; font-weight: 500">Method, and every number step by step</summary></details>
</section>
</div>
</div>
</main>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{"$preview":{"width":1280,"height":1600}}'>
class Component extends DCLogic {
renderVals() { return {}; }
}
</script>
</body>
</html>

````


## Datacenters

````html
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Datacenters: inputs left, answer right</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;600&family=IBM+Plex+Sans:wght@400;500;600&family=Source+Serif+4:opsz,wght@8..60,400;8..60,600&display=swap">
<style>
body{margin:0;background:#FFFFFF}
a{color:#8C1515}a:hover{color:#5E0E0E}
.hatch{background:repeating-linear-gradient(135deg,#2E2D29 0 3px,#FFFFFF 3px 7px);outline:1px solid #2E2D29;outline-offset:-1px}
.field{font:inherit;color:#2E2D29;background:transparent;border:0;border-bottom:2px solid #8C1515;padding:0 2px 2px;border-radius:0}
summary{cursor:pointer}
table{border-collapse:collapse;width:100%}
</style>
</helmet>
<div id="top" style="font-family: 'IBM Plex Sans', system-ui, sans-serif; color: #2E2D29; background: #FFFFFF; min-height: 100vh">
<header style="border-bottom: 1px solid #E3DED1">
<div style="max-width: 1120px; margin: 0 auto; padding: 14px 32px; display: flex; flex-wrap: wrap; align-items: center; gap: 12px 36px">
<a href="#top" style="display: flex; align-items: center; gap: 10px; text-decoration: none; color: #2E2D29">
<svg aria-hidden="true" width="26" height="26" viewBox="0 0 100 100"><rect x="10" y="13" width="80" height="17" rx="2.7" fill="#8C1515"/><rect x="10" y="41.5" width="56" height="17" rx="2.7" fill="#8C1515"/><rect x="10" y="70" width="80" height="17" rx="2.7" fill="#8C1515"/></svg>
<span style="font-family: 'Source Serif 4', Georgia, serif; font-weight: 600; font-size: 22px; letter-spacing: 0.02em">ERW</span>
</a>
<nav aria-label="Main" style="display: flex; flex-wrap: wrap; gap: 8px 26px; font-size: 15px">
<a href="#top" style="color: #2E2D29; text-decoration: none">Grid</a>
<a href="#top" aria-current="page" style="color: #2E2D29; text-decoration: none; font-weight: 600; border-bottom: 2px solid #8C1515; padding-bottom: 2px">Datacenters</a>
<a href="#top" style="color: #2E2D29; text-decoration: none">Ask</a>
<a href="#top" style="color: #2E2D29; text-decoration: none">Research</a>
<a href="#top" style="color: #2E2D29; text-decoration: none">Thesis Builder</a>
<a href="#top" style="color: #2E2D29; text-decoration: none">About</a>
</nav>
</div>
</header>
<main style="max-width: 1120px; margin: 0 auto; padding: 36px 32px 72px; display: flex; flex-direction: column; gap: 28px">
<div style="display: flex; flex-wrap: wrap; align-items: baseline; justify-content: space-between; gap: 12px 32px; border-bottom: 1px solid #E3DED1; padding-bottom: 18px">
<h1 style="margin: 0; font-family: 'Source Serif 4', Georgia, serif; font-weight: 600; font-size: 38px">Datacenters</h1>
<nav aria-label="Views" style="display: flex; gap: 24px; font-size: 15px">
<a href="#top" aria-current="page" style="color: #2E2D29; text-decoration: none; font-weight: 600; border-bottom: 2px solid #8C1515; padding-bottom: 2px">Your load</a>
<a href="#top" style="text-decoration: none">All grids</a>
</nav>
</div>
<div style="display: flex; flex-wrap: wrap; gap: 40px 48px; align-items: flex-start">
<form style="flex: 1 1 280px; max-width: 320px; margin: 0; background: #F7F3EA; padding: 24px; display: flex; flex-direction: column; gap: 18px; box-sizing: border-box">
<h2 style="margin: 0; font-family: 'Source Serif 4', Georgia, serif; font-weight: 600; font-size: 20px">Your load</h2>
<label style="display: flex; flex-direction: column; gap: 6px; font-size: 13px; font-weight: 600">Grid<select style="font: inherit; font-weight: 400; font-size: 15px; color: #2E2D29; background: #FFFFFF; border: 1px solid #6B675F; border-radius: 2px; padding: 9px 10px; min-height: 44px; box-sizing: border-box; width: 100%"><option>ERCOT</option><option>CAISO</option><option>SPP</option></select></label>
<label style="display: flex; flex-direction: column; gap: 6px; font-size: 13px; font-weight: 600">Region<select style="font: inherit; font-weight: 400; font-size: 15px; color: #2E2D29; background: #FFFFFF; border: 1px solid #6B675F; border-radius: 2px; padding: 9px 10px; min-height: 44px; box-sizing: border-box; width: 100%"><option>LZ_NORTH</option><option>LZ_HOUSTON</option><option>LZ_WEST</option></select></label>
<label style="display: flex; flex-direction: column; gap: 6px; font-size: 13px; font-weight: 600">Size, MW<input type="text" inputmode="numeric" value="100" style="font: inherit; font-weight: 400; font-size: 15px; color: #2E2D29; background: #FFFFFF; border: 1px solid #6B675F; border-radius: 2px; padding: 9px 10px; min-height: 44px; box-sizing: border-box; width: 100%; font-family: 'IBM Plex Mono', monospace"></label>
<label style="display: flex; flex-direction: column; gap: 6px; font-size: 13px; font-weight: 600">How it runs<select style="font: inherit; font-weight: 400; font-size: 15px; color: #2E2D29; background: #FFFFFF; border: 1px solid #6B675F; border-radius: 2px; padding: 9px 10px; min-height: 44px; box-sizing: border-box; width: 100%"><option>Flat: the same in every hour</option><option>Flexible: off in the most expensive hours</option><option>Flexible: off in a share of hours</option><option>Shifting: energy moved to cheap hours</option></select></label>
<label style="display: flex; flex-direction: column; gap: 6px; font-size: 13px; font-weight: 600">How it buys<select style="font: inherit; font-weight: 400; font-size: 15px; color: #2E2D29; background: #FFFFFF; border: 1px solid #6B675F; border-radius: 2px; padding: 9px 10px; min-height: 44px; box-sizing: border-box; width: 100%"><option>Real time</option><option>Day-ahead</option></select></label>
<button type="button" style="font: inherit; font-size: 15px; font-weight: 600; color: #FFFFFF; background: #8C1515; border: 0; border-radius: 2px; min-height: 44px; padding: 10px 18px; cursor: pointer">Show</button>
<div style="display: flex; flex-direction: column; border-top: 1px solid #D9D2C3">
<details style="border-bottom: 1px solid #D9D2C3; padding: 11px 0"><summary style="font-size: 14px">Price years: the last twelve months</summary></details>
<details style="border-bottom: 1px solid #D9D2C3; padding: 11px 0"><summary style="font-size: 14px">Four summer peaks: not counted</summary></details>
<details style="border-bottom: 1px solid #D9D2C3; padding: 11px 0"><summary style="font-size: 14px">Power per GPU: 1.275 kW, overhead 1.56</summary></details>
</div>
</form>
<div style="flex: 999 1 560px; min-width: 0; display: flex; flex-direction: column; gap: 40px">
<section style="display: flex; flex-direction: column; gap: 18px; border-bottom: 1px solid #E3DED1; padding-bottom: 28px">
<div style="display: flex; flex-wrap: wrap; align-items: flex-end; gap: 16px 44px">
<p style="margin: 0; font-family: 'Source Serif 4', Georgia, serif; font-weight: 600; font-size: 76px; line-height: 1; color: #8C1515; white-space: nowrap">34.07 <span style="font-size: 20px; font-weight: 400; color: #2E2D29">USD per MWh</span></p>
<p style="margin: 0 0 6px; display: flex; flex-direction: column; gap: 2px"><span style="font-family: 'IBM Plex Mono', monospace; font-size: 22px">29.85 million</span><span style="font-size: 13px; color: #6B675F">USD for the twelve months</span></p>
<p style="margin: 0 0 6px; display: flex; flex-direction: column; gap: 2px"><span style="font-family: 'IBM Plex Mono', monospace; font-size: 22px">0.0678</span><span style="font-size: 13px; color: #6B675F">USD per GPU-hour, power alone</span></p>
</div>
<p style="margin: 0; font-size: 16px; line-height: 1.5; max-width: 620px">A flat 100 MW load at LZ_NORTH in ERCOT, buying real time, from November 2025 to October 2026.</p>
</section>
<section style="display: flex; flex-direction: column; gap: 14px">
<h2 style="margin: 0; font-family: 'Source Serif 4', Georgia, serif; font-weight: 600; font-size: 22px">Cost by year, USD per MWh</h2>
<div style="position: relative; display: flex; align-items: flex-end; gap: 10px; height: 280px; border-bottom: 1px solid #2E2D29; padding-top: 8px">
<p style="position: absolute; left: 0; top: 0; margin: 0; max-width: 280px; font-size: 14px; line-height: 1.45; color: #2E2D29">Winter Storm Uri set 2021 apart. <span style="color: #8C1515; font-weight: 600">2025</span> is the last full year.</p>
<div style="flex: 1 1 0; min-width: 0; display: flex; flex-direction: column; align-items: center; justify-content: flex-end; gap: 6px"><span style="font-family: 'IBM Plex Mono', monospace; font-size: 12px; color: #2E2D29; font-weight: 400">24.04</span><div style="width: 100%; height: 35px; background: #2E2D29"></div><span style="font-size: 12px; color: #6B675F; white-space: nowrap">2015</span></div>
<div style="flex: 1 1 0; min-width: 0; display: flex; flex-direction: column; align-items: center; justify-content: flex-end; gap: 6px"><span style="font-family: 'IBM Plex Mono', monospace; font-size: 12px; color: #2E2D29; font-weight: 400">21.68</span><div style="width: 100%; height: 32px; background: #2E2D29"></div><span style="font-size: 12px; color: #6B675F; white-space: nowrap">2016</span></div>
<div style="flex: 1 1 0; min-width: 0; display: flex; flex-direction: column; align-items: center; justify-content: flex-end; gap: 6px"><span style="font-family: 'IBM Plex Mono', monospace; font-size: 12px; color: #2E2D29; font-weight: 400">23.88</span><div style="width: 100%; height: 35px; background: #2E2D29"></div><span style="font-size: 12px; color: #6B675F; white-space: nowrap">2017</span></div>
<div style="flex: 1 1 0; min-width: 0; display: flex; flex-direction: column; align-items: center; justify-content: flex-end; gap: 6px"><span style="font-family: 'IBM Plex Mono', monospace; font-size: 12px; color: #2E2D29; font-weight: 400">30.82</span><div style="width: 100%; height: 45px; background: #2E2D29"></div><span style="font-size: 12px; color: #6B675F; white-space: nowrap">2018</span></div>
<div style="flex: 1 1 0; min-width: 0; display: flex; flex-direction: column; align-items: center; justify-content: flex-end; gap: 6px"><span style="font-family: 'IBM Plex Mono', monospace; font-size: 12px; color: #2E2D29; font-weight: 400">36.35</span><div style="width: 100%; height: 53px; background: #2E2D29"></div><span style="font-size: 12px; color: #6B675F; white-space: nowrap">2019</span></div>
<div style="flex: 1 1 0; min-width: 0; display: flex; flex-direction: column; align-items: center; justify-content: flex-end; gap: 6px"><span style="font-family: 'IBM Plex Mono', monospace; font-size: 12px; color: #2E2D29; font-weight: 400">21.82</span><div style="width: 100%; height: 32px; background: #2E2D29"></div><span style="font-size: 12px; color: #6B675F; white-space: nowrap">2020</span></div>
<div style="flex: 1 1 0; min-width: 0; display: flex; flex-direction: column; align-items: center; justify-content: flex-end; gap: 6px"><span style="font-family: 'IBM Plex Mono', monospace; font-size: 12px; color: #2E2D29; font-weight: 600">150.61</span><div style="width: 100%; height: 220px; background: #2E2D29"></div><span style="font-size: 12px; color: #6B675F; white-space: nowrap">2021</span></div>
<div style="flex: 1 1 0; min-width: 0; display: flex; flex-direction: column; align-items: center; justify-content: flex-end; gap: 6px"><span style="font-family: 'IBM Plex Mono', monospace; font-size: 12px; color: #2E2D29; font-weight: 400">62.93</span><div style="width: 100%; height: 92px; background: #2E2D29"></div><span style="font-size: 12px; color: #6B675F; white-space: nowrap">2022</span></div>
<div style="flex: 1 1 0; min-width: 0; display: flex; flex-direction: column; align-items: center; justify-content: flex-end; gap: 6px"><span style="font-family: 'IBM Plex Mono', monospace; font-size: 12px; color: #2E2D29; font-weight: 400">48.69</span><div style="width: 100%; height: 71px; background: #2E2D29"></div><span style="font-size: 12px; color: #6B675F; white-space: nowrap">2023</span></div>
<div style="flex: 1 1 0; min-width: 0; display: flex; flex-direction: column; align-items: center; justify-content: flex-end; gap: 6px"><span style="font-family: 'IBM Plex Mono', monospace; font-size: 12px; color: #2E2D29; font-weight: 400">26.41</span><div style="width: 100%; height: 39px; background: #2E2D29"></div><span style="font-size: 12px; color: #6B675F; white-space: nowrap">2024</span></div>
<div style="flex: 1 1 0; min-width: 0; display: flex; flex-direction: column; align-items: center; justify-content: flex-end; gap: 6px"><span style="font-family: 'IBM Plex Mono', monospace; font-size: 12px; color: #8C1515; font-weight: 600">32.66</span><div style="width: 100%; height: 48px; background: #8C1515"></div><span style="font-size: 12px; color: #6B675F; white-space: nowrap">2025</span></div>
<div style="flex: 1 1 0; min-width: 0; display: flex; flex-direction: column; align-items: center; justify-content: flex-end; gap: 6px"><span style="font-family: 'IBM Plex Mono', monospace; font-size: 12px; color: #2E2D29; font-weight: 400">34.06</span><div class="hatch" style="width: 100%; height: 50px; "></div><span style="font-size: 12px; color: #6B675F; white-space: nowrap">2026, to date</span></div>
</div>
<p style="margin: 0; font-size: 12px; color: #6B675F">Source: ERCOT real-time settlement point prices, LZ_NORTH, a flat load, 2015 to 2026.</p>
</section>
<section style="display: flex; flex-direction: column; gap: 10px">
<h2 style="margin: 0; font-family: 'Source Serif 4', Georgia, serif; font-weight: 600; font-size: 22px">What it costs</h2>
<div style="overflow-x: auto">
<table style="font-size: 14px; min-width: 640px">
<thead>
<tr style="border-bottom: 1px solid #2E2D29; color: #6B675F; font-size: 12px">
<th scope="col" style="text-align: left; font-weight: 500; padding: 8px 12px 8px 0">Charge</th>
<th scope="col" style="text-align: right; font-weight: 500; padding: 8px 12px">USD per MWh</th>
<th scope="col" style="text-align: right; font-weight: 500; padding: 8px 12px">USD, 100 MW</th>
<th scope="col" style="text-align: left; font-weight: 500; padding: 8px 0 8px 12px">Period</th>
</tr>
</thead>
<tbody>
<tr style="border-bottom: 1px solid #E3DED1"><th scope="row" style="text-align: left; font-weight: 600; padding: 9px 12px 9px 0">Market energy, a flat load</th><td style="text-align: right; padding: 9px 12px; font-family: 'IBM Plex Mono', monospace">34.07</td><td style="text-align: right; padding: 9px 12px; font-family: 'IBM Plex Mono', monospace">29.85 million</td><td style="padding: 9px 0 9px 12px; color: #6B675F">Nov 2025 to Oct 2026</td></tr>
<tr style="border-bottom: 1px solid #E3DED1"><th scope="row" style="text-align: left; font-weight: 400; padding: 9px 12px 9px 0">The hub beside it, HB_NORTH</th><td style="text-align: right; padding: 9px 12px; font-family: 'IBM Plex Mono', monospace">32.79</td><td style="text-align: right; padding: 9px 12px; font-family: 'IBM Plex Mono', monospace">28.65 million</td><td style="padding: 9px 0 9px 12px; color: #6B675F">The load zone is 1.28 above its hub</td></tr>
<tr style="border-bottom: 1px solid #E3DED1"><th scope="row" style="text-align: left; font-weight: 400; padding: 9px 12px 9px 0">A bad month</th><td style="text-align: right; padding: 9px 12px; font-family: 'IBM Plex Mono', monospace">37.88</td><td style="text-align: right; padding: 9px 12px; font-family: 'IBM Plex Mono', monospace">2.82 million</td><td style="padding: 9px 0 9px 12px; color: #6B675F">August 2026</td></tr>
<tr style="border-bottom: 1px solid #E3DED1"><th scope="row" style="text-align: left; font-weight: 400; padding: 9px 12px 9px 0">Wholesale transmission, all of ERCOT</th><td style="text-align: right; padding: 9px 12px; font-family: 'IBM Plex Mono', monospace">8.62</td><td style="padding: 9px 12px"></td><td style="padding: 9px 0 9px 12px; color: #6B675F">2026 approved rate; 7.83 in 2025</td></tr>
<tr style="border-bottom: 1px solid #E3DED1"><th scope="row" style="text-align: left; font-weight: 400; padding: 9px 12px 9px 0">Capacity charges</th><td style="text-align: right; padding: 9px 12px; font-family: 'IBM Plex Mono', monospace">none</td><td style="padding: 9px 12px"></td><td style="padding: 9px 0 9px 12px; color: #6B675F">ERCOT is an energy-only market</td></tr>
</tbody>
</table>
</div>
<p style="margin: 0; font-size: 12px; color: #6B675F">Source: ERCOT settlement point prices; Public Utility Commission of Texas, wholesale transmission rates.</p>
</section>
<section style="display: flex; flex-direction: column; border-top: 1px solid #E3DED1">
<details style="border-bottom: 1px solid #E3DED1; padding: 12px 0"><summary style="font-size: 15px; font-weight: 500">Assumptions: 1.275 kW per GPU, an overhead ratio of 1.56, and six more</summary></details>
<details style="border-bottom: 1px solid #E3DED1; padding: 12px 0"><summary style="font-size: 15px; font-weight: 500">Each month: 10th percentile, median, 90th</summary></details>
<details style="border-bottom: 1px solid #E3DED1; padding: 12px 0"><summary style="font-size: 15px; font-weight: 500">Delivery charges in Texas, as the tariffs state them</summary></details>
<details style="border-bottom: 1px solid #E3DED1; padding: 12px 0"><summary style="font-size: 15px; font-weight: 500">Method, and every number step by step</summary></details>
</section>
</div>
</div>
</main>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{"$preview":{"width":1280,"height":1420}}'>
class Component extends DCLogic {
renderVals() { return {}; }
}
</script>
</body>
</html>

````
