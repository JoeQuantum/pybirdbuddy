# pybirdbuddy-plus

An unofficial asynchronous Python client for Bird Buddy Plus. This fork of
[jhansche/pybirdbuddy](https://github.com/jhansche/pybirdbuddy) is maintained by
[JoeQuantum](https://github.com/JoeQuantum/pybirdbuddy) under the
[MIT-0 license](https://github.com/JoeQuantum/pybirdbuddy/blob/main/LICENSE.upstream).
It keeps the upstream `birdbuddy` import. Use a dedicated environment because
`pybirdbuddy` and `pybirdbuddy-plus` install the same Python module.

## Install and read feeder status

Python 3.10 or newer is required.

```sh
python -m pip install pybirdbuddy-plus==0.4.0
```

Set `BIRDBUDDY_EMAIL` and `BIRDBUDDY_PASSWORD` privately. Avoid logging raw
responses or signed media links. Anyone with a link may be able to view
the media until it expires.

```python
import asyncio
import os

from birdbuddy.client import BirdBuddy


async def main():
    client = BirdBuddy(os.environ["BIRDBUDDY_EMAIL"], os.environ["BIRDBUDDY_PASSWORD"])
    await client.refresh()
    print(f"Connected to {len(client.feeders)} feeders")


asyncio.run(main())
```

Only password login is supported. Google and other SSOs are not
supported. If you've already set up your Bird Buddy with SSO, one option could be
to register a new account with a password, and then redeem an invite code to your
Bird Buddy under the new account. Some fields will be missing (such as firmware
versions and off-grid status).

The `feeders` property is a dictionary keyed by feeder ID, with these fields:

```graphql
fragment ListFeederFields on FeederForPrivate {
  battery {
    charging    # Boolean
    percentage  # Int (93)
    state       # String (enum: "HIGH")
  }
  food {
    state       # String (enum: "LOW")
  }
  id            # String (UUID)
  name          # String
  signal {
    state       # String (enum: "HIGH")
    value       # Int (rssi: -41)
  }
  state         # String (enum: "READY_TO_STREAM")
  temperature {
    value       # Int
  }
}
```

## Optional account insights

The separate `AccountInsights` adapter provides eight explicit read-only queries:
hardware, preferences, species, named birds, weekly recap, yearly review, feeder
reports and remote connection metadata. Construction performs no request; reads
use bounded account/language-scoped caches and never add background polling or
mutations. See [the account-insights contract](docs/account-insights.md) for
examples, selected fields, resource limits and fixture-validation limitations.

## Translations

API responses can return translated strings by setting the client's
`language_code` property.
Language codes are parsed using [`langcodes`](https://pypi.org/project/langcodes/)

```python
from birdbuddy.client import BirdBuddy

async def main():
    bb = BirdBuddy("user@email.com", "Pa$$w0rd")
    bb.language_code = "de"

    collections = await bb.refresh_collections()
    birds = [c.species.name for c in collections.values()]
    print(birds)
```

## Transient failures and token rotation

Queries allow up to three attempts with jittered exponential delays. A 429
allows at most one retry. Delays honor Retry-After and reads return the error
if the wait would exceed 30 seconds. Each attempt times out after 30 seconds.

The client never resends a mutation automatically, even on expiry. Check
the action in the app before retrying. Sign-in and renewal share a lock
and a cooldown. After an ambiguous renewal, the next request can use a
fresh password sign-in. Token-only callers need a new token pair. The old
pair stays intact until a complete replacement passes account checks.
