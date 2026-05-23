# 🛒 Ecommerce Performance Analytics Dashboard

> A production-grade business intelligence dashboard inspired by the analytics systems of **Amazon**, **Blinkit**, **Zepto**, and **Flipkart**.

---

## 🖼 Screenshots

> _Place your screenshots here after running the app._

| Overview | Marketing | Insights |
|----------|-----------|----------|
| ![Overview](screenshots/overview.png) | ![Marketing](screenshots/marketing.png) | ![Insights](screenshots/insights.png) |

---

## 📌 Project Overview

This dashboard simulates a real-world ecommerce analytics environment and provides:

- **Executive KPI tracking** – Revenue, Profit, ROAS, Conversion Rate, AOV and more
- **Marketing analytics** – Ad Spend vs Revenue, ROAS by category, campaign efficiency
- **Regional intelligence** – State-level revenue and order breakdown
- **Product analytics** – Top sellers, sub-category heatmaps, profit margin distributions
- **Auto-generated business insights** – AI-style cards that highlight what matters most
- **Interactive filtering** – Slice by category, state, month, payment method

---

## ✨ Features

| Feature | Details |
|---------|---------|
| 📊 KPI Cards | Revenue, Orders, Profit, AOV, Ad Spend, ROAS, Conversion Rate |
| 📈 Monthly Trend | Dual-axis chart: Revenue + Profit lines, Orders bar |
| 🗂 Category Analysis | Grouped bar + sub-category heatmap |
| 🏆 Top Products | Horizontal bar chart, top 10 by revenue |
| 🗺 Regional Map | Top 15 states by revenue, colour-coded by profit |
| 📣 Marketing | Bubble chart (Spend vs Revenue), ROAS trend lines |
| 💹 Profit Analytics | Daily profit trend with 7-day rolling average + margin % |
| ⭐ Ratings | Customer rating distribution histogram |
| 💳 Payment Mix | Donut chart by payment method |
| 🧠 Insights | 6 auto-generated business insight cards |
| ⬇ Export | Download filtered dataset as CSV |
| 🔍 Sidebar Filters | Category, Sub-category, State, Month, Payment method |

---

## 🛠 Tech Stack

| Layer | Technology |
|-------|-----------|
| Frontend / App | [Streamlit](https://streamlit.io) |
| Data Processing | [Pandas](https://pandas.pydata.org) |
| Visualisation | [Plotly](https://plotly.com) |
| Numerics | [NumPy](https://numpy.org) |
| Language | Python 3.10+ |

---

## 📁 Project Structure

```
ecommerce_dashboard/
├── app.py                    # Main Streamlit application
├── amazon_sales_dataset.csv  # Source dataset (10 000 orders)
├── requirements.txt          # Python dependencies
└── README.md                 # This file
```

---

## ⚙️ Installation & Running Locally

### 1. Clone / download the project

```bash
git clone https://github.com/yourname/ecommerce-dashboard.git
cd ecommerce-dashboard
```

### 2. Create a virtual environment (recommended)

```bash
python -m venv venv
source venv/bin/activate        # macOS / Linux
venv\Scripts\activate           # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the dashboard

```bash
streamlit run app.py
```

The app will open at **http://localhost:8501** automatically.

---

## ☁️ Deployment on Streamlit Cloud

1. Push the project to a **public GitHub repository**.
2. Go to [share.streamlit.io](https://share.streamlit.io) and click **New app**.
3. Select your repo, branch (`main`), and set the **Main file path** to `app.py`.
4. Click **Deploy** — your dashboard will be live in ~60 seconds.

> **Note:** Make sure `amazon_sales_dataset.csv` is committed to the repo root.

---

## 📊 Dataset Schema

The included `amazon_sales_dataset.csv` contains **10 000 orders** with the following columns:

| Column | Type | Description |
|--------|------|-------------|
| `order_id` | str | Unique order identifier |
| `order_date` | date | Date the order was placed |
| `ship_date` | date | Date the order was shipped |
| `delivery_date` | date | Date the order was delivered |
| `order_status` | str | Status (Delivered / Pending / Cancelled) |
| `customer_id` | str | Customer identifier |
| `customer_name` | str | Full name |
| `country` | str | Country |
| `state` | str | US state |
| `city` | str | City |
| `product_id` | str | Product identifier |
| `product_name` | str | Product display name |
| `category` | str | Top-level category (Electronics / Fashion / Home) |
| `sub_category` | str | Sub-category (Laptop, Mobile, Clothing, etc.) |
| `brand` | str | Brand name |
| `quantity` | int | Units ordered |
| `unit_price` | float | Price per unit ($) |
| `discount` | float | Discount rate (0.0 – 0.3) |
| `shipping_cost` | float | Shipping cost ($) |
| `total_sales` | float | Total sales amount ($) |
| `payment_method` | str | Card / COD / UPI / NetBanking |

### Derived / Calculated Columns (created in `app.py`)

| Column | Formula |
|--------|---------|
| `revenue` | = `total_sales` |
| `cost` | `unit_price × quantity × (1 − discount) × 0.60` |
| `profit` | `revenue − cost − shipping_cost` |
| `profit_margin` | `profit / revenue × 100` |
| `ad_spend` | `revenue × category_spend_ratio` |
| `roas` | `revenue / ad_spend` |
| `conversion_rate` | Simulated (seeded random, 1–15%) |
| `rating` | Simulated (seeded normal, μ=3.8, σ=0.7) |

---

## 💼 Business Use Cases

- **CMO / Marketing teams** – Measure ROAS, identify high-spend low-conversion campaigns
- **Category managers** – Benchmark performance across Electronics / Fashion / Home
- **Regional ops** – Identify high-value states and logistics priorities
- **Finance teams** – Track profit margins and revenue trends
- **Product teams** – Surface top-selling and underperforming SKUs
- **Executive dashboards** – Quick KPI snapshot with MoM delta indicators

---

## 🔧 Customisation

| What to change | Where |
|----------------|-------|
| Color palette | `PALETTE` list in `app.py` |
| Cost/ROAS assumptions | `load_and_preprocess()` function |
| Chart defaults | `PLOTLY_LAYOUT` dict |
| KPI cards | `kpi_card()` function |
| Insight logic | `generate_insights()` function |
| Dataset | Replace `amazon_sales_dataset.csv` — keep same column names |

---

## 📄 License

MIT — free to use, modify, and distribute.

---

_Built with ❤️ using Streamlit, Plotly, and Pandas._
