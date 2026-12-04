# Document: anatomy of a quote request

The user is writing `docs/quotes/README.md` for new partners and asks: "show what a quote request is made of, part by
part, with what each part does".

What the code says (`PricingApi/Quotes/QuoteRequest.cs`):

- `partnerCode`: identifies the partner; APIM checks it against the subscription key.
- `product`: the product to price (`device`, `travel`, `rental`).
- `insuredObject`: what is insured (a device model and purchase price, a trip, a flat).
- `startDate`: when cover starts; must be today or later.
- `options`: optional coverages added on top of the base cover.
- `channel`: where the sale happens (`web`, `store`, `api`), used by the tariff.
