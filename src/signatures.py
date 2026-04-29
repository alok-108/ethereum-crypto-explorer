from ecdsa import SigningKey, SECP256k1

def generate_keys():
    sk = SigningKey.generate(curve=SECP256k1)
    vk = sk.verifying_key
    return sk, vk

def sign_message(sk, message: str):
    return sk.sign(message.encode())

def verify_signature(vk, message: str, signature):
    return vk.verify(signature, message.encode())

if __name__ == "__main__":
    sk, vk = generate_keys()
    msg = "Hello Ethereum"
    sig = sign_message(sk, msg)
    print("Valid:", verify_signature(vk, msg, sig))
