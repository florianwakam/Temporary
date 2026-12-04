# Document: how the token bucket rate limiter works

The user is writing `docs/rate-limiting.md` and asks: "illustrate how our rate limiter works inside, step by step".

What the code says (`Api/RateLimiting/TokenBucket.cs`):

- The bucket holds at most 10 tokens and starts full.
- Every request takes one token; with no token left, the request is rejected with HTTP 429.
- A background timer adds one token every 100 ms, never above 10.
