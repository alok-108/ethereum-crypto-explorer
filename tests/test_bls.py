from src.bls import generate_keypair, sign, aggregate_signatures, verify_aggregate

def test_bls_aggregation():
    sk1, pk1 = generate_keypair()
    sk2, pk2 = generate_keypair()
    msg1, msg2 = b"tx1", b"tx2"
    sig1 = sign(sk1, msg1)
    sig2 = sign(sk2, msg2)
    agg = aggregate_signatures([sig1, sig2])
    assert verify_aggregate([pk1, pk2], [msg1, msg2], agg)
