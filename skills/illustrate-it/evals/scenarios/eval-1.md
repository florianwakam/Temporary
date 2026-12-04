# Document: claim lifecycle in the PolicyAdmin README

The user is editing `docs/claims/README.md` and asks: "add a schema of the claim lifecycle to this doc".

What the code says (`Claims/Domain/ClaimStatus.cs` and `Claims/Domain/Claim.cs`):

- A claim is created `Declared`.
- `Declared` → `UnderReview` when a handler is assigned.
- `UnderReview` → `Accepted` when the policy covers the loss, `UnderReview` → `Rejected` otherwise.
- `Accepted` → `Paid` when the payment is sent.
- `UnderReview` → `Declared` when documents are missing (the claim goes back to the policyholder).
- `Paid` and `Rejected` are final.
