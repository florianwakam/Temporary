# Presentation: .NET 11 and C# 15

Date: 2026-11-19 · Length: 10 minutes (about 9 min 10 s of talk, the rest for questions) · Audience: the Billing team · Language: French.

What .NET 11 and C# 15 bring, read through one thread: errors move from run time to compile time, and silent failures become visible ones. Built from the article [.NET 11 et C# 15 : le compilateur connaît enfin tous vos cas](https://metoz.fr/articles/dotnet-11-csharp-15-whats-new.html). Design: dark violet and paper light, violet and amber accents, Space Grotesk, Inter and JetBrains Mono.

Each slide reads without the speaker: its title states the message and every figure carries its source. Below, each slide comes with its message in text, for readers who do not see the image.

## Accessibility

- Text contrast is at least 4.5:1, or 3:1 for large text; amber and violet text sit on dark or white backgrounds only.
- No text is smaller than 24 px on a 1920 × 1080 slide.
- No information relies on colour alone: before and after carry an "AVANT" / "APRÈS" label, the plumbing frames are hatched, the hidden exceptions carry a ⚠ and the word "cache".
- In `slides.html`, each slide is a labelled region; the code is real text, not an image.

## Slides

| #   | Slide                             | Minutes |
| --- | --------------------------------- | ------- |
| 1   | Cover                             | 0.25    |
| 2   | .NET 8 and 9 out of support       | 0.6     |
| 3   | closed: no more default arm       | 0.9     |
| 4   | union: failures in the signature  | 0.9     |
| 5   | with(…) and labelled break        | 0.65    |
| 6   | Runtime async: 13 frames to 5     | 0.9     |
| 7   | SDK and Process in one call       | 0.6     |
| 8   | NuGet quarantine                  | 0.75    |
| 9   | Math.Round: 655.93 becomes 655.92 | 0.85    |
| 10  | Silent becomes visible            | 0.85    |
| 11  | A five-step migration harness     | 0.9     |
| 12  | Everything ready for .NET 11      | 0.6     |
| 13  | Close                             | 0.35    |
| 14  | References                        | 0.1     |

1. Cover

   ![Dark violet cover: ".NET 11 & C# 15, le compilateur connaît enfin tous vos cas", with a hexagon outline.](01-cover.webp)

2. .NET 8 and 9 out of support

   ![Timeline from 2024 to 2028: .NET 8 and .NET 9 bars end on 10/11/2026 at the "today" line; .NET 10 LTS and .NET 11 STS both run to 14/11/2028.](02-calendar.webp)

   .NET 8 et 9 ne sont plus supportés depuis le 10 novembre 2026. Une STS vit deux ans : .NET 10 et .NET 11 s'arrêtent le même jour, passer en 11 ne coûte aucun mois de support.

3. closed: no more default arm

   ![Before and after code: an abstract record hierarchy whose switch needs a "_ => throw new UnreachableException()" arm, then a closed record whose switch lists the three cases only.](03-closed.webp)

   Une hiérarchie `closed` ne se dérive que dans son assembly : le compilateur connaît tous les cas, le switch n'a plus de default, et un nouveau cas casse chaque switch qui l'oublie (CS8509).

4. union: failures in the signature

   ![Before: "Receipt Charge(Order order)" shows Receipt and hides two exceptions in dashed amber boxes. After: "public union PaymentResult(Receipt, Declined, GatewayTimeout)" shows the three cases in solid violet.](04-union.webp)

   Une `union` est exactement l'un de ses types : un refus de paiement devient un résultat que le switch doit traiter, plus une exception cachée.

5. with(…) and labelled break

   ![Two cards: a HashSet built with "[with(StringComparer.OrdinalIgnoreCase), ...]" instead of a constructor call, and nested loops left with "break outer;" instead of a goalReached flag.](05-syntax.webp)

   Les collection expressions prennent des arguments de constructeur ; `break outer;` remplace le booléen de sortie, et IDE0410 repère les endroits à simplifier.

6. Runtime async: 13 frames to 5

   ![A stack of 13 bars, 8 of them hatched as plumbing, next to 5 solid bars named InnerAsync, MiddleAsync, OuterAsync, Main and Main(String[] args); the csproj setting Features runtime-async=on.](06-async.webp)

   Avec `runtime-async=on`, le runtime gère l'async : la pile d'appels vivante passe de 13 frames, dont 8 de plomberie, à 5 frames, toutes à vous.

