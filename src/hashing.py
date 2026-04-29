import hashlib

def sha256_hash(data: str) -> str:
    return hashlib.sha256(data.encode()).hexdigest()

def keccak_hash(data: str) -> str:
    return hashlib.sha3_256(data.encode()).hexdigest()

if __name__ == "__main__":
    msg = "Ethereum"
    print("SHA256:", sha256_hash(msg))
    print("Keccak:", keccak_hash(msg))
