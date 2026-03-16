#!/usr/bin/env python3
"""File integrity via Merkle hash tree."""
import hashlib, os, sys

def hash_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(8192), b''): h.update(chunk)
    return h.hexdigest()

def merkle_root(hashes):
    if not hashes: return hashlib.sha256(b'').hexdigest()
    while len(hashes) > 1:
        if len(hashes) % 2: hashes.append(hashes[-1])
        hashes = [hashlib.sha256((hashes[i]+hashes[i+1]).encode()).hexdigest()
                  for i in range(0, len(hashes), 2)]
    return hashes[0]

if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else "."
    if os.path.isfile(target):
        print(f"{hash_file(target)}  {target}")
    else:
        files = sorted(f for f in os.listdir(target) if os.path.isfile(os.path.join(target, f)))[:20]
        hashes = []
        for f in files:
            h = hash_file(os.path.join(target, f))
            hashes.append(h); print(f"  {h[:16]}...  {f}")
        root = merkle_root(hashes)
        print(f"\nMerkle root: {root}")
        print(f"Files: {len(files)}")
