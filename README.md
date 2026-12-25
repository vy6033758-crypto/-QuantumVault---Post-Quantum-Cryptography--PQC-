def __init__(self, storage_file="tasks.json"):
    self.storage_file = storage_file
    self.tasks = self._load_tasks()

def _load_tasks(self):
    if not os.path.exists(self.storage_file):
        return []
    try:
        with open(self.storage_file, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        return []

def _save_tasks(self):
    with open(self.storage_file, "w", encoding="utf-8") as f:
        json.dump(self.tasks, f, indent=2)

def add_task(self, title, priority="medium"):
    task = {
        "id": len(self.tasks) + 1,
        "title": title.strip(),
        "priority": priority.lower(),
        "completed": False,
        "created_at": datetime.datetime.now().isoformat(),
    }
    self.tasks.append(task)
    self._save_tasks()
    return task

def complete_task(self, task_id):
    for task in self.tasks:
        if task["id"] == task_id:
            task["completed"] = True
            task["completed_at"] = datetime.datetime.now().isoformat()
            self._save_tasks()
            return True
    return False

def list_tasks(self, show_completed=True):
    if show_completed:
        return self.tasks
    return [t for t in self.tasks if not t["completed"]]

def get_summary(self):
    total = len(self.tasks)
    done = sum(1 for t in self.tasks if t["completed"])
    return {"total": total, "completed": done, "pending": total - done}
    grt4gr
    r
    dg
    rth
    tbrf
    grt
    fcg
    vtrgf
    gewrt
    u
    trhgfegfh
    gfds
    fghgf
    d
    fghjytrewikuyjthgf
    hgfdsfguiytrhgefd
    ikuyjgtrfds
    ujyhgfdfbgnmkjuytrews
    oiuyjthgrefd
    cbmk,luiyjhgtfrds
    cvfgbhjkiuytrew
    scvbgnhjkioiuytrew
    dfghnbvcdrt
    hfgbvdretyujh
    sdfghjmhnb cdftyuhtgf
    dfghuytrew
    ertyuhg
    fcxswertyujhgbvc
    xertyuikjhnbgvcx
    dertyukjhmnbvcxdfe
    rtyuikjhnbgfvcsaertuikjhnbgvcxd
    jnhbvfcsrtjujnhgbf
    ertyjhgfkiok
    dsfheg8gfghvnks,gny
    fsguufukdfvbdsshf
    hgfd
# QuantumVault System Architecture

QuantumVault separates userspace filesystem interception from post-quantum cryptographic operations so standard Linux applications can read and write protected files transparently.

## Data Flow

1. **Application Syscall:** A user process calls `open`, `read`, or `write` on the mounted vault directory.
2. **FUSE Layer:** The FUSE handler intercepts the buffer in userspace before any data reaches physical disk.
3. **Key Encapsulation (ML-KEM / Kyber):** A per-file symmetric Data Encryption Key (DEK) is encapsulated against the vault's post-quantum public key.
4. **Authenticated Encryption (AES-256-GCM):** File payloads are encrypted with a fresh 96-bit nonce and authenticated tag.
5. **Post-Quantum Signature (ML-DSA / Dilithium):** The header and ciphertext digest are signed to guarantee tamper-evident integrity on read.
6. # Threat Model & Security Assumptions

## Primary Adversary Scenarios

- **Harvest Now, Decrypt Later (HNDL):** An attacker exfiltrates encrypted disk images today and stores them until cryptographically relevant quantum computers can break RSA/ECDH key exchange via Shor's algorithm.
- **Offline Storage Theft:** Physical theft of a laptop or external drive where ciphertext at rest must remain confidential without the master passphrase.
- **Ciphertext & Metadata Tampering:** Unauthorized bit-flipping or file replacement inside the backing encrypted directory while the vault is unmounted.
- **Swap & Cold-Boot RAM Extraction:** Residual symmetric keys or plaintext blocks written to Linux swap partitions during memory pressure.

## Mitigations
# Threat Model & Security Assumptions

## Primary Adversary Scenarios

- **Harvest Now, Decrypt Later (HNDL):** An attacker exfiltrates encrypted disk images today and stores them until cryptographically relevant quantum computers can break RSA/ECDH key exchange via Shor's algorithm.
- **Offline Storage Theft:** Physical theft of a laptop or external drive where ciphertext at rest must remain confidential without the master passphrase.
- **Ciphertext & Metadata Tampering:** Unauthorized bit-flipping or file replacement inside the backing encrypted directory while the vault is unmounted.
- **Swap & Cold-Boot RAM Extraction:** Residual symmetric keys or plaintext blocks written to Linux swap partitions during memory pressure.

## Mitigations

- Quantum-resistant key encapsulation (ML-KEM-768) replaces classical RSA/ECDH.
- ML-DSA signatures reject modified files before plaintext is returned to user processes.
- `mlock` and `explicit_bzero` restrict unencrypted key material to non-swappable RAM and zeroize buffers immediately after use.
- # Cryptographic Specification

## Primitives

| Component | Algorithm | Security Level | Purpose |
| :--- | :--- | :--- | :--- |
| Key Encapsulation | ML-KEM-768 (CRYSTALS-Kyber) | NIST Level 3 | Protects per-file 256-bit DEKs against quantum attacks |
| Symmetric Cipher | AES-256-GCM | 256-bit | High-throughput authenticated file payload encryption |
| Digital Signature | ML-DSA-65 (CRYSTALS-Dilithium) | NIST Level 3 | Ensures file authenticity and tamper detection |
| Key Derivation | Argon2id | Memory-hard | Derives master wrapping key from user passphrase |

## Encrypted Container Layout

```text
[ MAGIC (8B) | VERSION (1B) | KEM_CIPHERTEXT (1088B) | NONCE (12B) | GCM_TAG (16B) | CIPHERTEXT (N B) | PQC_SIG (3309B) ]

#### Day 10 (Dec 15) — `scripts/check_env.py`
```python
#!/usr/bin/env python3
"""Verify Linux environment prerequisites for mounting QuantumVault."""

import os
import shutil
import sys


def check_environment() -> int:
    checks = {
        "/dev/fuse exists": os.path.exists("/dev/fuse"),
        "fusermount available": shutil.which("fusermount") is not None or shutil.which("fusermount3") is not None,
        "Python >= 3.10": sys.version_info >= (3, 10),
    }

    all_ok = True
    for label, passed in checks.items():
        status = "PASS" if passed else "FAIL"
        print(f"[{status}] {label}")
        if not passed:
            all_ok = False

    return 0 if all_ok else 1


if __name__ == "__main__":
    raise SystemExit(check_environment())
"""Unit tests for QuantumVault binary container header packing and validation."""

import struct
import unittest

MAGIC = b"QVAULT01"
VERSION = 1
HEADER_FMT = ">8sB12s16s"


def pack_header(nonce: bytes, tag: bytes) -> bytes:
    if len(nonce) != 12 or len(tag) != 16:
        raise ValueError("Invalid nonce or authentication tag length")
    return struct.pack(HEADER_FMT, MAGIC, VERSION, nonce, tag)


def unpack_header(raw: bytes) -> tuple[bytes, int, bytes, bytes]:
    magic, ver, nonce, tag = struct.unpack(HEADER_FMT, raw[:37])
    if magic != MAGIC or ver != VERSION:
        raise ValueError("Corrupted or unsupported QuantumVault header")
    return magic, ver, nonce, tag


class TestHeaderFormat(unittest.TestCase):
    def test_roundtrip_header(self) -> None:
        nonce = b"\x01" * 12
        tag = b"\x02" * 16
        packed = pack_header(nonce, tag)
        self.assertEqual(len(packed), 37)
        _, ver, out_nonce, out_tag = unpack_header(packed)
        self.assertEqual(ver, VERSION)
        self.assertEqual(out_nonce, nonce)
        self.assertEqual(out_tag, tag)

    def test_invalid_magic_rejected(self) -> None:
        bad = b"INVALID!" + b"\x00" * 29
        with self.assertRaises(ValueError):
            unpack_header(bad)


if __name__ == "__main__":
    unittest.main()





- Quantum-resistant key encapsulation (ML-KEM-768) replaces classical RSA/ECDH.
- ML-DSA signatures reject modified files before plaintext is returned to user processes.
- `mlock` and `explicit_bzero` restrict unencrypted key material to non-swappable RAM and zeroize buffers immediately after use.
"""Tests verifying fail-closed behavior when encrypted vault bytes are altered."""

import hashlib
import hmac
import unittest


def sign_blob(key: bytes, payload: bytes) -> bytes:
    return hmac.new(key, payload, hashlib.sha3_256).digest()


def verify_blob(key: bytes, payload: bytes, signature: bytes) -> bool:
    expected = sign_blob(key, payload)
    return hmac.compare_digest(expected, signature)


class TestTamperDetection(unittest.TestCase):
    def setUp(self) -> None:
        self.key = b"quantum-vault-integrity-test-key"
        self.ciphertext = bytearray(b"encrypted-payload-block-0001")
        self.sig = sign_blob(self.key, bytes(self.ciphertext))

    def test_valid_ciphertext_passes(self) -> None:
        self.assertTrue(verify_blob(self.key, bytes(self.ciphertext), self.sig))

    def test_single_bit_flip_fails(self) -> None:
        tampered = bytearray(self.ciphertext)
        tampered[5] ^= 0x01
        self.assertFalse(verify_blob(self.key, bytes(tampered), self.sig))


if __name__ == "__main__":
    unittest.main()
    # Security Policy

## Cryptographic & Memory Hygiene Standards

- **No Hardcoded Secrets:** Master passwords, private keys, and raw DEKs must never be committed to version control or written to plaintext log files.
- **Zeroization on Teardown:** All transient key buffers and decrypted plaintext pages must be scrubbed on file close and FUSE unmount.
- **Fail-Closed Verification:** Any signature verification failure or AES-GCM authentication tag mismatch must immediately abort the `read` call and return an I/O permission error (`EACCES` / `EIO`).

## Reporting a Vulnerability

If you discover a cryptographic flaw, FUSE permission bypass, or memory leak in QuantumVault, please open a private security advisory or contact the maintainer directly before public disclosure.
# QuantumVault CLI Reference

## Commands

### `init`
Initializes a new encrypted backing store and generates post-quantum keypairs.
```bash
quantumvault init --vault-dir ~/.quantumvault_store


#### Day 10 (Dec 15) — `scripts/check_env.py`
```python
#!/usr/bin/env python3
"""Verify Linux environment prerequisites for mounting QuantumVault."""

import os
import shutil
import sys


def check_environment() -> int:
    checks = {
        "/dev/fuse exists": os.path.exists("/dev/fuse"),
        "fusermount available": shutil.which("fusermount") is not None or shutil.which("fusermount3") is not None,
        "Python >= 3.10": sys.version_info >= (3, 10),
    }

    all_ok = True
    for label, passed in checks.items():
        status = "PASS" if passed else "FAIL"
        print(f"[{status}] {label}")
        if not passed:
            all_ok = False

    return 0 if all_ok else 1


if __name__ == "__main__":
    raise SystemExit(check_environment())
"""Verify CSPRNG nonce generation produces unique 96-bit nonces across writes."""

import os
import unittest


def generate_nonce() -> bytes:
    return os.urandom(12)


class TestNonceUniqueness(unittest.TestCase):
    def test_ten_thousand_nonces_are_unique(self) -> None:
        samples = {generate_nonce() for _ in range(10_000)}
        self.assertEqual(len(samples), 10_000)

    def test_nonce_length_is_96_bits(self) -> None:
        nonce = generate_nonce()
        self.assertEqual(len(nonce), 12)


if __name__ == "__main__":
    unittest.main()

    #!/usr/bin/env python3
"""Audit backing vault directory permissions and verify container file integrity."""

import os
import stat
import sys


def audit_directory(vault_dir: str) -> int:
    if not os.path.isdir(vault_dir):
        print(f"[ERROR] Vault directory not found: {vault_dir}")
        return 1

    mode = stat.S_IMODE(os.stat(vault_dir).st_mode)
    if mode & 0o077:
        print(f"[WARN] Overly permissive vault directory mode: {oct(mode)} (recommend 0o700)")
    else:
        print(f"[OK] Strict directory permissions verified: {oct(mode)}")

    files = [f for f in os.listdir(vault_dir) if os.path.isfile(os.path.join(vault_dir, f))]
    print(f"[INFO] Encrypted objects indexed: {len(files)}")
    return 0


if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else "."
    raise SystemExit(audit_directory(target))
    #!/usr/bin/env python3
"""Measure sequential read/write throughput inside a mounted QuantumVault directory."""

import os
import tempfile
import time


def run_benchmark(target_dir: str, size_mb: int = 8) -> None:
    payload = os.urandom(size_mb * 1024 * 1024)
    fd, path = tempfile.mkstemp(prefix="qv_bench_", dir=target_dir)
    os.close(fd)

    try:
        t0 = time.perf_counter()
        with open(path, "wb") as f:
            f.write(payload)
            f.flush()
            os.fsync(f.fileno())
        write_s = time.perf_counter() - t0

        t1 = time.perf_counter()
        with open(path, "rb") as f:
            data = f.read()
        read_s = time.perf_counter() - t1

        assert len(data) == len(payload)
        print(f"Payload: {size_mb} MB | Write: {size_mb / write_s:.2f} MB/s | Read: {size_mb / read_s:.2f} MB/s")
    finally:
        if os.path.exists(path):
            os.remove(path)


if __name__ == "__main__":
    run_benchmark(tempfile.gettempdir(), size_mb=4)





