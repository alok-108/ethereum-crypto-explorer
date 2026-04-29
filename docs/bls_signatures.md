# BLS Signatures (Conceptual)

Used by Ethereum validators for efficient signature aggregation.

- Based on pairing‑friendly elliptic curves (BLS12‑381)
- **Aggregation**: combine many signatures into one
- **Fast verification**: check a whole commit in one operation

## Why Ethereum Uses BLS
- Reduces block size (one aggregated signature per block)
- Lighter computation for light clients
- Essential for proof‑of‑stake consensus

See `src/bls.py` for a working example.
