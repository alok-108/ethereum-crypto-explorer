import gradio as gr
from ecdsa import SECP256k1
from src.hashing import sha256_hash
from src.bls import (
    generate_keypair, sign, aggregate_signatures,
    aggregate_public_keys, verify_aggregate
)
from src.zk_demo import Prover, Verifier, n as curve_order
import secrets

curve = SECP256k1  # for ZK demo

def hash_demo(data):
    return sha256_hash(data)

def bls_demo(n_keys):
    n = int(n_keys)
    sks, pks, msgs, sigs = [], [], [], []
    for i in range(n):
        sk, pk = generate_keypair()
        msg = f"tx_{i}".encode()
        sig = sign(sk, msg)
        sks.append(sk)
        pks.append(pk)
        msgs.append(msg)
        sigs.append(sig)
    agg_sig = aggregate_signatures(sigs)
    valid = verify_aggregate(pks, msgs, agg_sig)
    return f"Aggregated {n} signatures\nValid: {valid}"

def zk_demo():
    sk = secrets.randbelow(curve_order)
    prover = Prover(int(sk))
    proof = prover.generate_proof()
    valid = Verifier.verify(proof)
    return f"ZK proof valid: {valid}\nPublic key point: ({proof['P'].x()}, {proof['P'].y()})"

with gr.Blocks(title="Ethereum Crypto Explorer") as demo:
    gr.Markdown("# 🔐 Ethereum Cryptography Explorer")
    with gr.Tab("Hashing"):
        gr.Interface(fn=hash_demo, inputs="text", outputs="text", description="SHA256 hash")
    with gr.Tab("BLS Signatures"):
        n_keys = gr.Dropdown(choices=["2","3","10","100"], label="Number of validators", value="3")
        out_bls = gr.Textbox(label="Result")
        btn = gr.Button("Aggregate Signatures")
        btn.click(bls_demo, inputs=n_keys, outputs=out_bls)
    with gr.Tab("Zero Knowledge"):
        out_zk = gr.Textbox(label="Proof Check")
        btn_zk = gr.Button("Run ZK Proof")
        btn_zk.click(zk_demo, inputs=[], outputs=out_zk)

demo.launch()
