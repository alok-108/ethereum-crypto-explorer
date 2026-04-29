import hashlib
import secrets
from ecdsa import SECP256k1

curve = SECP256k1
G = curve.generator
n = curve.order

def point_bytes(P):
    """Consistent bytes representation for hashing."""
    if P is None:
        return b"infinity"
    return f"{P.x()},{P.y()}".encode()

def hash_to_int(*args) -> int:
    h = hashlib.sha256()
    for a in args:
        h.update(str(a).encode())
    return int(h.hexdigest(), 16) % n

class Prover:
    """Proves knowledge of discrete log of public key."""
    def __init__(self, secret_key: int):
        self.x = secret_key % n
        self.P = self.x * G

    def generate_proof(self) -> dict:
        r = secrets.randbelow(n)
        R = r * G
        # challenge c = H(P || R)
        c = hash_to_int(point_bytes(self.P), point_bytes(R))
        # response s = r + c*x mod n
        s = (r + c * self.x) % n
        return {"P": self.P, "R": R, "s": s}

class Verifier:
    @staticmethod
    def verify(proof: dict) -> bool:
        P = proof["P"]
        R = proof["R"]
        s = proof["s"]
        c = hash_to_int(point_bytes(P), point_bytes(R))
        left = s * G
        right = R + c * P
        return left == right

if __name__ == "__main__":
    sk = secrets.randbelow(n)
    prover = Prover(sk)
    proof = prover.generate_proof()
    valid = Verifier.verify(proof)
    print("ZK proof (knows secret key):", valid)
