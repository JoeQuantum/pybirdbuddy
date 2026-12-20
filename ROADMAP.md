# Client development roadmap

The migration baseline is 0.0.25. The November 2026 review tracked two
stacked drafts. Recheck PR status and the integration manifest before work.

| Stage | Client | HA consumer | Client revision pinned by HA |
| --- | --- | --- | --- |
| Stable | 0.0.25 | 0.1.11 | v0.0.25 |
| Core | [#1](https://github.com/JoeQuantum/pybirdbuddy/pull/1) | [#11](https://github.com/JoeQuantum/ha-birdbuddy/pull/11) | `593bf8df89ef04291a79004df9bfd89c30d1889d` |
| Optional | [#2](https://github.com/JoeQuantum/pybirdbuddy/pull/2) | [#12](https://github.com/JoeQuantum/ha-birdbuddy/pull/12) | `80574d823c5c7e32f711c2ff9dfb77737c386110` |

## Release sequence

1. Review `codex/birdbuddy-modernize` first. Preserve verified account
   binding, modern postcard media, explicit identify/collect operations and
   bounded device workflows. Check compatibility in HA before changing pins.
2. Review `codex/birdbuddy-api-insights` against the core branch. Keep the
   adapter lazy, read-only and request-driven. Bound concurrency and result
   size, coalesce identical reads, key caches by account and language and drain
   requests on unload. See docs/account-insights.md on that branch.
3. At review, core head ea99230 differed from its pin only in CI. Optional
   head 4e6a908 differed from its pin in tests and documentation. Repeat the
   tree comparison if either moves. Verify the built package and both
   consumers before a tag or dependency update.

## Open research

The November API inventory covered 167 root operations. Schema presence alone
does not establish role access, hardware support or safe write semantics.

- **BB-30** Preserve report instants and summary-hour metadata. Distinguish
  empty, partial, unavailable and failed results. Resolve minimum intervals,
  boundaries, retention and timezone behavior using vendor evidence or
  complete comparison history. Repeat cross-feeder checks independently.
- **BB-26/27** Defer energy and camera controls until supported choices,
  roles, completion, timeout and cancellation are verified on capable hardware.
- **BB-34/35/36** A heartbeat cannot identify a visit. Establish routing,
  replay and reconnect semantics before push refresh. Verify session protocol,
  impact and guaranteed cleanup before implementing optional streaming.

Track deployment gates in the [HA roadmap](https://github.com/JoeQuantum/ha-birdbuddy/blob/main/ROADMAP.md).
