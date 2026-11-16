import os
import pytest
from quantum_vault.core import QuantumVaultCore

def test_encryption_decryption_flow(tmp_path):
    # Setup test files and keys
    test_file = tmp_path / "secret.txt"
    test_file.write_text("Top Secret Post-Quantum Payload for Kali Linux.")
    
    enc_file = tmp_path / "secret.txt.qv"
    dec_file = tmp_path / "restored.txt"
    
    pub_key, sec_key = QuantumVaultCore.generate_keypair()
    
    # Run encryption
    QuantumVaultCore.encrypt_file(str(test_file), pub_key, str(enc_file))
    assert os.path.exists(enc_file)
    
    # Run decryption
    QuantumVaultCore.decrypt_file(str(enc_file), sec_key, str(dec_file))
    assert os.path.exists(dec_file)
    
    # Verify content match
    assert dec_file.read_text() == "Top Secret Post-Quantum Payload for Kali Linux."