7. SDK and Process in one call

   ![Eight lines of ProcessStartInfo code replaced by one call to Process.RunAndCaptureTextAsync; two cards: CLI compiled with NativeAOT and MSBuild server kept warm, both on by default, with their opt-out variables.](07-sdk.webp)

   Le CLI dotnet démarre en NativeAOT et le serveur MSBuild reste chaud, par défaut ; lancer un processus et lire sa sortie tient en un appel.

8. NuGet quarantine

   ![A 72-hour dashed amber zone labelled "version ignorée à la résolution", followed by a violet zone "éligible à la mise à jour"; a note that chalk and debug, compromised on npm on 8 September 2025, were pulled the same day; the dotnet nuget command with --min-publish-age-hours 72.](08-nuget.webp)

   `--min-publish-age-hours` fait ignorer les versions trop fraîches : la plupart des paquets piégés sont retirés avant la fin de la quarantaine. Renovate fait déjà pareil avec minimumReleaseAge.

9. Math.Round: 655.93 becomes 655.92

   ![Violet statement slide: Math.Round(655.925, 2, MidpointRounding.AwayFromZero) gives 655.93 before .NET 11 and 655.92 in .NET 11; about 5 % of values were rounded incorrectly.](09-math.webp)

   655,925 est stocké 655,92499999… : la réponse de .NET 11 est la bonne. Des primes calculées en double peuvent changer d'un centime.

10. Silent becomes visible

    ![A table comparing .NET 10 and .NET 11: double to decimal keeps full precision, double to short saturates at 32767, a failing BackgroundService exits non-zero, a corrupt ZIP throws InvalidDataException, a bad DateOnly.TryParse throws, minimum CPU becomes x86-64-v2.](10-surface.webp)

    Les breaking changes de .NET 11 rendent visibles des erreurs qui passaient en silence : à faire, littéraux `1.23m`, audit des casts, gestion d'InvalidDataException, alertes sur les exit codes.

11. A five-step migration harness

    ![Five numbered cards linked by arrows: pinned SDK, multi-targeting net10.0 and net11.0, characterization tests, exhaustive switches as errors, NuGet quarantine; the csproj lines TargetFrameworks and WarningsAsErrors CS8509;CS8655.](11-harness.webp)

    SDK épinglé, multi-cible, tests de caractérisation, switch exhaustifs en erreurs, quarantaine NuGet : on retire net10.0 quand tout est vert sur les deux cibles.

12. Everything ready for .NET 11

    ![A table of components, minimum version and BillingApi status in PR 5601, every row marked ready: SDK 11.0.100, Docker images sdk:11.0.100 and runtime-deps:11.0-resolute-chiseled-extra, Microsoft packages 11.0.0, Datadog tracer 3.58.0 (3.55.0 needed to start, 3.58.0 for .NET 11 GA), CPU x86-64-v2.](12-ready.webp)

    SDK, images, paquets Microsoft, traceur Datadog 3.58.0 et CPU : tout est prêt dans la PR 5601.

