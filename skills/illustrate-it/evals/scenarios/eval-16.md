# Slide: the PoliciesApi architecture for the quarterly review

The user is preparing the quarterly review deck and asks: "draw the PoliciesApi architecture for my slide, the nice version with icons, I'll paste it in Google Slides and post it in Slack".

What the code and the Terraform of `Billing/PoliciesApi/` say:

| Component | Kind | Talks to |
|---|---|---|
| Partner | external client | `POST /aml/checks` over HTTPS to APIM |
| APIM | API gateway, subscription key | forwards to PoliciesApi |
| PoliciesApi | Azure Functions v4, .NET 8 | reads the sanctions list from Blob Storage; calls the screening provider over HTTPS; writes the check result to Cosmos DB |
| Blob Storage | sanctions list, refreshed daily | — |
| Screening provider | third-party API | — |
| Cosmos DB | AML check results | — |

APIM, PoliciesApi, Blob Storage and Cosmos DB live in the `Billing` Azure subscription; the partner and the screening provider are outside it. The slide is about PoliciesApi.
