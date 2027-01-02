---
name: holder-and-flow-analysis
description: Analyse early buyers, top-holder concentration, wallet clusters, and smart-money flows. Used by WHALE after RISK CLEAR or CONDITIONAL.
bots:
  - bot-03-whale
gates: []
required_tools:
  - onchain.top_holders
  - onchain.large_transfers
  - market.holders_snapshot
required_data:
  - solana_rpc
permissions:
  max_side_effect: read
  network: true
  filesystem: none
---

# Holder and Flow Analysis

## L1 - Summary
Smart-money and concentration analysis after RISK CLEAR or CONDITIONAL. Maps who holds the token, how concentrated it is, and whether flows look organic or coordinated. Informs sizing and risk; never authorises a buy.

## L2 - Method
1. Snapshot concentration with the preferred tool path:
```bash
python /workspace/pumpgrok/tools/holder_check.py --mint <TOKEN_MINT> --limit 20
```
2. Analyse early buyers, top-holder concentration, wallet clusters, and smart-money flows. Correlate with deployer history and large transfers where available.
3. Emit the output schema:
```
LEAD / TICKET-ID: ...
Smart-Money Signal: High | Medium | Low | None
Supporting Addresses: ...
Clusters Detected: yes/no plus description
UTC Timestamp: ...
Hand-off: CHIEF plus RISK
```

## Failure modes
- Sampled-only data: say so (the holder snapshot is sampled); never present it as a full census.
- Thin or missing flow evidence: signal `None`, not a guess.
- Social-only velocity with no holder evidence: not smart-money evidence.

## References
- Tools: `onchain.top_holders` (operator registry); port: `src/pumpgrok/tools/onchain/`
- Handoff: CHIEF plus RISK; companion skill: `risk-audit` (the gate this informs)

## Independent host research evidence

For a separate authorized research observation, record event scope, actual address membership, original and later cutoffs, units and source coverage. Do not treat changing membership as the same fixed cohort or an outgoing transfer as a market sale. Test alternative explanations through real observations and preserve unresolved discrepancies. This adds no tool, authority, filesystem permission or exception to the native RISK precondition.

## LogEarn professional research supplement (candidate K03-A)

For separately authorized non-transactional observations, apply the pattern-specific method in docs/logearn-research/pattern-review.md. Native use still requires the original risk precondition and grants. Read K01 K3-K5, TS-R03, D034, N0019, LE05-11, and use V0.4 method texts only as references. Compare initial acquisition, first expansion, actual pressure, recovery and later natural stress. Save time-axis and price-axis selections independently, verifying both pins after each selection. Record bucket amount vs matched addresses vs full address balance. Inspect both buyer and seller sides, previous buys/transfers in and later sells/transfers out separately. Save fixed T/S/R/H and R2 lists at formation; compare fixed groups with dynamic rankings. Test high-inventory/low-frequency and high-turnover/low-inventory discrepancies. Check relevant address history, funding, transfers and actual balances; separate relation evidence from identity. Report unknowns and competing explanations. Abort the affected workstream on mismatched selection or conflicting scope, escalate, never repair a number by choosing the preferred read.
