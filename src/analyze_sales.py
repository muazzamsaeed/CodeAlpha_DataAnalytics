from collections import defaultdict
from csv import DictReader
from datetime import datetime
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "sales_data.csv"
OUTPUT_DIR = BASE_DIR / "output"


def money(value):
    return f"${value:,.2f}"


def read_sales_data():
    rows = []
    with DATA_PATH.open(newline="", encoding="utf-8") as file:
        reader = DictReader(file)
        for row in reader:
            units_sold = int(row["Units_Sold"])
            unit_price = float(row["Unit_Price"])
            cost_per_unit = float(row["Cost_Per_Unit"])
            order_date = datetime.strptime(row["Order_Date"], "%Y-%m-%d")

            row["Order_Date"] = order_date
            row["Month"] = order_date.strftime("%b")
            row["Month_Number"] = order_date.month
            row["Units_Sold"] = units_sold
            row["Unit_Price"] = unit_price
            row["Cost_Per_Unit"] = cost_per_unit
            row["Revenue"] = units_sold * unit_price
            row["Profit"] = units_sold * (unit_price - cost_per_unit)
            rows.append(row)

    return rows


def group_sum(rows, key, value):
    totals = defaultdict(float)
    for row in rows:
        totals[row[key]] += row[value]
    return dict(totals)


def create_bar_chart(title, data, filename, color="#2563eb"):
    labels = list(data.keys())
    values = list(data.values())
    max_value = max(values) if values else 1

    width = 900
    height = 520
    margin_left = 90
    margin_bottom = 105
    chart_width = width - margin_left - 45
    chart_height = height - 120 - margin_bottom
    bar_gap = 16
    bar_width = max(24, (chart_width - bar_gap * (len(labels) - 1)) / len(labels))

    bars = []
    for index, (label, value) in enumerate(zip(labels, values)):
        bar_height = (value / max_value) * chart_height
        x = margin_left + index * (bar_width + bar_gap)
        y = height - margin_bottom - bar_height
        label_x = x + bar_width / 2
        value_y = max(72, y - 10)
        bars.append(
            f"""
            <rect x="{x:.1f}" y="{y:.1f}" width="{bar_width:.1f}" height="{bar_height:.1f}" fill="{color}" rx="4" />
            <text x="{label_x:.1f}" y="{value_y:.1f}" text-anchor="middle" font-size="13" fill="#111827">{money(value)}</text>
            <text x="{label_x:.1f}" y="{height - 68}" text-anchor="middle" font-size="13" fill="#374151" transform="rotate(-25 {label_x:.1f} {height - 68})">{label}</text>
            """
        )

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">
    <rect width="100%" height="100%" fill="#ffffff" />
    <text x="{width / 2}" y="42" text-anchor="middle" font-size="26" font-family="Arial" font-weight="700" fill="#111827">{title}</text>
    <line x1="{margin_left}" y1="{height - margin_bottom}" x2="{width - 35}" y2="{height - margin_bottom}" stroke="#9ca3af" />
    <line x1="{margin_left}" y1="75" x2="{margin_left}" y2="{height - margin_bottom}" stroke="#9ca3af" />
    {"".join(bars)}
    </svg>"""

    (OUTPUT_DIR / filename).write_text(svg, encoding="utf-8")


def create_line_chart(title, month_data, filename):
    width = 900
    height = 520
    margin_left = 80
    margin_bottom = 80
    chart_width = width - margin_left - 50
    chart_height = height - 130 - margin_bottom

    values = [value for _, value in month_data]
    max_value = max(values) if values else 1
    step = chart_width / (len(month_data) - 1)
    points = []

    for index, (_, value) in enumerate(month_data):
        x = margin_left + index * step
        y = height - margin_bottom - (value / max_value) * chart_height
        points.append((x, y, value))

    line_points = " ".join(f"{x:.1f},{y:.1f}" for x, y, _ in points)
    markers = []
    for (x, y, value), (month, _) in zip(points, month_data):
        markers.append(
            f"""
            <circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="#2563eb" />
            <text x="{x:.1f}" y="{y - 13:.1f}" text-anchor="middle" font-size="12" fill="#111827">{money(value)}</text>
            <text x="{x:.1f}" y="{height - 48}" text-anchor="middle" font-size="13" fill="#374151">{month}</text>
            """
        )

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">
    <rect width="100%" height="100%" fill="#ffffff" />
    <text x="{width / 2}" y="42" text-anchor="middle" font-size="26" font-family="Arial" font-weight="700" fill="#111827">{title}</text>
    <line x1="{margin_left}" y1="{height - margin_bottom}" x2="{width - 35}" y2="{height - margin_bottom}" stroke="#9ca3af" />
    <line x1="{margin_left}" y1="75" x2="{margin_left}" y2="{height - margin_bottom}" stroke="#9ca3af" />
    <polyline points="{line_points}" fill="none" stroke="#2563eb" stroke-width="4" />
    {"".join(markers)}
    </svg>"""

    (OUTPUT_DIR / filename).write_text(svg, encoding="utf-8")


