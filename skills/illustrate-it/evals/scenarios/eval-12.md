# Document: how a quote premium is built

The user is writing `docs/partners/premium-breakdown.md` for a partner onboarding and asks: "show how the premium of a
quote breaks down into pure premium, loadings, commission and taxes".

Premium of one quote of a product on the `PurePremium` template, in € per year, from the `POST /quotes` response:

| Component | € |
|---|---|
| Pure premium | 64 |
| Loadings | 15 |
| Commission | 30 |
| Premium excluding tax | 109 |
| Taxes | 11 |
| Premium including tax | 120 |
