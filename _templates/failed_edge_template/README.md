# <ID> <Edge name>

| Field | Value |
|---|---|
| Status | DEAD / SHELVED (power) / PENDING |
| Failure mode | <PRIMARY> (+ <SECONDARY>) |
| Market | |
| Horizon | |
| Tested | <date(s)> |
| Pre-registered | yes (<file>, sha256) / no (exploratory) |
| Configs / comparisons | |
| Source repo | the research server <path> |
| Sample data | <source> · <instruments> · <period> · <bar/tick resolution> · <n trades or observations> · <in-sample / out-of-sample / sealed> |
| Latency design | <decision bar> · <holding period> · <order type: market/limit/maker/taker> · <latency sensitivity: none / ms / s / bar-close> |

## The claim
One or two sentences: what the edge was supposed to be.

## What it is about
Plain-English description of the idea, where it comes from (retail teaching, paper, vendor system), and the trader it is aimed at.

## How it was tested
Data, splits, costs, controls (random-direction twin, scrambled dates, planted edge), the script.

## Result
The numbers, each copied from a cited file (path: line or key).

## Why it does not work
The mechanism, in plain words. Mark any part that is inference.

## What would revive it
The specific evidence that would reopen it, or "nothing; closed".

## Evidence
- the research server path(s) to scripts, outputs and preregs
- copies under evidence/<ID>/ when small