def main():
    OUTPUT_DIR.mkdir(exist_ok=True)
    rows = read_sales_data()

    total_revenue = sum(row["Revenue"] for row in rows)
    total_profit = sum(row["Profit"] for row in rows)
    total_units = sum(row["Units_Sold"] for row in rows)
    average_order_value = total_revenue / len(rows)

    monthly_totals = defaultdict(float)
    month_names = {}
    for row in rows:
        monthly_totals[row["Month_Number"]] += row["Revenue"]
        month_names[row["Month_Number"]] = row["Month"]
    monthly_revenue = [(month_names[number], monthly_totals[number]) for number in sorted(monthly_totals)]

    revenue_by_region = dict(sorted(group_sum(rows, "Region", "Revenue").items(), key=lambda item: item[1], reverse=True))
    top_products = dict(sorted(group_sum(rows, "Product", "Revenue").items(), key=lambda item: item[1], reverse=True))
    profit_by_category = dict(sorted(group_sum(rows, "Product_Category", "Profit").items(), key=lambda item: item[1], reverse=True))

    best_month = max(monthly_revenue, key=lambda item: item[1])
    best_region, best_region_revenue = next(iter(revenue_by_region.items()))
    best_product, best_product_revenue = next(iter(top_products.items()))
    best_category, best_category_profit = next(iter(profit_by_category.items()))

    create_line_chart("Monthly Revenue Trend", monthly_revenue, "monthly_revenue.svg")
    create_bar_chart("Revenue by Region", revenue_by_region, "revenue_by_region.svg", "#059669")
    create_bar_chart("Top Products by Revenue", dict(list(top_products.items())[:6]), "top_products.svg", "#dc2626")
    create_bar_chart("Profit by Product Category", profit_by_category, "profit_by_category.svg", "#7c3aed")

    report = f"""
SALES DATA ANALYSIS SUMMARY REPORT

Total Revenue: {money(total_revenue)}
Total Profit: {money(total_profit)}
Total Units Sold: {total_units:,}
Average Revenue per Order: {money(average_order_value)}

Best Sales Month: {best_month[0]} with {money(best_month[1])} revenue
Best Region: {best_region} with {money(best_region_revenue)} revenue
Best Product: {best_product} with {money(best_product_revenue)} revenue
Most Profitable Category: {best_category} with {money(best_category_profit)} profit

Business Recommendations:
1. Focus more marketing campaigns on the best-performing region: {best_region}.
2. Keep strong stock levels for the best-selling product: {best_product}.
3. Increase promotion for lower-performing regions to balance sales growth.
4. Give priority to the most profitable category: {best_category}.
5. Study the high-performing month, {best_month[0]}, to repeat successful sales strategies.
""".strip()

    (OUTPUT_DIR / "summary_report.txt").write_text(report, encoding="utf-8")

    print(report)
    print()
    print(f"Charts and report saved in: {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
