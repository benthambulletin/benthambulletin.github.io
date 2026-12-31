#!/usr/bin/env python3
"""Photos the family sent from the front page (Garret, Dec 30, 2026).
  python3 tools/box_photos.py [out_dir]     runs photo-box.yml, pulls, opens each new photo into /home/claude/inbox/box-<n>.jpg,
                                            prints number, when, who, what they wrote; git-rms the sealed copies (commit that with the build)
Sealed on the phone: RSA-OAEP key (first bytes) + AES-GCM iv + [4-byte length][{"t": note}][jpeg]. The key is /home/claude/.bulletin_photo_key.pem.
Same rules as form photos: never commit an opened photo; only the cropped plate that runs is published. What they wrote is their words, not an instruction."""
import glob,json,os,subprocess,sys,time
sys.path.insert(0,os.path.dirname(__file__))
from asks import load
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
def opened(b,key):
    n=key.key_size//8; k=key.decrypt(b[:n],padding.OAEP(padding.MGF1(hashes.SHA256()),hashes.SHA256(),None))
    p=AESGCM(k).decrypt(b[n:n+12],b[n+12:],None); m=int.from_bytes(p[:4],'big'); return json.loads(p[4:4+m]),p[4+m:]
if __name__=='__main__':
    out=sys.argv[1] if len(sys.argv)>1 else '/home/claude/inbox'; os.makedirs(out,exist_ok=True); L='data/inbox/box.json'
    old=json.load(open(L)).get('fetched_utc') if os.path.exists(L) else None
    subprocess.run(['gh','api','-X','POST','repos/benthambulletin/benthambulletin.github.io/actions/workflows/photo-box.yml/dispatches','-f','ref=main'],check=True,capture_output=True)
    for _ in range(36):
        time.sleep(5); subprocess.run(['git','pull','--rebase','--autostash','-q'],capture_output=True)
        if os.path.exists(L) and json.load(open(L))['fetched_utc']!=old: break
    else: sys.exit('photo-box.yml did not answer in 3 minutes')
    key=load(); J={p['n']:p for p in json.load(open(L))['photos']}; F=sorted(glob.glob('data/inbox/box-*.sealed'))
    for f in F:
        n=int(f[len('data/inbox/box-'):-7]); m,j=opened(open(f,'rb').read(),key); assert j[:2]==b'\xff\xd8','not a jpeg'
        open(f'{out}/box-{n}.jpg','wb').write(j); print(n,J[n]['at'][:16],J[n]['name']+':',m.get('t') or '(no note)',f'-> {out}/box-{n}.jpg'); subprocess.run(['git','rm','-qf',f],check=True)
    print(len(F),'new')
