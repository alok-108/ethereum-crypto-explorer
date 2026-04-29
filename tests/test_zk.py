import secrets
from src.zk_demo import Prover, Verifier, n

def test_zk_schnorr():
    sk = secrets.randbelow(n)
    prover = Prover(sk)
    proof = prover.generate_proof()
    assert Verifier.verify(proof)
