#!/usr/bin/env python3
"""Opens the questions the family wrote to Margo on her page (Garret, Dec 29, 2026: "Its still a tally").
  python3 tools/asks.py          prints data/asks.json (sealed; votes.yml fetches it), newest last: number, when, who, what
Each one is sealed on the phone with tools/photo_pubkey.pem: RSA-OAEP key "." AES-GCM iv+text, base64. Only /home/claude/.bulletin_photo_key.pem opens them.
Never commit the opened text; what runs in the paper goes in the family log the usual way."""
import json,base64,sys
from cryptography.hazmat.primitives import serialization,hashes
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
def load(p='/home/claude/.bulletin_photo_key.pem'): return serialization.load_pem_private_key(open(p,'rb').read(),None)
def opened(box,key):
    k,b=[base64.b64decode(x) for x in box.split('.')]
    k=key.decrypt(k,padding.OAEP(padding.MGF1(hashes.SHA256()),hashes.SHA256(),None)); return AESGCM(k).decrypt(b[:12],b[12:],None).decode()
if __name__=='__main__':
    key=load()
    for a in json.load(open(sys.argv[1] if len(sys.argv)>1 else 'data/asks.json')):
        try: t=opened(a['box'],key)
        except Exception as e: t=f'[could not open: {type(e).__name__}]'
        print(a['n'],a['at'][:16],a['name']+':',t)
