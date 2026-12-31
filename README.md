# Fig & Form | Retail margin lab

**Which products can absorb a 30% discount?** A retail case study by Yen (Ellie) Phan using 24,000 simulated orders from a fictional home goods store in 2025.

[Open the interactive dashboard](https://ellieephan.github.io/Retail-Margin-Lab/) · [Download the Power BI project](PowerBI-Project.zip?raw=true) · [Read the SQL](analysis.sql) · [Inspect DAX](measures.dax)

[![Which discounts still pay? — 2 of 4 categories below break-even](overview.svg)](https://ellieephan.github.io/Retail-Margin-Lab/studio.html#Retail)

**[Explore all seven dashboards](https://ellieephan.github.io/Retail-Margin-Lab/studio.html#Retail)** · Expand any comparison below to stay on GitHub.

<details>
<summary><b>30% off</b> · 2 of 4 categories below break-even</summary>

Category | USD per order | Orders | Net sales
--- | ---: | ---: | ---:
Ceramics | -5.95 | 1050 | $36,995
Lighting | -8.39 | 679 | $64,720
Stationery | 2.69 | 789 | $16,444
Textiles | 7.16 | 1051 | $48,498

Observed discount groups in 24,000 simulated orders. Customer and product mix can vary between groups.

</details>

<details>
<summary><b>20% off</b> · 1 of 4 categories below break-even</summary>

Category | USD per order | Orders | Net sales
--- | ---: | ---: | ---:
Ceramics | -1.08 | 1605 | $64,329
Lighting | 5.91 | 1034 | $115,270
Stationery | 5.76 | 1123 | $26,964
Textiles | 14.96 | 1480 | $81,621

Observed discount groups in 24,000 simulated orders. Customer and product mix can vary between groups.

</details>

<details>
<summary><b>10% off</b> · 0 of 4 categories below break-even</summary>

Category | USD per order | Orders | Net sales
--- | ---: | ---: | ---:
Ceramics | 4.1 | 2067 | $94,289
Lighting | 20.77 | 1227 | $157,258
Stationery | 8.61 | 1417 | $38,082
Textiles | 21.72 | 1774 | $110,240

Observed discount groups in 24,000 simulated orders. Customer and product mix can vary between groups.

</details>

<details>
<summary><b>0% off</b> · 0 of 4 categories below break-even</summary>

Category | USD per order | Orders | Net sales
--- | ---: | ---: | ---:
Ceramics | 8.88 | 2680 | $135,523
Lighting | 33.1 | 1673 | $233,972
Stationery | 11.95 | 1915 | $58,317
Textiles | 28.8 | 2436 | $169,873

Observed discount groups in 24,000 simulated orders. Customer and product mix can vary between groups.

</details>

## The decision

Test smaller discounts on lighting and ceramics before rolling out a storewide sale. At 30% off, both categories lost money on the average order, even before marketing and overhead. Textiles retained the most contribution at that discount.

| Contribution per order | Full price | 10% off | 20% off | 30% off |
| --- | ---: | ---: | ---: | ---: |
| Lighting | $33.10 | $20.77 | $5.91 | −$8.39 |
| Ceramics | $8.88 | $4.10 | −$1.08 | −$5.95 |
| Stationery | $11.95 | $8.61 | $5.76 | $2.69 |
| Textiles | $28.80 | $21.72 | $14.96 | $7.16 |

For a follow-up test, randomly assign eligible visitors to full price or a 10% discount. Compare contribution per visitor after the return window closes, including visitors who bought nothing. The synthetic orders contain no traffic or conversion data, so this analysis cannot estimate incremental demand.

## Follow the numbers

List sales of $1,878,959.50 less $216,863.59 in discounts and $209,699.23 in refunds left **$1,452,396.68 in net sales**. After product costs, logistics and payment processing, **$287,596.01** remained, a **19.8% contribution margin**.

- **SQL** joins orders to products and returns, reconciles cents, ranks discount bands with DENSE_RANK and compares months with LAG. Each order contains one item. Returns restore inventory at cost. Fees and shipping remain expenses.
- **Power BI** includes two report pages, a channel slicer on each and 14 DAX measures. The import model contains the same 576 rows as [portfolio.csv](portfolio.csv), grouped by month, product category, channel and discount percentage. Rates use totals in the selected context.
- **Web dashboard** provides a separate interactive waterfall, discount matrix, margin trend and pricing slider. The slider applies one discount to all selected orders with unchanged returns and volume. It approximates the change in the 2.9% processing fee before individual order rounding.

## Run the project

1. Download [build.py](build.py) and [analysis.sql](analysis.sql) together and run `python build.py` with Python 3.11 or later. The script creates three in-memory SQLite tables with a fixed seed, prints the analyses, checks the totals and writes portfolio.csv. No packages or credentials are required.
2. Extract [PowerBI-Project.zip](PowerBI-Project.zip?raw=true). Keep the folders together, open **Margin.pbip** in Power BI Desktop and select **Refresh**. The Power Query partition embeds a fixed snapshot of the CSV. Rebuilding the CSV does not change the packaged snapshot. To use new results, replace the Source step with a CSV import and retain the headers and types.
3. Open [index.html](https://ellieephan.github.io/Retail-Margin-Lab/) for the browser version. Its snapshot matches the original SQL export.

The report definitions passed Microsoft JSON schema checks. The semantic model and DAX have not been run in Power BI Desktop. All figures describe simulated transactions. No company or customer records were used.
