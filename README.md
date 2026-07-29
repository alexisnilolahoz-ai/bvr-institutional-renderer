# 🛡️ BvR Aegis — Institutional Response Renderer Engine

**A deterministic Markdown report renderer and AI prompt generator built with FastAPI & Jinja2.**

Engineered to eliminate LLM formatting errors (missing dollar signs, malformed decimals, unformatted tables) by injecting typed financial, underwriting, and geofinancial data into strictly formatted Markdown templates.

---

### ⚡ Key Capabilities
* **🎨 Jinja2 Markdown Templates:** Deterministic report structure (`wealth_audit_template.md.j2`) guaranteeing pristine formatting for Wealth Audits.
* **🛡️ Strongly Typed Dataclasses:** Enforces strict validation for Financial Results, Underwriting Decisions, and GeoTax parameters before rendering.
* **🔣 Strict Formatting Filters:** Custom Jinja2 filters for currency formatting (`$850,000.00`) and percentage precision (`1.15%`).
* **🤖 Gemma2 System Prompt Injector:** Automatically pairs the rendered Markdown report with a fiduciary system prompt for Hermes AI Agent / `gemma2:2b`.
