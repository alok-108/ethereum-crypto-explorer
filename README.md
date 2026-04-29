# Ethereum Cryptography Explorer

Hands‑on exploration of the cryptographic primitives that power Ethereum – hashing, ECDSA, BLS signature aggregation, and zero‑knowledge proofs.

## What's Inside
- **SHA‑256 / Keccak** – core hash functions
- **ECDSA** – secp256k1 sign/verify
- **BLS signatures** – aggregation for validators (consensus)
- **Schnorr zero‑knowledge proof** – proving identity without revealing secrets
- **Gradio UI** – interactive demos

## Why This Matters
Built while studying the Ethereum Protocol, this repo bridges theory and code.  
It shows understanding of validator operations, scaling tech (ZK‑rollups), and the math behind the chain.

## Structure
```
src/          → Python implementations
docs/         → Conceptual explanations
demo/         → Gradio web interface
tests/        → Basic verification tests
```

## Get Started
```bash
pip install -r requirements.txt
python demo/ui.py          # launch interactive UI
pytest tests/              # run tests
```
