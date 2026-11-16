import click
import os
from quantum_vault.core import QuantumVaultCore

@click.group()
def cli():
    """QuantumVault: Post-Quantum Cryptography Local Filesystem Tool."""
    pass

@cli.command()
@click.option("--pub", default="vault.pub", help="Path to save public key.")
@click.option("--sec", default="vault.sec", help="Path to save private key.")
def init(pub, sec):
    """Generate and save ML-KEM-768 keypair."""
    click.echo("[*] Generating ML-KEM-768 post-quantum keypair...")
    pub_key, sec_key = QuantumVaultCore.generate_keypair()
    QuantumVaultCore.save_keys(pub_key, sec_key, pub, sec)
    click.echo(f"[+] Keys saved successfully:\n  Public Key:  {pub}\n  Private Key: {sec} (Permissions: 600)")

@cli.command()
@click.option("--file", "-f", required=True, type=click.Path(exists=True), help="Target file to encrypt.")
@click.option("--pub", "-p", default="vault.pub", type=click.Path(exists=True), help="Path to public key.")
@click.option("--out", "-o", default=None, help="Path for output encrypted file.")
def encrypt(file, pub, out):
    """Encrypt a local file using hybrid ML-KEM + AES-256-GCM."""
    if not out:
        out = file + ".qv"
    
    with open(pub, "rb") as f:
        pub_key = f.read()

    click.echo(f"[*] Encrypting {file} -> {out}")
    QuantumVaultCore.encrypt_file(file, pub_key, out)
    click.echo("[+] Encryption complete.")

@cli.command()
@click.option("--file", "-f", required=True, type=click.Path(exists=True), help="Encrypted .qv file.")
@click.option("--sec", "-s", default="vault.sec", type=click.Path(exists=True), help="Path to private key.")
@click.option("--out", "-o", required=True, help="Path for restored output file.")
def decrypt(file, sec, out):
    """Decrypt a QuantumVault encrypted file."""
    with open(sec, "rb") as f:
        sec_key = f.read()

    click.echo(f"[*] Decrypting {file} -> {out}")
    try:
        QuantumVaultCore.decrypt_file(file, sec_key, out)
        click.echo("[+] Decryption and authentication verified successfully.")
    except Exception as e:
        click.echo(f"[-] Decryption failed! Integrity check or key mismatch: {e}", err=True)

if __name__ == "__main__":
    cli()