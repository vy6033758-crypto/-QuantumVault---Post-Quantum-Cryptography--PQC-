#!/bin/bash
# 1. Put cli.py, core.py, and __init__.py in the exact same package folder
mv -f quantum_vault/quantum_vault/cli.py quantum_vault/cli.py 2>/dev/null
mv -f core.py quantum_vault/core.py 2>/dev/null
touch quantum_vault/__init__.py

# 2. Set Python path so quantum_vault is recognized
export PYTHONPATH=.

echo "=== Step 1: Initializing Keys ==="
.venv/bin/python -m quantum_vault.cli init --pub vault.pub --sec vault.sec

echo "=== Step 2: Encrypting File ==="
.venv/bin/python -m quantum_vault.cli encrypt --file confidential.txt --pub vault.pub --out confidential.txt.qv

echo "=== Step 3: Decrypting File ==="
.venv/bin/python -m quantum_vault.cli decrypt --file confidential.txt.qv --sec vault.sec --out restored_confidential.txt

echo "=== Step 4: Displaying Decrypted Output ==="
cat restored_confidential.txt
echo ""

echo "=== Step 5: Running Unit Tests ==="
.venv/bin/python -m pytest -v
