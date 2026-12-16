# Cash, cards or qvik? Winning Hungary's small merchants

An independent case study on Hungary's payments market, written as a consulting-style recommendation.

**Question:** Many small Hungarian merchants still rely on cash. Should they adopt card payments, the new qvik instant-payment option, or both, and how should a card network respond?

**Answer in one line:** The gap is micro-merchants and small purchases, and the main barrier is cost. A card network should win these merchants with simple, low-fixed-cost acceptance priced for small tickets, and treat qvik as a small threat today that needs close tracking.

> Independent student project using public data only. Not affiliated with or endorsed by any company or the Magyar Nemzeti Bank (MNB).

## Key findings

**1. Card acceptance is getting more expensive for the smallest merchants.**
Merchants with HUF 0–1m quarterly electronic turnover paid 3.4% of turnover in 2024, up from 2.6% in 2021. The MNB's 2030 target is up to 1.5%.

![Small merchant cost trend](charts/01_small_merchant_cost_trend.png)

**2. The smallest merchants pay almost 6x what the largest pay** (3.4% vs 0.6% in 2024).

![Cost by merchant size](charts/02_cost_by_merchant_size.png)

**3. Small purchases are where cash still dominates.** Only 37% of in-store purchases under HUF 5,000 were paid electronically in 2024, compared with 55–67% for larger purchases.

![Electronic share by ticket size](charts/03_electronic_share_by_ticket.png)

**4. Electronic payments are growing but remain a minority of transactions** (42% of transactions by number in 2024, up from 31% in 2021). Domestic card purchases nearly doubled from 995m in 2019 to 1.97bn in 2024, about 15% a year.

![Electronic share trend](charts/04_electronic_share_trend.png)

**5. For a small café, the fee gap is real money.** At HUF 4m a year of electronic turnover, moving from 3.4% to 1.5% saves about HUF 76,000 a year.

![Merchant cost model](charts/05_merchant_cost_model.png)

**6. qvik is tiny today but backed by the central bank.** About 65,000 qvik QR/NFC/link payments in 2024 (0.003% of card purchase volume), but 31,000+ acceptance points by mid-2025, and the MNB advises merchants to consider it to reduce costs.

## Recommendation

1. **Remove the hardware barrier:** promote phone-as-terminal acceptance through acquirer partners.
2. **Price for small tickets:** one simple, published rate for the smallest merchants, aimed at the MNB's 1.5% target.
3. **Sell on trust and reach:** fraud protection, and one card that works in store, online and abroad.

**Track:** card acceptance rate among relevant merchants (52% in 2025), smallest-merchant cost (3.4%), electronic share under HUF 5,000 (37%), and qvik's share of small-ticket payments.

The full argument, including options considered and risks, is in the slide deck.

## Method

1. Framed the question as an issue tree: merchant economics, consumer behaviour, competitive response.
2. Collected figures from the MNB Payment Systems Reports (2024, 2025) and the Mastercard Digital Payment Index Hungary 2025 into CSV files, one source per row.
3. Calculated growth rates, ratios and a simple merchant cost model in Python (`src/analysis.py`).
4. Built an 11-slide recommendation deck.

## Repository structure

```
data/      sourced figures (CSV, with a source column) and model assumptions
src/       analysis.py: prints key metrics and builds the charts
charts/    chart images used in this README and the deck
```

Run it:

```bash
pip install -r requirements.txt
python src/analysis.py
```

## Assumptions and limitations

- Café turnover (HUF 1m electronic per quarter) is an assumption, set at the top of the MNB's smallest-merchant band.
- The 0.5% qvik merchant fee is illustrative only. The MNB publishes no merchant fee for qvik; each bank sets its own offer.
- Public, aggregate data only. No merchant interviews yet; that is the natural next step.
- Some figures were read from report text and charts; see the `source` column in `data/`.

## Sources

- Magyar Nemzeti Bank, *Payment Systems Report 2025*: https://www.mnb.hu/letoltes/mnb-payment-systems-report-2025-digital-final.pdf
- Magyar Nemzeti Bank, *Payment Systems Report 2024*: https://www.mnb.hu/letoltes/payment-systems-report-2024.pdf
- Mastercard, *Digital Payment Index Hungary 2025*: https://www.mastercard.com/content/dam/mccom/eu/hungary/pdfs/20261120_dpi_report_eng%202025_Final.pdf
- Portfolio.hu, "Cash is back in vogue in Hungary", January 2026: https://www.portfolio.hu/en/economy/20260119/cash-is-back-in-vogue-in-hungary-what-is-going-on-here-811561

## About

An independent research project by Michael Awodeji, Computer Science student at ELTE, Budapest, based on public central bank and industry data.
