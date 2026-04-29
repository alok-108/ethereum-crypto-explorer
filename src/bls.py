from py_ecc.bls import G2ProofOfPossession as bls
from eth_utils import keccak
from typing import List, Tuple
import secrets

def generate_keypair() -> Tuple[int, object]:
    """Returns (secret_key_int, public_key_point)"""
    # Deterministic seed for reproducibility (demo only)
    seed = keccak(b"bls_demo_seed")
    sk = int.from_bytes(seed, "big") % bls.curve_order
    pk = bls.SkToPk(sk)
    return sk, pk

def sign(sk: int, message: bytes) -> object:
    return bls.Sign(sk, message)

def verify(pk: object, message: bytes, signature: object) -> bool:
    return bls.Verify(pk, message, signature)

def aggregate_signatures(signatures: List[object]) -> object:
    return bls.Aggregate(signatures)

def aggregate_public_keys(pks: List[object]) -> object:
    return bls.AggregatePKs(pks)

def verify_aggregate(
    pks: List[object],
    messages: List[bytes],
    aggregated_signature: object,
) -> bool:
    return bls.AggregateVerify(pks, messages, aggregated_signature)

if __name__ == "__main__":
    sk1, pk1 = generate_keypair()
    sk2, pk2 = generate_keypair()
    sk3, pk3 = generate_keypair()

    msgs = [
        b"Transaction from Alice",
        b"Transaction from Bob",
        b"Transaction from Carol",
    ]
    sig1 = sign(sk1, msgs[0])
    sig2 = sign(sk2, msgs[1])
    sig3 = sign(sk3, msgs[2])

    agg_sig = aggregate_signatures([sig1, sig2, sig3])
    pks = [pk1, pk2, pk3]

    valid = verify_aggregate(pks, msgs, agg_sig)
    print("Aggregated BLS signature valid:", valid)
