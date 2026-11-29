import os, subprocess, sys, time
D = "/content/proje/bulgular_melik/oynaklik_transformer_itransformer_patchtst"
env = dict(os.environ, PYTHONPATH="/content/proje/src")
def py(args, log):
    return subprocess.Popen(f"( python -W ignore {args} ) > loglar/{log}.log 2>&1", shell=True, cwd=D, env=env)
subprocess.run("mkdir -p loglar out", shell=True, cwd=D)
print(subprocess.run("python -c 'import torch;print(torch.cuda.is_available())'", shell=True, cwd=D, env=env, capture_output=True, text=True).stdout, flush=True)
t0 = time.time()
A = py("asama1_egitim.py 49sektor 1 --threads 1 && python -W ignore asama1_egitim.py 12grup 4 --threads 1", "asama1_A")
B = py("asama1_egitim.py 49sektor 4 --threads 1 && python -W ignore asama1_egitim.py 12grup 1 --threads 1", "asama1_B")
G = py("asama4_getiri.py --threads 1", "asama4_getiri")
while any(p.poll() is None for p in (A, B, G)):
    time.sleep(120)
    print(f"{(time.time()-t0)/60:.0f} dk:", subprocess.run("tail -qn1 loglar/asama1_A.log loglar/asama1_B.log", shell=True, cwd=D, capture_output=True, text=True).stdout.replace("\n", " | "), flush=True)
print("asama1 dönüş kodları:", A.returncode, B.returncode, G.returncode, flush=True)
for cmd, log in (("asama1_egitim.py --birlestir", "asama1_birlestir"), ("asama2_plasebo.py --threads 2", "asama2_plasebo"),
                 ("asama3_dikkat_grafi.py --threads 2", "asama3_dikkat")):
    r = py(cmd, log); r.wait(); print(cmd, "→", r.returncode, f"{(time.time()-t0)/60:.0f} dk", flush=True)
print("HEPSI BITTI", flush=True)
