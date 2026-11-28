"""ADS vintage arşivinden gerçek zamanlı özet: her yayın (vintage) tarihinde bilinen son 7 günün ADS ortalaması."""
import csv, sys, time
from collections import deque
import openpyxl
src, dst = sys.argv[1], sys.argv[2]
t = time.time()
ws = openpyxl.load_workbook(src, read_only=True).worksheets[0]
rows = ws.iter_rows(values_only=True)
header = next(rows)
names = header[1:]
buf = [deque(maxlen=7) for _ in names]
for r in rows:
    d = r[0]
    for k, v in enumerate(r[1:]):
        if v is not None:
            buf[k].append((d, v))
with open(dst, "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["vintage_tarihi", "son_gozlem_tarihi", "ADS_son", "ADS_son7_ort"])
    for n, b in zip(names, buf):
        mmddyy = n.split("_")[-1]
        vd = f"20{mmddyy[4:6]}-{mmddyy[0:2]}-{mmddyy[2:4]}"
        last_d = b[-1][0].replace(":", "-")
        w.writerow([vd, last_d, f"{b[-1][1]:.6f}", f"{sum(v for _, v in b) / len(b):.6f}"])
print(f"{len(names)} vintage, {time.time() - t:.0f} sn")
