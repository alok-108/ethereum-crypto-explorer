# Zero‑Knowledge Proofs – Intro

ZKPs allow a prover to convince a verifier that a statement is true **without revealing the secret**.

## Real‑world Use in Ethereum
- **Privacy**: Tornado Cash
- **Rollups**: zkSync, StarkNet, Scroll
- **Verifiable computation**: zkEVM

## Simple Example – Schnorr Protocol
Implemented in `src/zk_demo.py`:  
Prover shows they know `x` such that `P = x*G` without revealing `x`.