13. Close

    ![Lehman's law of continuing change in French, then the punchline "Laissez le compilateur compter vos cas."](13-close.webp)

14. References

    ![The list of sources grouped by article, Microsoft documentation, supply chain and Lehman's law, plus the changes not covered.](14-refs.webp)

## Sources

| Claim                                                                                            | Source                                                                                                                                                   |
| ------------------------------------------------------------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Starting point of the deck                                                                       | Métoz, F. (2026). [.NET 11 et C# 15 : le compilateur connaît enfin tous vos cas](https://metoz.fr/articles/dotnet-11-csharp-15-whats-new.html), metoz.fr |
| .NET 11 GA 2026-11-10, STS two years; .NET 10 and 11 end 2028-11-14; .NET 8 and 9 end 2026-11-10 | [.NET support policy](https://dotnet.microsoft.com/en-us/platform/support/policy/dotnet-core)                                                            |
| `closed`, `union`, `with(…)`, labelled `break`, IDE0410                                          | [What's new in C# 15](https://learn.microsoft.com/dotnet/csharp/whats-new/csharp-15)                                                                     |
| Runtime async, 13 to 5 frames, libraries compiled with it                                        | [What's new in the .NET 11 runtime](https://learn.microsoft.com/dotnet/core/whats-new/dotnet-11/runtime)                                                 |
| NativeAOT CLI, MSBuild server, `--min-publish-age-hours`                                         | [What's new in the .NET 11 SDK](https://learn.microsoft.com/dotnet/core/whats-new/dotnet-11/sdk)                                                         |
| `Process.RunAndCaptureTextAsync`, ZIP CRC32 check                                                | [What's new in the .NET 11 libraries](https://learn.microsoft.com/dotnet/core/whats-new/dotnet-11/libraries)                                             |
| Math.Round 655.93 to 655.92, about 5 % wrong before                                              | [Math.Round with digits](https://learn.microsoft.com/dotnet/core/compatibility/core-libraries/11/math-round-digits)                                      |
| `(decimal)1.23`, short saturation, BackgroundService exit code, DateOnly.TryParse, x86-64-v2     | [Breaking changes in .NET 11](https://learn.microsoft.com/dotnet/core/compatibility/11)                                                                  |
| chalk and debug compromised on 2025-09-08, pulled the same day                                   | [GHSA-4x49-vf9v-38px](https://github.com/debug-js/debug/security/advisories/GHSA-4x49-vf9v-38px), [chalk#656](https://github.com/chalk/chalk/issues/656) |
| Renovate `minimumReleaseAge`, 3 days for npm in `config:best-practices`                          | [Renovate security presets](https://docs.renovatebot.com/presets-security/)                                                                              |
| Datadog tracer: crash before 3.55.0 on .NET 11, .NET 11 support in 3.58.0 (2026-11-16)           | [dd-trace-dotnet#9305](https://github.com/DataDog/dd-trace-dotnet/pull/9305), [v3.58.0](https://github.com/DataDog/dd-trace-dotnet/releases/tag/v3.58.0) |
| Law of continuing change                                                                         | Lehman, M. M. (1974). [Lehman's laws of software evolution](https://en.wikipedia.org/wiki/Lehman%27s_laws_of_software_evolution)                         |

Fact-checked on 2026-11-19 against the Microsoft pages above. One correction to the source article: "publish skips the full Build target" is not on by default in .NET 11 GA; it is opt-in (`UseOptimizedPublish`) and only for Native AOT publish, on by default from .NET 12. The deck leaves it to the references slide. The 13-to-5 frames concern the live stack (debugger, profiler); exception stack traces were already cleaned before runtime async.

## Timing

Speaker notes add up to about 550 seconds (9 min 10 s), which leaves about 50 s for questions. Short of time: skip slide 5, which saves 40 s.

## Questions to expect

| Question                                               | Answer                                                                                                                                                      |
| ------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Should we move to .NET 11 or stay on .NET 10 LTS?      | Same end of support (2028-11-14), so the choice is about features and breaking changes, not support length.                                                 |
| Do our prices change with the new Math.Round?          | Only for amounts rounded in `double` near a midpoint; amounts in `decimal` are not affected. The multi-target characterization tests answer it per service. |
| Does `--min-publish-age-hours` block a pinned version? | No: it filters the choice of floating versions; a pinned or transitive version still restores. Renovate's minimumReleaseAge covers the pinned bumps.        |
| Is runtime async on by default?                        | No, it is an opt-in in the csproj on `net11.0`; the .NET libraries themselves already ship with it.                                                         |

## Rendering

`slides.html` holds all the slides in one page. Opened in a browser, `slides.html` plays as a presentation: → or Space to advance, ← to go back, F for full screen. Each slide renders to a 1920 × 1080 PNG with headless Chrome, every click step shown, then converts to WebP at quality 90 with the pinned ffmpeg of `illustrate-it`, and the PNG is deleted:

```bash
for i in $(seq 1 14); do "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --hide-scrollbars --window-size=1920,1080 --virtual-time-budget=4000 --screenshot="slide-$i.png" "file://$PWD/slides.html#s$i" && mise exec -C "$(git rev-parse --show-toplevel)/.agents/skills/illustrate-it" -- ffmpeg -loglevel error -y -i "$PWD/slide-$i.png" -c:v libwebp -quality 90 "$PWD/slide-$i.webp" && rm "slide-$i.png"; done
```
