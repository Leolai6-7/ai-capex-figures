# AI capex — inference margin figures

Four SVG figures for an analysis of large language model inference gross margin and
AI infrastructure capital expenditure, as of July 2026. Generated for use in a
written report; hosted here so the same files can be embedded elsewhere.

| File | Figure |
|---|---|
| `fig1-token-price-decline.svg` | Annual rate of decline in token price at a fixed capability level (9x–900x per year) |
| `fig2-hyperscaler-capex-2026.svg` | 2026 capex guidance for the four largest US hyperscalers |
| `fig3-per-gw-sensitivity.svg` | Required annual revenue per GW, R, across capex (K) and operating cost rate (s) |
| `fig4-per-gw-revenue-vs-cost.svg` | Revenue-side and cost-side ranges per GW, and their overlap |

`python3 make_figs.py` regenerates figures 1, 2 and 3 in place, using nothing
beyond the Python standard library. Figure 4 is hand-authored SVG and is not
generated. Figures are numbered in the order they appear in the report.

## Data sources

- **Figure 1** — Epoch AI, *LLM inference prices have fallen rapidly but unequally
  across tasks*, https://epoch.ai/data-insights/llm-inference-price-trends.
  Used under the Creative Commons Attribution licence. Only the four values stated
  in that write-up are plotted (range 9x–900x per year, median 50x, GPQA Diamond
  40x, post-January-2024 median 200x); no absolute price series is implied.
- **Figure 2** — company capital expenditure guidance for calendar 2026, as
  compiled by Tom's Hardware and ValueAdd VC, cross-checked against Microsoft's
  FY2026 quarterly disclosures. Microsoft's figure is total capital expenditure
  **including finance leases**, which is materially larger than cash paid for
  property, plant and equipment; mixing the two understates the four-company total.
- **Figures 3 and 4** — derived from the report's own per-gigawatt unit economics
  model, `R ≥ (K/L + sK)/(1−m)`. Revenue-side reference values in figure 4 are
  NVIDIA's performance-per-watt illustration and a SemiAnalysis estimate.

Figures 3 and 4 are model output under stated assumptions, not measurements. All
figures are for research discussion and are not investment advice.

## Palette

Colours follow a categorical palette validated for colour-vision deficiency
separation and contrast against the chart surface. Values are printed directly on
the marks in every figure, so no reading depends on colour alone.
