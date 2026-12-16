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



- Quantum-resistant key encapsulation (ML-KEM-768) replaces classical RSA/ECDH.
- ML-DSA signatures reject modified files before plaintext is returned to user processes.
- `mlock` and `explicit_bzero` restrict unencrypted key material to non-swappable RAM and zeroize buffers immediately after use.
