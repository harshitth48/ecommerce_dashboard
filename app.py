"""
Ecommerce Performance Analytics Dashboard
Inspired by Amazon, Blinkit, Zepto & Flipkart analytics systems
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import numpy as np
from datetime import datetime
import warnings
warnings.filterwarnings("ignore")

# ─────────────────────────────────────────────
# PAGE CONFIG
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="Ecommerce Performance Analytics",
    page_icon="🛒",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─────────────────────────────────────────────
# CUSTOM CSS
# ─────────────────────────────────────────────
st.markdown("""
<style>
/* ── Root & fonts ── */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

html, body, [class*="css"] { font-family: 'Inter', sans-serif; }

/* ── Main background ── */
.main { background-color: #0f1117; }
.block-container { padding: 1.5rem 2rem 2rem; }

/* ── Sidebar ── */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #1a1d2e 0%, #12141f 100%);
    border-right: 1px solid #2d2f3e;
}
[data-testid="stSidebar"] * { color: #e0e0f0 !important; }
[data-testid="stSidebar"] .stSelectbox label,
[data-testid="stSidebar"] .stMultiSelect label { color: #a0a3c0 !important; font-size: 0.78rem; font-weight: 600; text-transform: uppercase; letter-spacing: 0.05em; }

/* ── KPI Cards ── */
.kpi-card {
    background: linear-gradient(135deg, #1e2132 0%, #252840 100%);
    border: 1px solid #2d3050;
    border-radius: 14px;
    padding: 1.2rem 1.4rem;
    position: relative;
    overflow: hidden;
    transition: transform 0.2s, box-shadow 0.2s;
}
.kpi-card:hover { transform: translateY(-2px); box-shadow: 0 8px 25px rgba(0,0,0,0.4); }
.kpi-card::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 3px;
    border-radius: 14px 14px 0 0;
}
.kpi-revenue::before  { background: linear-gradient(90deg, #6c63ff, #a78bfa); }
.kpi-orders::before   { background: linear-gradient(90deg, #06b6d4, #38bdf8); }
.kpi-profit::before   { background: linear-gradient(90deg, #10b981, #34d399); }
.kpi-aov::before      { background: linear-gradient(90deg, #f59e0b, #fbbf24); }
.kpi-spend::before    { background: linear-gradient(90deg, #ef4444, #f87171); }
.kpi-roas::before     { background: linear-gradient(90deg, #8b5cf6, #c084fc); }
.kpi-conv::before     { background: linear-gradient(90deg, #14b8a6, #2dd4bf); }

.kpi-label { color: #8b8fb8; font-size: 0.72rem; font-weight: 600; text-transform: uppercase; letter-spacing: 0.08em; margin-bottom: 0.4rem; }
.kpi-value { color: #f0f0ff; font-size: 1.65rem; font-weight: 700; line-height: 1.1; }
.kpi-delta { font-size: 0.75rem; font-weight: 500; margin-top: 0.35rem; }
.kpi-delta.positive { color: #34d399; }
.kpi-delta.negative { color: #f87171; }
.kpi-icon { position: absolute; right: 1.2rem; top: 1.2rem; font-size: 1.6rem; opacity: 0.25; }

/* ── Section headers ── */
.section-header {
    font-size: 1.1rem;
    font-weight: 700;
    color: #c8caff;
    margin: 1.8rem 0 0.8rem;
    padding-left: 0.6rem;
    border-left: 3px solid #6c63ff;
}

/* ── Insight cards ── */
.insight-card {
    background: #1a1d2e;
    border: 1px solid #2d3050;
    border-radius: 12px;
    padding: 1rem 1.2rem;
    height: 100%;
}
.insight-card .badge {
    display: inline-block;
    font-size: 0.68rem;
    font-weight: 700;
    padding: 0.2rem 0.6rem;
    border-radius: 20px;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    margin-bottom: 0.5rem;
}
.badge-green  { background: #064e3b; color: #34d399; }
.badge-red    { background: #450a0a; color: #f87171; }
.badge-blue   { background: #0c4a6e; color: #38bdf8; }
.badge-purple { background: #2e1065; color: #c084fc; }
.badge-amber  { background: #451a03; color: #fbbf24; }
.insight-title { color: #e0e0f0; font-size: 0.95rem; font-weight: 600; margin-bottom: 0.3rem; }
.insight-value { color: #6c63ff; font-size: 1.2rem; font-weight: 700; }
.insight-desc  { color: #6b7280; font-size: 0.78rem; margin-top: 0.25rem; }

/* ── Chart containers ── */
.chart-container {
    background: #1a1d2e;
    border: 1px solid #2d3050;
    border-radius: 14px;
    padding: 1rem;
    margin-bottom: 1rem;
}

/* ── Download button ── */
.stDownloadButton > button {
    background: linear-gradient(135deg, #6c63ff, #a78bfa);
    color: white;
    border: none;
    border-radius: 8px;
    padding: 0.5rem 1.2rem;
    font-weight: 600;
    letter-spacing: 0.02em;
}
.stDownloadButton > button:hover { opacity: 0.88; }

/* ── Scrollbar ── */
::-webkit-scrollbar { width: 6px; }
::-webkit-scrollbar-track { background: #1a1d2e; }
::-webkit-scrollbar-thumb { background: #3d4065; border-radius: 3px; }
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# PLOTLY THEME
# ─────────────────────────────────────────────
PLOTLY_LAYOUT = dict(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(family="Inter", color="#c0c3e8", size=12),
    title_font=dict(size=15, color="#e0e0f0", family="Inter"),
    legend=dict(bgcolor="rgba(0,0,0,0)", bordercolor="rgba(0,0,0,0)", font_color="#a0a3c0"),
    margin=dict(l=20, r=20, t=45, b=20),
    xaxis=dict(gridcolor="#1f2235", linecolor="#2d3050", tickfont_color="#8b8fb8"),
    yaxis=dict(gridcolor="#1f2235", linecolor="#2d3050", tickfont_color="#8b8fb8"),
)
PALETTE = ["#6c63ff", "#06b6d4", "#10b981", "#f59e0b", "#ef4444", "#8b5cf6", "#14b8a6", "#f472b6"]

# ─────────────────────────────────────────────
# DATA LOADING & PREPROCESSING
# ─────────────────────────────────────────────
@st.cache_data(show_spinner=False)
def load_and_preprocess(path: str) -> pd.DataFrame:
    df = pd.read_csv(path)

    # Parse dates
    for col in ["order_date", "ship_date", "delivery_date"]:
        df[col] = pd.to_datetime(df[col], errors="coerce")

    # Drop rows with null order_date (essential for time analysis)
    df.dropna(subset=["order_date"], inplace=True)

    # Fill remaining nulls
    df["discount"].fillna(0, inplace=True)
    df["shipping_cost"].fillna(df["shipping_cost"].median(), inplace=True)

    # ── Derived columns ────────────────────────
    # Revenue = total_sales (already given)
    df["revenue"] = df["total_sales"].round(2)

    # Cost = unit_price * quantity * (1 - discount) * cost_ratio (simulated ~60% COGS)
    df["cost"] = (df["unit_price"] * df["quantity"] * (1 - df["discount"]) * 0.60).round(2)

    # Profit
    df["profit"] = (df["revenue"] - df["cost"] - df["shipping_cost"]).round(2)

    # Profit margin %
    df["profit_margin"] = ((df["profit"] / df["revenue"].replace(0, np.nan)) * 100).round(2)

    # Simulated ad spend: category-level multiplier on revenue
    spend_map = {"Electronics": 0.12, "Fashion": 0.10, "Home": 0.09}
    df["ad_spend"] = (df["revenue"] * df["category"].map(spend_map).fillna(0.10)).round(2)

    # ROAS = Revenue / Ad Spend
    df["roas"] = (df["revenue"] / df["ad_spend"].replace(0, np.nan)).round(2)

    # Simulated conversion rate (0.01 – 0.15)
    rng = np.random.default_rng(seed=42)
    df["conversion_rate"] = rng.uniform(0.01, 0.15, len(df)).round(4)

    # Average order value (same as revenue for single-line orders)
    df["aov"] = df["revenue"]

    # Time features
    df["month"] = df["order_date"].dt.month
    df["month_name"] = df["order_date"].dt.strftime("%b %Y")
    df["week"] = df["order_date"].dt.isocalendar().week.astype(int)
    df["day_of_week"] = df["order_date"].dt.day_name()

    # Rating simulation (1–5 stars, normal around 3.8)
    df["rating"] = np.clip(rng.normal(3.8, 0.7, len(df)), 1, 5).round(1)

    return df


# ─────────────────────────────────────────────
# HELPER: FORMAT NUMBERS
# ─────────────────────────────────────────────
def fmt_currency(val: float) -> str:
    if val >= 1_000_000:
        return f"${val/1_000_000:.2f}M"
    elif val >= 1_000:
        return f"${val/1_000:.1f}K"
    return f"${val:.0f}"

def fmt_number(val: float) -> str:
    if val >= 1_000_000:
        return f"{val/1_000_000:.2f}M"
    elif val >= 1_000:
        return f"{val/1_000:.1f}K"
    return f"{val:.0f}"


# ─────────────────────────────────────────────
# KPI CARD HTML
# ─────────────────────────────────────────────
def kpi_card(label, value, delta_val, delta_text, icon, css_class):
    delta_class = "positive" if delta_val >= 0 else "negative"
    arrow = "▲" if delta_val >= 0 else "▼"
    return f"""
    <div class="kpi-card {css_class}">
        <div class="kpi-icon">{icon}</div>
        <div class="kpi-label">{label}</div>
        <div class="kpi-value">{value}</div>
        <div class="kpi-delta {delta_class}">{arrow} {abs(delta_val):.1f}% {delta_text}</div>
    </div>
    """


# ─────────────────────────────────────────────
# INSIGHT GENERATION
# ─────────────────────────────────────────────
def generate_insights(df: pd.DataFrame) -> list[dict]:
    insights = []

    # 1. Best-performing category
    cat_rev = df.groupby("category")["revenue"].sum()
    best_cat = cat_rev.idxmax()
    insights.append({
        "badge": "badge-green", "badge_text": "🏆 Top Category",
        "title": "Best-Performing Category",
        "value": best_cat,
        "desc": f"Generated {fmt_currency(cat_rev[best_cat])} in revenue ({cat_rev[best_cat]/cat_rev.sum()*100:.1f}% share)"
    })

    # 2. Lowest ROAS category
    cat_roas = df.groupby("category")["roas"].mean()
    low_roas = cat_roas.idxmin()
    insights.append({
        "badge": "badge-red", "badge_text": "⚠️ Low ROAS",
        "title": "Lowest ROAS Category",
        "value": low_roas,
        "desc": f"Avg ROAS of {cat_roas[low_roas]:.2f}x — consider optimising ad spend"
    })

    # 3. Highest revenue region
    region_rev = df.groupby("state")["revenue"].sum()
    top_state = region_rev.idxmax()
    insights.append({
        "badge": "badge-blue", "badge_text": "📍 Top Region",
        "title": "Highest Revenue State",
        "value": top_state,
        "desc": f"Contributed {fmt_currency(region_rev[top_state])} — {region_rev[top_state]/region_rev.sum()*100:.1f}% of total"
    })

    # 4. Month-over-month growth (last two months)
    monthly = df.groupby(["month", "month_name"])["revenue"].sum().reset_index()
    monthly = monthly.sort_values("month")
    if len(monthly) >= 2:
        last, prev = monthly.iloc[-1], monthly.iloc[-2]
        growth = (last["revenue"] - prev["revenue"]) / prev["revenue"] * 100
        sign = "📈" if growth >= 0 else "📉"
        insights.append({
            "badge": "badge-purple", "badge_text": f"{sign} MoM Growth",
            "title": "Month-over-Month Change",
            "value": f"{growth:+.1f}%",
            "desc": f"{last['month_name']}: {fmt_currency(last['revenue'])} vs {prev['month_name']}: {fmt_currency(prev['revenue'])}"
        })

    # 5. High ad spend, low conversion
    camp = df.groupby("category").agg(ad_spend=("ad_spend","sum"), conv=("conversion_rate","mean")).reset_index()
    camp["efficiency"] = camp["conv"] / (camp["ad_spend"] / camp["ad_spend"].max())
    inefficient = camp.loc[camp["efficiency"].idxmin(), "category"]
    insights.append({
        "badge": "badge-amber", "badge_text": "💸 Ad Efficiency",
        "title": "High Spend / Low Conversion",
        "value": inefficient,
        "desc": f"High ad investment but below-avg conversion — review campaign targeting"
    })

    # 6. Top product
    prod_rev = df.groupby("product_name")["revenue"].sum()
    top_prod = prod_rev.idxmax()
    insights.append({
        "badge": "badge-green", "badge_text": "⭐ Top Product",
        "title": "Best-Selling Product",
        "value": top_prod[:30] + ("…" if len(top_prod) > 30 else ""),
        "desc": f"Revenue: {fmt_currency(prod_rev[top_prod])}"
    })

    return insights


# ─────────────────────────────────────────────
# CHART BUILDERS
# ─────────────────────────────────────────────
def chart_monthly_trend(df):
    monthly = df.groupby(["month", "month_name"]).agg(
        Revenue=("revenue","sum"),
        Profit=("profit","sum"),
        Orders=("order_id","count")
    ).reset_index().sort_values("month")

    fig = make_subplots(specs=[[{"secondary_y": True}]])
    fig.add_trace(go.Scatter(
        x=monthly["month_name"], y=monthly["Revenue"],
        name="Revenue", fill="tozeroy",
        fillcolor="rgba(108,99,255,0.15)",
        line=dict(color="#6c63ff", width=2.5),
        mode="lines+markers", marker=dict(size=6, color="#6c63ff")
    ), secondary_y=False)
    fig.add_trace(go.Scatter(
        x=monthly["month_name"], y=monthly["Profit"],
        name="Profit",
        line=dict(color="#10b981", width=2, dash="dot"),
        mode="lines+markers", marker=dict(size=5, color="#10b981")
    ), secondary_y=False)
    fig.add_trace(go.Bar(
        x=monthly["month_name"], y=monthly["Orders"],
        name="Orders", marker_color="rgba(6,182,212,0.35)",
        width=0.4
    ), secondary_y=True)

    layout = PLOTLY_LAYOUT.copy()
    layout["legend"] = dict(orientation="h", y=1.12, x=0)
    fig.update_layout(title="Monthly Sales Trend", **layout)
    fig.update_yaxes(title_text="Revenue / Profit ($)", secondary_y=False, gridcolor="#1f2235")
    fig.update_yaxes(title_text="Orders", secondary_y=True, gridcolor="rgba(0,0,0,0)", showgrid=False)
    return fig


def chart_revenue_by_category(df):
    cat = df.groupby("category").agg(
        Revenue=("revenue","sum"),
        Profit=("profit","sum"),
        Orders=("order_id","count")
    ).reset_index()

    fig = go.Figure()
    fig.add_trace(go.Bar(name="Revenue", x=cat["category"], y=cat["Revenue"],
                         marker_color="#6c63ff", marker_line_width=0))
    fig.add_trace(go.Bar(name="Profit",  x=cat["category"], y=cat["Profit"],
                         marker_color="#10b981", marker_line_width=0))
    fig.update_layout(title="Revenue & Profit by Category", barmode="group",
                      **PLOTLY_LAYOUT)
    return fig


def chart_top_products(df, n=10):
    top = df.groupby("product_name")["revenue"].sum().nlargest(n).reset_index()
    top["short"] = top["product_name"].str[:28]
    fig = go.Figure(go.Bar(
        x=top["revenue"], y=top["short"],
        orientation="h",
        marker=dict(
            color=top["revenue"],
            colorscale=[[0,"#3730a3"],[0.5,"#6c63ff"],[1,"#a78bfa"]],
            showscale=False
        ),
        text=top["revenue"].apply(fmt_currency),
        textposition="outside",
        textfont=dict(color="#c0c3e8", size=11)
    ))
    layout = PLOTLY_LAYOUT.copy()
    layout["yaxis"] = dict(autorange="reversed", gridcolor="#1f2235", tickfont_color="#8b8fb8")
    layout["xaxis"] = dict(gridcolor="#1f2235", tickfont_color="#8b8fb8")
    fig.update_layout(title=f"Top {n} Products by Revenue", **layout)
    return fig


def chart_regional_performance(df):
    region = df.groupby("state").agg(
        Revenue=("revenue","sum"),
        Orders=("order_id","count"),
        Profit=("profit","sum")
    ).reset_index().sort_values("Revenue", ascending=False).head(15)

    fig = px.bar(region, x="Revenue", y="state", orientation="h",
                 color="Profit", color_continuous_scale=["#450a0a","#6c63ff","#10b981"],
                 title="Top 15 States by Revenue",
                 labels={"state":"State", "Revenue":"Revenue ($)", "Profit":"Profit ($)"},
                 text=region["Revenue"].apply(fmt_currency))
    fig.update_traces(textposition="outside", textfont_color="#c0c3e8")
    fig.update_layout(**PLOTLY_LAYOUT, coloraxis_colorbar=dict(tickfont_color="#c0c3e8"))
    fig.update_yaxes(autorange="reversed")
    return fig


def chart_ad_spend_vs_revenue(df):
    cat = df.groupby("category").agg(
        AdSpend=("ad_spend","sum"),
        Revenue=("revenue","sum"),
        ROAS=("roas","mean")
    ).reset_index()

    fig = go.Figure()
    for i, row in cat.iterrows():
        fig.add_trace(go.Scatter(
            x=[row["AdSpend"]], y=[row["Revenue"]],
            mode="markers+text",
            marker=dict(size=row["ROAS"]*6, color=PALETTE[i % len(PALETTE)],
                        line=dict(width=1.5, color="white"), opacity=0.85),
            text=[row["category"]], textposition="top center",
            name=row["category"],
            hovertemplate=f"<b>{row['category']}</b><br>Ad Spend: ${row['AdSpend']:,.0f}<br>Revenue: ${row['Revenue']:,.0f}<br>ROAS: {row['ROAS']:.2f}x<extra></extra>"
        ))

    fig.add_shape(type="line", x0=cat["AdSpend"].min(), y0=cat["AdSpend"].min(),
                  x1=cat["AdSpend"].max(), y1=cat["AdSpend"].max(),
                  line=dict(dash="dash", color="#4b5563", width=1))
    fig.update_layout(title="Marketing Spend vs Revenue (bubble = ROAS)", **PLOTLY_LAYOUT,
                      showlegend=False,
                      xaxis_title="Ad Spend ($)", yaxis_title="Revenue ($)")
    return fig


def chart_roas_by_category(df):
    cat = df.groupby(["category", "month_name", "month"])["roas"].mean().reset_index()
    cat = cat.sort_values("month")
    fig = px.line(cat, x="month_name", y="roas", color="category",
                  title="ROAS by Category Over Time",
                  color_discrete_sequence=PALETTE,
                  markers=True,
                  labels={"roas":"ROAS (x)", "month_name":"Month", "category":"Category"})
    fig.update_layout(**PLOTLY_LAYOUT)
    fig.add_hline(y=1, line_dash="dot", line_color="#6b7280",
                  annotation_text="Break-even (1x)", annotation_font_color="#6b7280")
    return fig


def chart_profit_trend(df):
    daily = df.groupby("order_date").agg(
        Profit=("profit","sum"),
        Revenue=("revenue","sum")
    ).reset_index()
    daily["margin_pct"] = (daily["Profit"] / daily["Revenue"] * 100).round(2)
    daily["rolling_profit"] = daily["Profit"].rolling(7, min_periods=1).mean()

    fig = make_subplots(rows=2, cols=1, shared_xaxes=True,
                        row_heights=[0.65, 0.35], vertical_spacing=0.06)
    fig.add_trace(go.Scatter(x=daily["order_date"], y=daily["Profit"],
                             name="Daily Profit", mode="lines",
                             line=dict(color="#10b981", width=1), opacity=0.5), row=1, col=1)
    fig.add_trace(go.Scatter(x=daily["order_date"], y=daily["rolling_profit"],
                             name="7-Day Avg", mode="lines",
                             line=dict(color="#34d399", width=2.5)), row=1, col=1)
    fig.add_trace(go.Bar(x=daily["order_date"], y=daily["margin_pct"],
                         name="Margin %",
                         marker_color=daily["margin_pct"].apply(
                             lambda v: "#10b981" if v >= 0 else "#ef4444")),
                  row=2, col=1)
    layout = PLOTLY_LAYOUT.copy()
    layout["legend"] = dict(orientation="h", y=1.06)
    fig.update_layout(title="Profit Trend & Daily Margin", **layout)
    fig.update_yaxes(gridcolor="#1f2235", linecolor="#2d3050")
    return fig


def chart_rating_distribution(df):
    bins = [1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5]
    labels = ["1-1.5","1.5-2","2-2.5","2.5-3","3-3.5","3.5-4","4-4.5","4.5-5"]
    df["rating_bin"] = pd.cut(df["rating"], bins=bins, labels=labels, include_lowest=True)
    counts = df["rating_bin"].value_counts().sort_index().reset_index()
    counts.columns = ["Rating Band", "Count"]
    colors = ["#ef4444","#f97316","#f59e0b","#eab308","#84cc16","#22c55e","#10b981","#14b8a6"]
    fig = go.Figure(go.Bar(
        x=counts["Rating Band"], y=counts["Count"],
        marker_color=colors,
        text=counts["Count"],
        textposition="outside", textfont_color="#c0c3e8"
    ))
    fig.update_layout(title="Customer Rating Distribution", **PLOTLY_LAYOUT)
    return fig


def chart_payment_method(df):
    pm = df.groupby("payment_method")["revenue"].sum().reset_index()
    fig = go.Figure(go.Pie(
        labels=pm["payment_method"],
        values=pm["revenue"],
        hole=0.55,
        marker=dict(colors=PALETTE, line=dict(color="#0f1117", width=3)),
        textinfo="percent+label",
        textfont_color="#c0c3e8",
        hovertemplate="<b>%{label}</b><br>Revenue: $%{value:,.0f}<br>Share: %{percent}<extra></extra>"
    ))
    layout = PLOTLY_LAYOUT.copy()
    layout["legend"] = dict(font_color="#a0a3c0")
    fig.update_layout(title="Revenue by Payment Method", **layout)
    return fig


def chart_subcategory_heatmap(df):
    pivot = df.groupby(["category","sub_category"])["revenue"].sum().unstack(fill_value=0)
    fig = go.Figure(go.Heatmap(
        z=pivot.values,
        x=pivot.columns.tolist(),
        y=pivot.index.tolist(),
        colorscale=[[0,"#0f1117"],[0.3,"#312e81"],[0.7,"#6c63ff"],[1,"#a78bfa"]],
        text=[[fmt_currency(v) for v in row] for row in pivot.values],
        texttemplate="%{text}",
        hovertemplate="<b>%{y} → %{x}</b><br>Revenue: %{text}<extra></extra>"
    ))
    fig.update_layout(title="Revenue Heatmap: Category × Sub-Category", **PLOTLY_LAYOUT,
                      xaxis_title="Sub-Category", yaxis_title="Category")
    return fig


def chart_profit_margin_box(df):
    fig = px.box(df, x="category", y="profit_margin", color="category",
                 color_discrete_sequence=PALETTE,
                 title="Profit Margin Distribution by Category",
                 points="outliers",
                 labels={"profit_margin": "Profit Margin (%)", "category": "Category"})
    fig.update_layout(**PLOTLY_LAYOUT, showlegend=False)
    return fig


# ─────────────────────────────────────────────
# MAIN APPLICATION
# ─────────────────────────────────────────────
def main():
    # ── Load data ──────────────────────────────
    with st.spinner("Loading dataset…"):
        raw_df = load_and_preprocess("amazon_sales_dataset.csv")

    # ─────────────────────────────────────────
    # SIDEBAR
    # ─────────────────────────────────────────
    with st.sidebar:
        st.markdown("""
        <div style='text-align:center; padding: 1rem 0;'>
            <div style='font-size:2rem'>🛒</div>
            <div style='font-size:1rem; font-weight:700; color:#c8caff; margin-top:0.4rem;'>
                Ecommerce Analytics
            </div>
            <div style='font-size:0.72rem; color:#6b7280; margin-top:0.2rem;'>
                Performance Dashboard
            </div>
        </div>
        <hr style='border-color:#2d3050; margin:0.5rem 0 1rem;'>
        """, unsafe_allow_html=True)

        st.markdown("**🔍 Filters**")

        # Category
        all_cats = sorted(raw_df["category"].unique())
        sel_cats = st.multiselect("Category", all_cats, default=all_cats)

        # Sub-category
        available_sub = sorted(raw_df[raw_df["category"].isin(sel_cats)]["sub_category"].unique())
        sel_subs = st.multiselect("Sub-Category", available_sub, default=available_sub)

        # State
        all_states = sorted(raw_df["state"].unique())
        sel_states = st.multiselect("State / Region", all_states, default=all_states)

        # Month
        all_months = raw_df[["month","month_name"]].drop_duplicates().sort_values("month")
        month_opts = all_months["month_name"].tolist()
        sel_months = st.multiselect("Month", month_opts, default=month_opts)

        # Payment
        all_pay = sorted(raw_df["payment_method"].unique())
        sel_pay = st.multiselect("Payment Method", all_pay, default=all_pay)

        st.markdown("<hr style='border-color:#2d3050; margin:1rem 0;'>", unsafe_allow_html=True)

        # KPI comparison toggle
        show_delta = st.toggle("Show MoM Deltas on KPIs", value=True)

        st.markdown("<div style='color:#6b7280; font-size:0.7rem; text-align:center; margin-top:1.5rem;'>Data refreshes on filter change</div>", unsafe_allow_html=True)

    # ─────────────────────────────────────────
    # FILTER DATA
    # ─────────────────────────────────────────
    df = raw_df[
        raw_df["category"].isin(sel_cats) &
        raw_df["sub_category"].isin(sel_subs) &
        raw_df["state"].isin(sel_states) &
        raw_df["month_name"].isin(sel_months) &
        raw_df["payment_method"].isin(sel_pay)
    ].copy()

    if df.empty:
        st.warning("⚠️ No data matches your current filters. Please adjust the sidebar selections.")
        st.stop()

    # ─────────────────────────────────────────
    # HEADER
    # ─────────────────────────────────────────
    col_h1, col_h2 = st.columns([0.75, 0.25])
    with col_h1:
        st.markdown("""
        <h1 style='color:#f0f0ff; font-size:1.8rem; font-weight:800; margin-bottom:0.2rem;'>
            🛒 Ecommerce Performance Analytics
        </h1>
        <p style='color:#6b7280; font-size:0.85rem; margin-top:0;'>
            Real-time business intelligence · KPI tracking · Marketing analytics
        </p>
        """, unsafe_allow_html=True)
    with col_h2:
        csv_data = df.to_csv(index=False).encode("utf-8")
        st.download_button("⬇ Export Filtered Report",
                           data=csv_data,
                           file_name=f"ecommerce_report_{datetime.now().strftime('%Y%m%d_%H%M')}.csv",
                           mime="text/csv")
        st.caption(f"📦 {len(df):,} orders · {df['state'].nunique()} states")

    st.markdown("---")

    # ─────────────────────────────────────────
    # KPI SECTION
    # ─────────────────────────────────────────
    st.markdown('<div class="section-header">📊 Key Performance Indicators</div>', unsafe_allow_html=True)

    # Compute KPIs
    total_revenue  = df["revenue"].sum()
    total_orders   = len(df)
    total_profit   = df["profit"].sum()
    avg_aov        = df["aov"].mean()
    total_spend    = df["ad_spend"].sum()
    avg_roas       = (total_revenue / total_spend) if total_spend > 0 else 0
    avg_conv       = df["conversion_rate"].mean() * 100

    # MoM delta (last vs second-last month in selection)
    def mom_delta(series_by_month, agg="sum"):
        months = sorted(df["month"].unique())
        if len(months) < 2:
            return 0.0
        curr = df[df["month"] == months[-1]]
        prev = df[df["month"] == months[-2]]
        
        # Special handling for count
        if agg == "count":
            c = len(curr)
            p = len(prev)
        else:
            curr_series = curr[series_by_month]
            prev_series = prev[series_by_month]
            c = curr_series.sum() if agg == "sum" else curr_series.mean()
            p = prev_series.sum() if agg == "sum" else prev_series.mean()
        return ((c - p) / p * 100) if p != 0 else 0.0

    d_rev   = mom_delta("revenue")
    d_ord   = mom_delta("order_id", "count")   # count proxy
    d_prof  = mom_delta("profit")
    d_aov   = mom_delta("aov", "mean")
    d_spend = mom_delta("ad_spend")
    d_roas  = mom_delta("roas", "mean")
    d_conv  = mom_delta("conversion_rate", "mean")

    if not show_delta:
        d_rev = d_ord = d_prof = d_aov = d_spend = d_roas = d_conv = 0.0

    k1, k2, k3, k4, k5, k6, k7 = st.columns(7)
    cards = [
        (k1, "Total Revenue",   fmt_currency(total_revenue),   d_rev,   "vs last month", "💰", "kpi-revenue"),
        (k2, "Total Orders",    fmt_number(total_orders),       d_ord,   "vs last month", "📦", "kpi-orders"),
        (k3, "Total Profit",    fmt_currency(total_profit),     d_prof,  "vs last month", "📈", "kpi-profit"),
        (k4, "Avg Order Value", fmt_currency(avg_aov),          d_aov,   "vs last month", "🎯", "kpi-aov"),
        (k5, "Ad Spend",        fmt_currency(total_spend),      d_spend, "vs last month", "📣", "kpi-spend"),
        (k6, f"ROAS",           f"{avg_roas:.2f}x",             d_roas,  "vs last month", "⚡", "kpi-roas"),
        (k7, "Conv. Rate",      f"{avg_conv:.2f}%",             d_conv,  "vs last month", "🔄", "kpi-conv"),
    ]
    for col, label, val, delta, txt, icon, css in cards:
        with col:
            st.markdown(kpi_card(label, val, delta, txt, icon, css), unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ─────────────────────────────────────────
    # ROW 1: TREND + CATEGORY
    # ─────────────────────────────────────────
    st.markdown('<div class="section-header">📈 Sales & Revenue Analytics</div>', unsafe_allow_html=True)

    c1, c2 = st.columns([0.58, 0.42])
    with c1:
        with st.container():
            st.plotly_chart(chart_monthly_trend(df), use_container_width=True)
    with c2:
        with st.container():
            st.plotly_chart(chart_revenue_by_category(df), use_container_width=True)

    # ─────────────────────────────────────────
    # ROW 2: TOP PRODUCTS + REGIONAL
    # ─────────────────────────────────────────
    c3, c4 = st.columns(2)
    with c3:
        st.plotly_chart(chart_top_products(df, n=10), use_container_width=True)
    with c4:
        st.plotly_chart(chart_regional_performance(df), use_container_width=True)

    # ─────────────────────────────────────────
    # ROW 3: MARKETING
    # ─────────────────────────────────────────
    st.markdown('<div class="section-header">📣 Marketing & ROAS Analysis</div>', unsafe_allow_html=True)

    c5, c6 = st.columns(2)
    with c5:
        st.plotly_chart(chart_ad_spend_vs_revenue(df), use_container_width=True)
    with c6:
        st.plotly_chart(chart_roas_by_category(df), use_container_width=True)

    # ─────────────────────────────────────────
    # ROW 4: PROFIT + RATING + PAYMENT + HEATMAP
    # ─────────────────────────────────────────
    st.markdown('<div class="section-header">💹 Profit, Ratings & Channel Mix</div>', unsafe_allow_html=True)

    c7, c8 = st.columns([0.6, 0.4])
    with c7:
        st.plotly_chart(chart_profit_trend(df), use_container_width=True)
    with c8:
        st.plotly_chart(chart_rating_distribution(df), use_container_width=True)

    c9, c10 = st.columns([0.4, 0.6])
    with c9:
        st.plotly_chart(chart_payment_method(df), use_container_width=True)
    with c10:
        st.plotly_chart(chart_subcategory_heatmap(df), use_container_width=True)

    st.plotly_chart(chart_profit_margin_box(df), use_container_width=True)

    # ─────────────────────────────────────────
    # BUSINESS INSIGHTS
    # ─────────────────────────────────────────
    st.markdown('<div class="section-header">🧠 Auto-Generated Business Insights</div>', unsafe_allow_html=True)

    insights = generate_insights(df)
    cols = st.columns(3)
    for idx, ins in enumerate(insights):
        with cols[idx % 3]:
            st.markdown(f"""
            <div class="insight-card">
                <span class="badge {ins['badge']}">{ins['badge_text']}</span>
                <div class="insight-title">{ins['title']}</div>
                <div class="insight-value">{ins['value']}</div>
                <div class="insight-desc">{ins['desc']}</div>
            </div>
            <br>
            """, unsafe_allow_html=True)

    # ─────────────────────────────────────────
    # DATA TABLE
    # ─────────────────────────────────────────
    st.markdown('<div class="section-header">🗂 Filtered Data Explorer</div>', unsafe_allow_html=True)

    display_cols = ["order_id","order_date","product_name","category","sub_category",
                    "state","quantity","unit_price","discount","revenue","profit",
                    "profit_margin","ad_spend","roas","conversion_rate","rating","payment_method"]
    show_df = df[display_cols].copy()
    show_df["order_date"]      = show_df["order_date"].dt.strftime("%Y-%m-%d")
    show_df["revenue"]         = show_df["revenue"].apply(lambda v: f"${v:,.0f}")
    show_df["profit"]          = show_df["profit"].apply(lambda v: f"${v:,.0f}")
    show_df["profit_margin"]   = show_df["profit_margin"].apply(lambda v: f"{v:.1f}%")
    show_df["ad_spend"]        = show_df["ad_spend"].apply(lambda v: f"${v:,.0f}")
    show_df["roas"]            = show_df["roas"].apply(lambda v: f"{v:.2f}x")
    show_df["conversion_rate"] = show_df["conversion_rate"].apply(lambda v: f"{v*100:.2f}%")
    show_df["discount"]        = show_df["discount"].apply(lambda v: f"{v*100:.0f}%")

    st.dataframe(show_df.head(200),
                 use_container_width=True,
                 height=340,
                 hide_index=True)

    # ─────────────────────────────────────────
    # FOOTER
    # ─────────────────────────────────────────
    st.markdown("""
    <hr style='border-color:#2d3050; margin-top:2rem;'>
    <div style='text-align:center; color:#4b5563; font-size:0.75rem; padding:0.5rem 0 1rem;'>
        🛒 Ecommerce Performance Analytics Dashboard &nbsp;·&nbsp;
        Built with Streamlit &amp; Plotly &nbsp;·&nbsp;
        Inspired by Amazon, Blinkit, Zepto &amp; Flipkart analytics systems
    </div>
    """, unsafe_allow_html=True)


if __name__ == "__main__":
    main()
