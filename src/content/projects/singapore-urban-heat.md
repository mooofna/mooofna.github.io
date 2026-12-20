---
title: Singapore Urban Heat
order: 3
featured: true
year: '2026'
kind: Open source
context: Web map, updated monthly
summary: Surface heat in Singapore mapped from every clear Landsat 8 and 9 scene since 2013 and explained with spatial econometric models, published as a static web map updated automatically each month.
image: ../../assets/projects/singapore-urban-heat.png
imageAlt: The Singapore Urban Heat explorer, a map of Singapore with 200 m hexagons coloured from blue (cooler) to red (hotter) by relative surface heat alongside the layer and observation controls.
live: singapore-urban-heat
demoHref: /singapore-urban-heat/
transitionName: demo-singapore-urban-heat
links:
  - { label: Open the map, href: /singapore-urban-heat/ }
  - { label: Code, href: 'https://github.com/mooofna/singapore-urban-heat' }
---

Singapore Urban Heat grew out of a course project at NTU Singapore and was rewritten from scratch. It measures land surface temperature on a 200 m hexagon grid from every clear Landsat 8 and 9 scene since 2013, models spatial spillovers with spatial lag, error and Durbin regressions, and publishes a static web map. A scheduled GitHub workflow fetches new scenes every month and redeploys the map without a backend.
