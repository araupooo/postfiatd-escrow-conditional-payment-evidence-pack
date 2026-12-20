# Postfiatd escrow and conditional-payment evidence pack

Date: 2026-12-20. Pinned postfiatd `0085a1ff885d6a446369cf73a4430f75af22be55`.
Labels: verified (model/pinned text), documented-only, unproven, modelled.

## Protocol map
| Area | Source | Rule | Label |
|---|---|---|---|
| create expiry validation | `src/xrpld/app/tx/detail/Escrow.cpp:152-167` | no CancelAfter+FinishAfter -> temBAD_EXPIRATION; CancelAfter<=FinishAfter -> temBAD_EXPIRATION; no FinishAfter requires Condition | verified pinned text/model |
| finish/cancel timing | Escrow.cpp:463-466 | after(closeTime, CancelAfter/FinishAfter) gates | verified pinned text/model |
| crypto-condition | Escrow.cpp condition/fulfillment | SHA-256 preimage model in harness | modelled (not PREIMAGE-SHA-256 wire format) |
| reserve | Fees.h:49-52 | reserve+ownerCount*increment | verified formula/model |
| amendment gating | Handler.h:82 | rpcAMENDMENT_BLOCKED | verified model |

## Negative cases
wrong fulfillment, duplicate finish, expired escrow cancel (too-early vs cancelled), expiry validation temBAD_EXPIRATION, insufficient reserve, amendment-blocked — verified local model logs/harness.json.

## What this does not prove
Live escrow execution, exact crypto-condition wire encoding, token escrow, production timing unproven; no funds moved.
