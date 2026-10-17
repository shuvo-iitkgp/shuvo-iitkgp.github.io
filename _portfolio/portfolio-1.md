---
title: "ElectraMap: EV Charging Planning Dashboard"
excerpt: "A public-data dashboard and decision-support prototype for exploring EV charging-station placement in Washington State."
collection: portfolio
---

ElectraMap is a course-project prototype for exploring where EV charging infrastructure may be underserved. It combines public charging-station, EV-registration, and geographic data in an interactive dashboard rather than presenting a black-box placement recommendation.

## Problem

Charging access is uneven across a region. The project surfaces candidate locations through a transparent workflow that combines demand signals, existing-station proximity, and geographic context so that users can inspect the inputs behind a recommendation.

## What the prototype contains

- Public-data ingestion and normalization for charging-station, EV-population, and geographic layers.
- Spatial clustering and allocation logic used to surface candidate locations.
- A FastAPI backend and Streamlit interface for map-based exploration.
- A reproducible local demo path and a public README that states the data and implementation limits.

## My contribution

I served as **Data Integration & Analytics Lead**, focusing on bringing the public data sources into an analysis-ready form and supporting the spatial analytics used by the dashboard.

## Results and limits

The deliverable is an interactive planning prototype: it produces candidate placements and lets users inspect their geographic context. It is not presented as a validated forecast, causal impact estimate, or fairness benchmark; those claims would require a labeled outcome study and a defined deployment setting.

## Links

- [Project repository and setup guide](https://github.com/shuvo-iitkgp/electramap-ai)
- [Recorded dashboard demonstration](https://www.youtube.com/watch?v=LZm9swL766A)
