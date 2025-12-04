---
title: AgroVerse – Extreme Event Planner (Feature 16)
emoji: 🌩️
colorFrom: green
colorTo: blue
sdk: docker
sdk_version: "1.0.0"
app_file: app.py
pinned: false
---

# AgroVerse – Extreme Event Simulation & Adaptation Planner (Feature 16)

This module is part of the **AgroVerse Climate Intelligence Suite**.  
Feature **16** focuses on **extreme climate events** – floods, droughts, heatwaves and storms – and helps farmers plan, simulate and adapt to high-impact risks.

## 🌐 Module Overview

- **Name:** Extreme Event Simulation & Adaptation Planner  
- **Feature ID:** 16  
- **Stack:** Flask, Python, Bootstrap 5, vanilla JS  
- **Entry route:** `/`  
- **Portal deep link:** `https://agroverse-portal.netlify.app/?feature=16`

## ✨ Key Capabilities

1. **Dynamic Risk Assessment**
   - Calculates flood, drought, heatwave and storm risk for a selected farm.
   - Displays historical extreme events and yield loss history.
   - Overall risk level summarised as **Low / Medium / High**.

2. **Resilience Scoring**
   - Computes a composite **Resilience Score (0–100)**.
   - Visual radial gauge plus factor breakdown (infrastructure, diversification, early-warning, recovery, etc.).
   - Improvement suggestions generated for each farm.

3. **Quick Event Simulations**
   - One-click simulations for:
     - 🌊 Flood
     - 🌵 Drought
     - 🔥 Heatwave
     - 🌪️ Storm
   - Outputs predicted yield loss, affected area, duration and financial impact.
   - Recommended mitigation actions per scenario.

4. **Emergency Action Plan Generator**
   - Creates a structured emergency action plan for a chosen farm + event type.
   - Sections: **Pre-Event**, **During Event**, **Post-Event**, and **Emergency Contacts**.
   - Supports printing and (placeholder) download as PDF.

5. **Risk Map & Scenario Sandbox**
   - Separate views ( `/risk-map`, `/simulation`, `/recommendations` ) for:
     - Spatial risk grid across fields.
     - Historical timeline & simulation logs.
     - Adaptation and investment recommendations.

## 🧩 Project Structure

```text
.
├── app.py                  # Flask entrypoint
├── requirements.txt        # Python dependencies
├── Procfile                # For deployment platforms
├── utils/
│   └── data_generator.py   # Synthetic farms, risk and simulation data
├── static/
│   ├── css/
│   │   └── style.css       # AgroVerse dark-glass theme + risk widgets
│   └── js/
│       └── main.js         # Frontend logic for feature 16
└── templates/
    ├── index.html          # Main Extreme Event Planner dashboard
    ├── simulation.html     # Detailed simulation sandbox
    ├── risk-map.html       # Spatial risk heatmap
    └── recommendations.html# Adaptation & mitigation suggestions
