# Pull request: move tariff reads behind a Redis cache

The branch is ready and the user asks: "write the PR description, with a diagram of what changes".

Diff summary:

- `BillingApi/Tariffs/TariffReader.cs` (modified): reads `IDistributedCache` (Redis) first; on a miss, reads Cosmos DB
  container `tariffs`, then writes the entry back to Redis with a 1-hour TTL.
- `BillingApi/Program.cs` (modified): registers `AddStackExchangeRedisCache` with the connection string from
  configuration key `Redis:ConnectionString`.
- `BillingApi.Tests/Tariffs/TariffReaderTests.cs` (added): hit, miss and refill tests.

Before the change, every quote request (`POST /quotes`, through APIM) read Cosmos DB directly.
