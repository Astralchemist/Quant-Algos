# The question, and how it moved

## Where it started
Whether 1-second round-trip volume on Kalshi (and Polymarket) could be traded —
in and out inside a second — and whether the volume markers could be reverse-engineered
to reveal something exploitable.

## First mutation: from volume to orderflow
Wallet-level analysis and volume reconstruction gave way to a better-posed question:
is there a **common, repeating underlying pattern** in delayed fills and resting orders?
That is a question about adverse selection, and it is measurable.

## Second mutation: from taker to maker
The cost tables (`cost-structure.md`) killed every taker route outright. Everything
after that point assumes the **maker** seat — fee zero, earning the tick rather than
paying it — because it is the only structurally favored position.

## Final form
> For a maker quoting the Kalshi daily-temperature complex, does adverse selection
> on filled flow exceed the 0.50¢ half-tick earned — and if not, at what inventory
> holding period does it start to?

That is what the 24h capture was built to answer. It got 13% of the way.
