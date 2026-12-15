
### burcu · girdi=capm · haftalik (h=1) · HAR gecikmesi 1/4/13 (2 haftalıkta eşdeğer dönem sayıları) · ayrım 2012


**MSE, ortalama hata (düşük iyi)**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+ortak (ağırlıksız) | 0,8855 | 1,0136 | 0,8619 | 0,9015 |
| HAR (ağırlıksız) | 0,9194 | 1,1835 | 0,8706 | 0,8983 |
| iTransformer (ağırlıksız) | 0,866 | 1,0104 | 0,8393 | 0,8803 |


**MSE: iyileşme, ağırlıksız HAR'a göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+ortak (ağırlıksız) | +3,7% [-0,9, +8,3] p=0,06 q=0,06 | +14,4% [-6,9, +35,6] p=0,10 q=0,10 | +1,0% [-0,5, +2,5] p=0,10 q=0,10 | -0,4% [-3,7, +3,0] p=0,58 q=0,58 |
| HAR (ağırlıksız) | – | – | – | – |
| iTransformer (ağırlıksız) | +5,8% [+1,0, +10,6] p=0,01 q=0,02 | +14,6% [-7,4, +36,7] p=0,10 q=0,10 | +3,6% [+1,8, +5,4] p=0,00 q=0,00 | +2,0% [-1,6, +5,6] p=0,14 q=0,28 |


**MSE: iyileşme, ağırlıksız HAR+ortak'a göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+ortak (ağırlıksız) | – | – | – | – |
| HAR (ağırlıksız) | -3,8% [-8,6, +1,0] p=0,94 q=0,94 | -16,8% [-41,5, +8,0] p=0,90 q=0,90 | -1,0% [-2,6, +0,5] p=0,90 q=0,90 | +0,4% [-3,0, +3,7] p=0,42 q=0,42 |
| iTransformer (ağırlıksız) | +2,2% [+1,2, +3,2] p=0,00 q=0,00 | +0,3% [-2,1, +2,8] p=0,40 q=0,80 | +2,6% [+1,6, +3,7] p=0,00 q=0,00 | +2,3% [+0,9, +3,8] p=0,00 q=0,00 |


**MSE: iyileşme, kendi ağırlıksız haline göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+ortak (ağırlıksız) | – | – | – | – |
| HAR (ağırlıksız) | – | – | – | – |
| iTransformer (ağırlıksız) | – | – | – | – |


**QLIKE, ortalama hata (düşük iyi)**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+ortak (ağırlıksız) | 0,4494 | 0,5317 | 0,4341 | 0,4483 |
| HAR (ağırlıksız) | 0,4788 | 0,7119 | 0,4358 | 0,4427 |
| iTransformer (ağırlıksız) | 0,4381 | 0,5312 | 0,4209 | 0,4353 |


**QLIKE: iyileşme, ağırlıksız HAR'a göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+ortak (ağırlıksız) | +6,2% [-4,1, +16,5] p=0,12 q=0,12 | +25,3% [-16,9, +67,5] p=0,12 q=0,13 | +0,4% [-1,5, +2,3] p=0,35 q=0,35 | -1,2% [-6,3, +3,8] p=0,69 q=0,69 |
| HAR (ağırlıksız) | – | – | – | – |
| iTransformer (ağırlıksız) | +8,5% [-2,0, +19,0] p=0,06 q=0,11 | +25,4% [-17,8, +68,6] p=0,13 q=0,13 | +3,4% [+1,1, +5,7] p=0,00 q=0,00 | +1,7% [-3,9, +7,2] p=0,28 q=0,56 |


**QLIKE: iyileşme, ağırlıksız HAR+ortak'a göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+ortak (ağırlıksız) | – | – | – | – |
| HAR (ağırlıksız) | -6,6% [-17,5, +4,4] p=0,88 q=0,88 | -33,9% [-90,4, +22,6] p=0,88 q=0,88 | -0,4% [-2,3, +1,5] p=0,65 q=0,65 | +1,2% [-3,7, +6,2] p=0,31 q=0,31 |
| iTransformer (ağırlıksız) | +2,5% [+1,2, +3,8] p=0,00 q=0,00 | +0,1% [-3,0, +3,2] p=0,47 q=0,88 | +3,1% [+1,7, +4,4] p=0,00 q=0,00 | +2,9% [+0,7, +5,1] p=0,01 q=0,01 |


**QLIKE: iyileşme, kendi ağırlıksız haline göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+ortak (ağırlıksız) | – | – | – | – |
| HAR (ağırlıksız) | – | – | – | – |
| iTransformer (ağırlıksız) | – | – | – | – |


### ana · girdi=ff3 · 2haftalik (h=1) · HAR gecikmesi 1/4/13 (2 haftalıkta eşdeğer dönem sayıları) · ayrım 2012


**MSE, ortalama hata (düşük iyi)**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+ortak (ağırlıksız) | 0,5863 | 0,7702 | 0,5504 | 0,5542 |
| HAR+ortak (kriz ağırlıklı, W=2) | 0,5859 | 0,76 | 0,5519 | 0,5541 |
| HAR (ağırlıksız) | 0,603 | 0,8806 | 0,5488 | 0,548 |
| HAR (kriz ağırlıklı, W=2) | 0,5989 | 0,8647 | 0,547 | 0,5449 |
| iTransformer (ağırlıksız) | 0,55 | 0,7679 | 0,5074 | 0,5003 |
| iTransformer (kriz ağırlıklı, W=2) | 0,5491 | 0,7596 | 0,508 | 0,5023 |


**MSE: iyileşme, ağırlıksız HAR'a göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+ortak (ağırlıksız) | +2,8% [-3,7, +9,2] p=0,20 q=0,21 | +12,5% [-12,2, +37,2] p=0,16 q=0,16 | -0,3% [-2,5, +1,9] p=0,61 q=0,68 | -1,1% [-7,5, +5,2] p=0,64 q=0,64 |
| HAR+ortak (kriz ağırlıklı, W=2) | +2,8% [-4,1, +9,7] p=0,21 q=0,21 | +13,7% [-13,0, +40,3] p=0,16 q=0,16 | -0,6% [-3,0, +1,8] p=0,68 q=0,68 | -1,1% [-7,8, +5,5] p=0,63 q=0,64 |
| HAR (ağırlıksız) | – | – | – | – |
| HAR (kriz ağırlıklı, W=2) | +0,7% [+0,1, +1,3] p=0,01 q=0,02 | +1,8% [-0,0, +3,6] p=0,03 q=0,16 | +0,3% [-0,1, +0,8] p=0,08 q=0,13 | +0,6% [-0,0, +1,2] p=0,04 q=0,06 |
| iTransformer (ağırlıksız) | +8,8% [+2,3, +15,3] p=0,00 q=0,01 | +12,8% [-10,5, +36,1] p=0,14 q=0,16 | +7,5% [+4,0, +11,1] p=0,00 q=0,00 | +8,7% [+2,3, +15,1] p=0,01 q=0,02 |
| iTransformer (kriz ağırlıklı, W=2) | +8,9% [+2,3, +15,5] p=0,00 q=0,01 | +13,7% [-10,6, +38,1] p=0,14 q=0,16 | +7,4% [+4,1, +10,7] p=0,00 q=0,00 | +8,3% [+2,0, +14,7] p=0,01 q=0,02 |


**MSE: iyileşme, ağırlıksız HAR+ortak'a göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+ortak (ağırlıksız) | – | – | – | – |
| HAR+ortak (kriz ağırlıklı, W=2) | +0,1% [-0,5, +0,6] p=0,40 q=0,66 | +1,3% [-1,0, +3,6] p=0,13 q=0,67 | -0,3% [-0,6, +0,0] p=0,96 q=0,96 | +0,0% [-0,5, +0,5] p=0,48 q=0,48 |
| HAR (ağırlıksız) | -2,8% [-9,5, +3,8] p=0,80 q=0,80 | -14,3% [-42,6, +13,9] p=0,84 q=0,84 | +0,3% [-1,9, +2,5] p=0,39 q=0,49 | +1,1% [-5,2, +7,4] p=0,36 q=0,46 |
| HAR (kriz ağırlıklı, W=2) | -2,1% [-8,3, +4,0] p=0,75 q=0,80 | -12,3% [-38,5, +14,0] p=0,82 q=0,84 | +0,6% [-1,5, +2,7] p=0,28 q=0,47 | +1,7% [-4,3, +7,6] p=0,29 q=0,46 |
| iTransformer (ağırlıksız) | +6,2% [+3,4, +9,0] p=0,00 q=0,00 | +0,3% [-7,0, +7,6] p=0,47 q=0,78 | +7,8% [+4,9, +10,7] p=0,00 q=0,00 | +9,7% [+6,4, +13,1] p=0,00 q=0,00 |
| iTransformer (kriz ağırlıklı, W=2) | +6,4% [+4,0, +8,7] p=0,00 q=0,00 | +1,4% [-4,5, +7,2] p=0,32 q=0,78 | +7,7% [+5,2, +10,2] p=0,00 q=0,00 | +9,4% [+5,4, +13,3] p=0,00 q=0,00 |


**MSE: iyileşme, kendi ağırlıksız haline göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+ortak (ağırlıksız) | – | – | – | – |
| HAR+ortak (kriz ağırlıklı, W=2) | +0,1% [-0,5, +0,6] p=0,40 q=0,40 | +1,3% [-1,0, +3,6] p=0,13 q=0,19 | -0,3% [-0,6, +0,0] p=0,96 q=0,96 | +0,0% [-0,5, +0,5] p=0,48 q=0,71 |
| HAR (ağırlıksız) | – | – | – | – |
| HAR (kriz ağırlıklı, W=2) | +0,7% [+0,1, +1,3] p=0,01 q=0,04 | +1,8% [-0,0, +3,6] p=0,03 q=0,10 | +0,3% [-0,1, +0,8] p=0,08 q=0,24 | +0,6% [-0,0, +1,2] p=0,04 q=0,11 |
| iTransformer (ağırlıksız) | – | – | – | – |
| iTransformer (kriz ağırlıklı, W=2) | +0,2% [-0,8, +1,1] p=0,37 q=0,40 | +1,1% [-1,3, +3,5] p=0,19 q=0,19 | -0,1% [-1,0, +0,8] p=0,60 q=0,90 | -0,4% [-1,5, +0,8] p=0,75 q=0,75 |


**QLIKE, ortalama hata (düşük iyi)**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+ortak (ağırlıksız) | 0,3367 | 0,5009 | 0,3047 | 0,3004 |
| HAR+ortak (kriz ağırlıklı, W=2) | 0,3345 | 0,4869 | 0,3048 | 0,3 |
| HAR (ağırlıksız) | 0,3616 | 0,6496 | 0,3054 | 0,2974 |
| HAR (kriz ağırlıklı, W=2) | 0,3568 | 0,6308 | 0,3033 | 0,2951 |
| iTransformer (ağırlıksız) | 0,3112 | 0,501 | 0,2742 | 0,2633 |
| iTransformer (kriz ağırlıklı, W=2) | 0,3101 | 0,49 | 0,275 | 0,2647 |


**QLIKE: iyileşme, ağırlıksız HAR'a göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+ortak (ağırlıksız) | +6,9% [-6,1, +19,8] p=0,15 q=0,15 | +22,9% [-18,8, +64,6] p=0,14 q=0,14 | +0,2% [-2,4, +2,9] p=0,43 q=0,44 | -1,0% [-7,3, +5,3] p=0,62 q=0,62 |
| HAR+ortak (kriz ağırlıklı, W=2) | +7,5% [-6,4, +21,4] p=0,15 q=0,15 | +25,0% [-19,8, +69,8] p=0,14 q=0,14 | +0,2% [-2,6, +3,0] p=0,44 q=0,44 | -0,9% [-7,5, +5,7] p=0,60 q=0,62 |
| HAR (ağırlıksız) | – | – | – | – |
| HAR (kriz ağırlıklı, W=2) | +1,3% [+0,1, +2,5] p=0,02 q=0,03 | +2,9% [-0,7, +6,5] p=0,06 q=0,14 | +0,7% [+0,2, +1,2] p=0,00 q=0,01 | +0,8% [+0,1, +1,5] p=0,02 q=0,04 |
| iTransformer (ağırlıksız) | +13,9% [+2,1, +25,8] p=0,01 q=0,03 | +22,9% [-13,7, +59,5] p=0,11 q=0,14 | +10,2% [+5,3, +15,2] p=0,00 q=0,00 | +11,5% [+1,7, +21,2] p=0,01 q=0,04 |
| iTransformer (kriz ağırlıklı, W=2) | +14,2% [+1,8, +26,7] p=0,01 q=0,03 | +24,6% [-14,4, +63,5] p=0,11 q=0,14 | +10,0% [+5,4, +14,5] p=0,00 q=0,00 | +11,0% [+1,6, +20,4] p=0,01 q=0,04 |


**QLIKE: iyileşme, ağırlıksız HAR+ortak'a göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+ortak (ağırlıksız) | – | – | – | – |
| HAR+ortak (kriz ağırlıklı, W=2) | +0,7% [-0,4, +1,7] p=0,12 q=0,19 | +2,8% [-1,3, +6,9] p=0,10 q=0,49 | -0,0% [-0,3, +0,3] p=0,58 q=0,58 | +0,1% [-0,4, +0,6] p=0,29 q=0,36 |
| HAR (ağırlıksız) | -7,4% [-21,3, +6,5] p=0,85 q=0,85 | -29,7% [-83,8, +24,4] p=0,86 q=0,86 | -0,2% [-2,9, +2,4] p=0,57 q=0,58 | +1,0% [-5,2, +7,2] p=0,38 q=0,38 |
| HAR (kriz ağırlıklı, W=2) | -6,0% [-18,7, +6,7] p=0,82 q=0,85 | -25,9% [-75,4, +23,5] p=0,84 q=0,86 | +0,4% [-2,1, +3,0] p=0,37 q=0,58 | +1,8% [-4,2, +7,8] p=0,28 q=0,36 |
| iTransformer (ağırlıksız) | +7,6% [+4,0, +11,2] p=0,00 q=0,00 | -0,0% [-8,4, +8,3] p=0,50 q=0,84 | +10,0% [+6,2, +13,8] p=0,00 q=0,00 | +12,3% [+6,3, +18,4] p=0,00 q=0,00 |
| iTransformer (kriz ağırlıklı, W=2) | +7,9% [+5,0, +10,9] p=0,00 q=0,00 | +2,2% [-3,4, +7,8] p=0,23 q=0,56 | +9,8% [+6,4, +13,2] p=0,00 q=0,00 | +11,9% [+5,9, +17,9] p=0,00 q=0,00 |


**QLIKE: iyileşme, kendi ağırlıksız haline göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+ortak (ağırlıksız) | – | – | – | – |
| HAR+ortak (kriz ağırlıklı, W=2) | +0,7% [-0,4, +1,7] p=0,12 q=0,18 | +2,8% [-1,3, +6,9] p=0,10 q=0,13 | -0,0% [-0,3, +0,3] p=0,58 q=0,73 | +0,1% [-0,4, +0,6] p=0,29 q=0,44 |
| HAR (ağırlıksız) | – | – | – | – |
| HAR (kriz ağırlıklı, W=2) | +1,3% [+0,1, +2,5] p=0,02 q=0,05 | +2,9% [-0,7, +6,5] p=0,06 q=0,13 | +0,7% [+0,2, +1,2] p=0,00 q=0,01 | +0,8% [+0,1, +1,5] p=0,02 q=0,06 |
| iTransformer (ağırlıksız) | – | – | – | – |
| iTransformer (kriz ağırlıklı, W=2) | +0,4% [-0,9, +1,6] p=0,29 q=0,29 | +2,2% [-1,5, +5,9] p=0,13 q=0,13 | -0,3% [-1,2, +0,6] p=0,73 q=0,73 | -0,5% [-1,6, +0,6] p=0,82 q=0,82 |


### ana · girdi=ff3 · 2haftalik (h=1) · HAR gecikmesi 1/4/52 (2 haftalıkta eşdeğer dönem sayıları) · ayrım 2012


**MSE, ortalama hata (düşük iyi)**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+ortak (ağırlıksız) | 0,5636 | 0,726 | 0,5318 | 0,5331 |
| HAR+ortak (kriz ağırlıklı, W=2) | 0,5642 | 0,7201 | 0,5337 | 0,5345 |
| HAR (ağırlıksız) | 0,5926 | 0,8648 | 0,5394 | 0,5332 |
| HAR (kriz ağırlıklı, W=2) | 0,5881 | 0,8425 | 0,5384 | 0,5336 |
| iTransformer (ağırlıksız) | 0,5438 | 0,7665 | 0,5003 | 0,4999 |
| iTransformer (kriz ağırlıklı, W=2) | 0,5458 | 0,755 | 0,5049 | 0,4983 |


**MSE: iyileşme, ağırlıksız HAR'a göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+ortak (ağırlıksız) | +4,9% [-2,2, +12,0] p=0,09 q=0,10 | +16,0% [-10,5, +42,6] p=0,12 q=0,13 | +1,4% [-1,4, +4,2] p=0,16 q=0,27 | +0,0% [-7,3, +7,3] p=0,50 q=0,57 |
| HAR+ortak (kriz ağırlıklı, W=2) | +4,8% [-2,6, +12,2] p=0,10 q=0,10 | +16,7% [-11,0, +44,4] p=0,12 q=0,13 | +1,1% [-1,9, +4,0] p=0,24 q=0,30 | -0,3% [-7,8, +7,3] p=0,53 q=0,57 |
| HAR (ağırlıksız) | – | – | – | – |
| HAR (kriz ağırlıklı, W=2) | +0,8% [-0,2, +1,7] p=0,05 q=0,09 | +2,6% [+0,1, +5,1] p=0,02 q=0,12 | +0,2% [-0,6, +0,9] p=0,31 q=0,31 | -0,1% [-1,0, +0,8] p=0,57 q=0,57 |
| iTransformer (ağırlıksız) | +8,2% [+2,5, +14,0] p=0,00 q=0,01 | +11,4% [-8,2, +31,0] p=0,13 q=0,13 | +7,2% [+3,4, +11,1] p=0,00 q=0,00 | +6,2% [-0,5, +13,0] p=0,04 q=0,10 |
| iTransformer (kriz ağırlıklı, W=2) | +7,9% [+1,7, +14,1] p=0,01 q=0,02 | +12,7% [-9,2, +34,6] p=0,13 q=0,13 | +6,4% [+2,5, +10,3] p=0,00 q=0,00 | +6,5% [-0,2, +13,3] p=0,03 q=0,10 |


**MSE: iyileşme, ağırlıksız HAR+ortak'a göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+ortak (ağırlıksız) | – | – | – | – |
| HAR+ortak (kriz ağırlıklı, W=2) | -0,1% [-0,5, +0,3] p=0,69 q=0,91 | +0,8% [-0,7, +2,3] p=0,14 q=0,71 | -0,4% [-0,7, +0,0] p=0,97 q=0,97 | -0,3% [-0,8, +0,3] p=0,83 q=0,83 |
| HAR (ağırlıksız) | -5,1% [-12,6, +2,3] p=0,91 q=0,91 | -19,1% [-50,8, +12,6] p=0,88 q=0,88 | -1,4% [-4,2, +1,4] p=0,84 q=0,97 | -0,0% [-7,3, +7,3] p=0,50 q=0,64 |
| HAR (kriz ağırlıklı, W=2) | -4,4% [-11,1, +2,4] p=0,90 q=0,91 | -16,0% [-44,9, +12,8] p=0,86 q=0,88 | -1,2% [-3,8, +1,3] p=0,83 q=0,97 | -0,1% [-7,3, +7,1] p=0,51 q=0,64 |
| iTransformer (ağırlıksız) | +3,5% [+0,1, +7,0] p=0,02 q=0,06 | -5,6% [-16,8, +5,6] p=0,83 q=0,88 | +5,9% [+3,1, +8,7] p=0,00 q=0,00 | +6,2% [+3,2, +9,2] p=0,00 q=0,00 |
| iTransformer (kriz ağırlıklı, W=2) | +3,2% [+0,2, +6,2] p=0,02 q=0,06 | -4,0% [-12,3, +4,3] p=0,82 q=0,88 | +5,1% [+2,3, +7,8] p=0,00 q=0,00 | +6,5% [+3,1, +9,9] p=0,00 q=0,00 |


**MSE: iyileşme, kendi ağırlıksız haline göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+ortak (ağırlıksız) | – | – | – | – |
| HAR+ortak (kriz ağırlıklı, W=2) | -0,1% [-0,5, +0,3] p=0,69 q=0,76 | +0,8% [-0,7, +2,3] p=0,14 q=0,20 | -0,4% [-0,7, +0,0] p=0,97 q=0,99 | -0,3% [-0,8, +0,3] p=0,83 q=0,83 |
| HAR (ağırlıksız) | – | – | – | – |
| HAR (kriz ağırlıklı, W=2) | +0,8% [-0,2, +1,7] p=0,05 q=0,16 | +2,6% [+0,1, +5,1] p=0,02 q=0,07 | +0,2% [-0,6, +0,9] p=0,31 q=0,93 | -0,1% [-1,0, +0,8] p=0,57 q=0,83 |
| iTransformer (ağırlıksız) | – | – | – | – |
| iTransformer (kriz ağırlıklı, W=2) | -0,4% [-1,3, +0,6] p=0,76 q=0,76 | +1,5% [-1,9, +4,9] p=0,20 q=0,20 | -0,9% [-1,6, -0,2] p=0,99 q=0,99 | +0,3% [-0,5, +1,2] p=0,23 q=0,68 |


**QLIKE, ortalama hata (düşük iyi)**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+ortak (ağırlıksız) | 0,3178 | 0,4582 | 0,2904 | 0,2859 |
| HAR+ortak (kriz ağırlıklı, W=2) | 0,3163 | 0,4484 | 0,2905 | 0,2863 |
| HAR (ağırlıksız) | 0,3473 | 0,613 | 0,2955 | 0,2843 |
| HAR (kriz ağırlıklı, W=2) | 0,3419 | 0,5896 | 0,2936 | 0,2836 |
| iTransformer (ağırlıksız) | 0,308 | 0,5063 | 0,2693 | 0,2622 |
| iTransformer (kriz ağırlıklı, W=2) | 0,3053 | 0,4854 | 0,2701 | 0,2605 |


**QLIKE: iyileşme, ağırlıksız HAR'a göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+ortak (ağırlıksız) | +8,5% [-4,5, +21,5] p=0,10 q=0,10 | +25,2% [-17,6, +68,1] p=0,13 q=0,13 | +1,7% [-1,2, +4,6] p=0,12 q=0,14 | -0,6% [-8,3, +7,1] p=0,56 q=0,57 |
| HAR+ortak (kriz ağırlıklı, W=2) | +8,9% [-4,7, +22,6] p=0,10 q=0,10 | +26,8% [-17,9, +71,6] p=0,12 q=0,13 | +1,7% [-1,4, +4,7] p=0,14 q=0,14 | -0,7% [-8,5, +7,1] p=0,57 q=0,57 |
| HAR (ağırlıksız) | – | – | – | – |
| HAR (kriz ağırlıklı, W=2) | +1,6% [+0,0, +3,1] p=0,02 q=0,04 | +3,8% [-0,6, +8,2] p=0,05 q=0,13 | +0,6% [-0,1, +1,4] p=0,05 q=0,08 | +0,2% [-0,7, +1,2] p=0,32 q=0,53 |
| iTransformer (ağırlıksız) | +11,3% [+2,4, +20,2] p=0,01 q=0,03 | +17,4% [-10,7, +45,5] p=0,12 q=0,13 | +8,9% [+4,6, +13,1] p=0,00 q=0,00 | +7,8% [+0,6, +15,0] p=0,02 q=0,05 |
| iTransformer (kriz ağırlıklı, W=2) | +12,1% [+1,9, +22,3] p=0,01 q=0,03 | +20,8% [-11,8, +53,4] p=0,11 q=0,13 | +8,6% [+4,3, +12,9] p=0,00 q=0,00 | +8,4% [+1,3, +15,4] p=0,01 q=0,05 |


**QLIKE: iyileşme, ağırlıksız HAR+ortak'a göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+ortak (ağırlıksız) | – | – | – | – |
| HAR+ortak (kriz ağırlıklı, W=2) | +0,5% [-0,3, +1,2] p=0,10 q=0,25 | +2,1% [-0,6, +4,9] p=0,07 q=0,35 | -0,0% [-0,4, +0,3] p=0,58 q=0,88 | -0,1% [-0,6, +0,3] p=0,73 q=0,73 |
| HAR (ağırlıksız) | -9,3% [-23,5, +5,0] p=0,90 q=0,90 | -33,8% [-91,0, +23,5] p=0,87 q=0,87 | -1,7% [-4,7, +1,2] p=0,88 q=0,88 | +0,6% [-7,1, +8,2] p=0,44 q=0,55 |
| HAR (kriz ağırlıklı, W=2) | -7,6% [-20,3, +5,2] p=0,88 q=0,90 | -28,7% [-80,2, +22,8] p=0,86 q=0,87 | -1,1% [-3,8, +1,7] p=0,78 q=0,88 | +0,8% [-6,9, +8,5] p=0,42 q=0,55 |
| iTransformer (ağırlıksız) | +3,1% [-2,7, +8,9] p=0,15 q=0,25 | -10,5% [-31,6, +10,7] p=0,83 q=0,87 | +7,3% [+4,1, +10,4] p=0,00 q=0,00 | +8,3% [+4,7, +11,9] p=0,00 q=0,00 |
| iTransformer (kriz ağırlıklı, W=2) | +3,9% [-0,5, +8,4] p=0,04 q=0,21 | -5,9% [-20,9, +9,0] p=0,78 q=0,87 | +7,0% [+3,8, +10,2] p=0,00 q=0,00 | +8,9% [+4,6, +13,2] p=0,00 q=0,00 |


**QLIKE: iyileşme, kendi ağırlıksız haline göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+ortak (ağırlıksız) | – | – | – | – |
| HAR+ortak (kriz ağırlıklı, W=2) | +0,5% [-0,3, +1,2] p=0,10 q=0,16 | +2,1% [-0,6, +4,9] p=0,07 q=0,10 | -0,0% [-0,4, +0,3] p=0,58 q=0,83 | -0,1% [-0,6, +0,3] p=0,73 q=0,73 |
| HAR (ağırlıksız) | – | – | – | – |
| HAR (kriz ağırlıklı, W=2) | +1,6% [+0,0, +3,1] p=0,02 q=0,07 | +3,8% [-0,6, +8,2] p=0,05 q=0,10 | +0,6% [-0,1, +1,4] p=0,05 q=0,15 | +0,2% [-0,7, +1,2] p=0,32 q=0,48 |
| iTransformer (ağırlıksız) | – | – | – | – |
| iTransformer (kriz ağırlıklı, W=2) | +0,9% [-1,0, +2,7] p=0,18 q=0,18 | +4,1% [-2,1, +10,3] p=0,10 q=0,10 | -0,3% [-0,9, +0,3] p=0,83 q=0,83 | +0,6% [-0,4, +1,7] p=0,12 q=0,37 |


### ana · girdi=ff3 · haftalik (h=1) · HAR gecikmesi 1/4/13 (2 haftalıkta eşdeğer dönem sayıları) · ayrım 2012


**MSE, ortalama hata (düşük iyi)**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+ortak (ağırlıksız) | 0,8954 | 1,0208 | 0,8723 | 0,9239 |
| HAR+ortak (kriz ağırlıklı, W=2) | 0,8955 | 1,0118 | 0,874 | 0,9257 |
| HAR (ağırlıksız) | 0,9341 | 1,195 | 0,8859 | 0,9246 |
| HAR (kriz ağırlıklı, W=2) | 0,9307 | 1,1787 | 0,8849 | 0,9221 |
| iTransformer (ağırlıksız) | 0,8704 | 1,0212 | 0,8425 | 0,8929 |
| iTransformer (kriz ağırlıklı, W=2) | 0,8755 | 1,0226 | 0,8483 | 0,9081 |


**MSE: iyileşme, ağırlıksız HAR'a göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+ortak (ağırlıksız) | +4,1% [-0,3, +8,6] p=0,03 q=0,04 | +14,6% [-6,0, +35,2] p=0,08 q=0,11 | +1,5% [+0,2, +2,9] p=0,01 q=0,02 | +0,1% [-3,0, +3,2] p=0,48 q=0,53 |
| HAR+ortak (kriz ağırlıklı, W=2) | +4,1% [-0,6, +8,9] p=0,04 q=0,04 | +15,3% [-6,6, +37,2] p=0,09 q=0,11 | +1,3% [-0,1, +2,8] p=0,03 q=0,04 | -0,1% [-3,4, +3,2] p=0,53 q=0,53 |
| HAR (ağırlıksız) | – | – | – | – |
| HAR (kriz ağırlıklı, W=2) | +0,4% [+0,0, +0,7] p=0,02 q=0,04 | +1,4% [+0,0, +2,7] p=0,03 q=0,11 | +0,1% [-0,1, +0,3] p=0,17 q=0,17 | +0,3% [-0,1, +0,7] p=0,09 q=0,23 |
| iTransformer (ağırlıksız) | +6,8% [+2,2, +11,4] p=0,00 q=0,01 | +14,5% [-6,4, +35,5] p=0,09 q=0,11 | +4,9% [+3,0, +6,8] p=0,00 q=0,00 | +3,4% [-0,2, +7,1] p=0,03 q=0,17 |
| iTransformer (kriz ağırlıklı, W=2) | +6,3% [+1,2, +11,3] p=0,01 q=0,02 | +14,4% [-8,7, +37,6] p=0,11 q=0,11 | +4,2% [+2,2, +6,2] p=0,00 q=0,00 | +1,8% [-2,6, +6,1] p=0,21 q=0,35 |


**MSE: iyileşme, ağırlıksız HAR+ortak'a göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+ortak (ağırlıksız) | – | – | – | – |
| HAR+ortak (kriz ağırlıklı, W=2) | -0,0% [-0,3, +0,3] p=0,52 q=0,86 | +0,9% [-0,8, +2,5] p=0,15 q=0,74 | -0,2% [-0,3, -0,1] p=1,00 q=1,00 | -0,2% [-0,5, +0,1] p=0,88 q=0,88 |
| HAR (ağırlıksız) | -4,3% [-9,0, +0,3] p=0,97 q=0,97 | -17,1% [-41,2, +7,0] p=0,92 q=0,92 | -1,6% [-2,9, -0,2] p=0,99 q=1,00 | -0,1% [-3,2, +3,0] p=0,52 q=0,65 |
| HAR (kriz ağırlıklı, W=2) | -3,9% [-8,3, +0,4] p=0,96 q=0,97 | -15,5% [-38,0, +7,1] p=0,91 q=0,92 | -1,5% [-2,7, -0,2] p=0,99 q=1,00 | +0,2% [-2,7, +3,1] p=0,45 q=0,65 |
| iTransformer (ağırlıksız) | +2,8% [+1,5, +4,1] p=0,00 q=0,00 | -0,0% [-4,0, +3,9] p=0,51 q=0,88 | +3,4% [+2,2, +4,7] p=0,00 q=0,00 | +3,4% [+1,3, +5,4] p=0,00 q=0,01 |
| iTransformer (kriz ağırlıklı, W=2) | +2,2% [+0,8, +3,7] p=0,00 q=0,00 | -0,2% [-5,5, +5,1] p=0,53 q=0,88 | +2,7% [+1,5, +4,0] p=0,00 q=0,00 | +1,7% [-0,6, +4,0] p=0,07 q=0,19 |


**MSE: iyileşme, kendi ağırlıksız haline göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+ortak (ağırlıksız) | – | – | – | – |
| HAR+ortak (kriz ağırlıklı, W=2) | -0,0% [-0,3, +0,3] p=0,52 q=0,78 | +0,9% [-0,8, +2,5] p=0,15 q=0,22 | -0,2% [-0,3, -0,1] p=1,00 q=1,00 | -0,2% [-0,5, +0,1] p=0,88 q=0,99 |
| HAR (ağırlıksız) | – | – | – | – |
| HAR (kriz ağırlıklı, W=2) | +0,4% [+0,0, +0,7] p=0,02 q=0,06 | +1,4% [+0,0, +2,7] p=0,03 q=0,08 | +0,1% [-0,1, +0,3] p=0,17 q=0,51 | +0,3% [-0,1, +0,7] p=0,09 q=0,27 |
| iTransformer (ağırlıksız) | – | – | – | – |
| iTransformer (kriz ağırlıklı, W=2) | -0,6% [-1,3, +0,1] p=0,95 q=0,95 | -0,1% [-3,0, +2,7] p=0,54 q=0,54 | -0,7% [-1,3, -0,1] p=0,99 q=1,00 | -1,7% [-3,1, -0,3] p=0,99 q=0,99 |


**QLIKE, ortalama hata (düşük iyi)**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+ortak (ağırlıksız) | 0,4636 | 0,5364 | 0,4501 | 0,4653 |
| HAR+ortak (kriz ağırlıklı, W=2) | 0,4626 | 0,5269 | 0,4508 | 0,4666 |
| HAR (ağırlıksız) | 0,4974 | 0,7208 | 0,4561 | 0,4612 |
| HAR (kriz ağırlıklı, W=2) | 0,4934 | 0,7023 | 0,4548 | 0,4594 |
| iTransformer (ağırlıksız) | 0,446 | 0,5371 | 0,4292 | 0,4408 |
| iTransformer (kriz ağırlıklı, W=2) | 0,4478 | 0,5327 | 0,432 | 0,4506 |


**QLIKE: iyileşme, ağırlıksız HAR'a göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+ortak (ağırlıksız) | +6,8% [-3,0, +16,6] p=0,09 q=0,09 | +25,6% [-15,3, +66,5] p=0,11 q=0,12 | +1,3% [-0,5, +3,1] p=0,07 q=0,09 | -0,9% [-5,7, +3,9] p=0,64 q=0,67 |
| HAR+ortak (kriz ağırlıklı, W=2) | +7,0% [-3,3, +17,3] p=0,09 q=0,09 | +26,9% [-16,1, +69,9] p=0,11 q=0,12 | +1,2% [-0,7, +3,0] p=0,11 q=0,11 | -1,2% [-6,2, +3,9] p=0,67 q=0,67 |
| HAR (ağırlıksız) | – | – | – | – |
| HAR (kriz ağırlıklı, W=2) | +0,8% [-0,0, +1,6] p=0,03 q=0,05 | +2,6% [-0,7, +5,9] p=0,07 q=0,12 | +0,3% [+0,0, +0,5] p=0,02 q=0,04 | +0,4% [-0,1, +0,9] p=0,06 q=0,23 |
| iTransformer (ağırlıksız) | +10,3% [+0,6, +20,1] p=0,02 q=0,05 | +25,5% [-15,2, +66,2] p=0,11 q=0,12 | +5,9% [+3,2, +8,6] p=0,00 q=0,00 | +4,4% [-2,0, +10,9] p=0,09 q=0,23 |
| iTransformer (kriz ağırlıklı, W=2) | +10,0% [-0,6, +20,5] p=0,03 q=0,05 | +26,1% [-17,9, +70,1] p=0,12 q=0,12 | +5,3% [+2,4, +8,1] p=0,00 q=0,00 | +2,3% [-4,8, +9,4] p=0,26 q=0,44 |


**QLIKE: iyileşme, ağırlıksız HAR+ortak'a göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+ortak (ağırlıksız) | – | – | – | – |
| HAR+ortak (kriz ağırlıklı, W=2) | +0,2% [-0,4, +0,8] p=0,24 q=0,40 | +1,8% [-1,1, +4,7] p=0,12 q=0,59 | -0,1% [-0,3, +0,0] p=0,96 q=0,96 | -0,3% [-0,6, +0,1] p=0,94 q=0,94 |
| HAR (ağırlıksız) | -7,3% [-17,8, +3,2] p=0,91 q=0,91 | -34,4% [-89,4, +20,6] p=0,89 q=0,89 | -1,3% [-3,1, +0,5] p=0,93 q=0,96 | +0,9% [-3,9, +5,7] p=0,36 q=0,45 |
| HAR (kriz ağırlıklı, W=2) | -6,4% [-16,1, +3,2] p=0,90 q=0,91 | -30,9% [-81,5, +19,7] p=0,88 q=0,89 | -1,0% [-2,7, +0,6] p=0,89 q=0,96 | +1,3% [-3,3, +5,8] p=0,29 q=0,45 |
| iTransformer (ağırlıksız) | +3,8% [+1,9, +5,6] p=0,00 q=0,00 | -0,1% [-5,5, +5,3] p=0,52 q=0,86 | +4,6% [+2,8, +6,5] p=0,00 q=0,00 | +5,3% [+1,2, +9,3] p=0,01 q=0,03 |
| iTransformer (kriz ağırlıklı, W=2) | +3,4% [+1,3, +5,5] p=0,00 q=0,00 | +0,7% [-6,7, +8,1] p=0,43 q=0,86 | +4,0% [+2,1, +5,9] p=0,00 q=0,00 | +3,2% [-0,9, +7,2] p=0,06 q=0,16 |


**QLIKE: iyileşme, kendi ağırlıksız haline göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+ortak (ağırlıksız) | – | – | – | – |
| HAR+ortak (kriz ağırlıklı, W=2) | +0,2% [-0,4, +0,8] p=0,24 q=0,36 | +1,8% [-1,1, +4,7] p=0,12 q=0,18 | -0,1% [-0,3, +0,0] p=0,96 q=0,96 | -0,3% [-0,6, +0,1] p=0,94 q=0,99 |
| HAR (ağırlıksız) | – | – | – | – |
| HAR (kriz ağırlıklı, W=2) | +0,8% [-0,0, +1,6] p=0,03 q=0,09 | +2,6% [-0,7, +5,9] p=0,07 q=0,18 | +0,3% [+0,0, +0,5] p=0,02 q=0,07 | +0,4% [-0,1, +0,9] p=0,06 q=0,18 |
| iTransformer (ağırlıksız) | – | – | – | – |
| iTransformer (kriz ağırlıklı, W=2) | -0,4% [-1,5, +0,7] p=0,76 q=0,76 | +0,8% [-3,9, +5,5] p=0,37 q=0,37 | -0,7% [-1,4, +0,1] p=0,96 q=0,96 | -2,2% [-4,0, -0,4] p=0,99 q=0,99 |


### burcu · girdi=ff3 · haftalik (h=1) · HAR gecikmesi 1/4/13 (2 haftalıkta eşdeğer dönem sayıları) · ayrım 2012


**MSE, ortalama hata (düşük iyi)**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+ortak (ağırlıksız) | 0,8954 | 1,0208 | 0,8723 | 0,9239 |
| HAR (ağırlıksız) | 0,9341 | 1,195 | 0,8859 | 0,9246 |
| iTransformer (ağırlıksız) | 0,8704 | 1,0212 | 0,8425 | 0,8929 |


**MSE: iyileşme, ağırlıksız HAR'a göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+ortak (ağırlıksız) | +4,1% [-0,3, +8,6] p=0,03 q=0,03 | +14,6% [-6,0, +35,2] p=0,08 q=0,09 | +1,5% [+0,2, +2,9] p=0,01 q=0,01 | +0,1% [-3,0, +3,2] p=0,48 q=0,48 |
| HAR (ağırlıksız) | – | – | – | – |
| iTransformer (ağırlıksız) | +6,8% [+2,2, +11,4] p=0,00 q=0,00 | +14,5% [-6,4, +35,5] p=0,09 q=0,09 | +4,9% [+3,0, +6,8] p=0,00 q=0,00 | +3,4% [-0,2, +7,1] p=0,03 q=0,07 |


**MSE: iyileşme, ağırlıksız HAR+ortak'a göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+ortak (ağırlıksız) | – | – | – | – |
| HAR (ağırlıksız) | -4,3% [-9,0, +0,3] p=0,97 q=0,97 | -17,1% [-41,2, +7,0] p=0,92 q=0,92 | -1,6% [-2,9, -0,2] p=0,99 q=0,99 | -0,1% [-3,2, +3,0] p=0,52 q=0,52 |
| iTransformer (ağırlıksız) | +2,8% [+1,5, +4,1] p=0,00 q=0,00 | -0,0% [-4,0, +3,9] p=0,51 q=0,92 | +3,4% [+2,2, +4,7] p=0,00 q=0,00 | +3,4% [+1,3, +5,4] p=0,00 q=0,00 |


**MSE: iyileşme, kendi ağırlıksız haline göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+ortak (ağırlıksız) | – | – | – | – |
| HAR (ağırlıksız) | – | – | – | – |
| iTransformer (ağırlıksız) | – | – | – | – |


**QLIKE, ortalama hata (düşük iyi)**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+ortak (ağırlıksız) | 0,4636 | 0,5364 | 0,4501 | 0,4653 |
| HAR (ağırlıksız) | 0,4974 | 0,7208 | 0,4561 | 0,4612 |
| iTransformer (ağırlıksız) | 0,446 | 0,5371 | 0,4292 | 0,4408 |


**QLIKE: iyileşme, ağırlıksız HAR'a göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+ortak (ağırlıksız) | +6,8% [-3,0, +16,6] p=0,09 q=0,09 | +25,6% [-15,3, +66,5] p=0,11 q=0,11 | +1,3% [-0,5, +3,1] p=0,07 q=0,07 | -0,9% [-5,7, +3,9] p=0,64 q=0,64 |
| HAR (ağırlıksız) | – | – | – | – |
| iTransformer (ağırlıksız) | +10,3% [+0,6, +20,1] p=0,02 q=0,04 | +25,5% [-15,2, +66,2] p=0,11 q=0,11 | +5,9% [+3,2, +8,6] p=0,00 q=0,00 | +4,4% [-2,0, +10,9] p=0,09 q=0,19 |


**QLIKE: iyileşme, ağırlıksız HAR+ortak'a göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+ortak (ağırlıksız) | – | – | – | – |
| HAR (ağırlıksız) | -7,3% [-17,8, +3,2] p=0,91 q=0,91 | -34,4% [-89,4, +20,6] p=0,89 q=0,89 | -1,3% [-3,1, +0,5] p=0,93 q=0,93 | +0,9% [-3,9, +5,7] p=0,36 q=0,36 |
| iTransformer (ağırlıksız) | +3,8% [+1,9, +5,6] p=0,00 q=0,00 | -0,1% [-5,5, +5,3] p=0,52 q=0,89 | +4,6% [+2,8, +6,5] p=0,00 q=0,00 | +5,3% [+1,2, +9,3] p=0,01 q=0,01 |


**QLIKE: iyileşme, kendi ağırlıksız haline göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+ortak (ağırlıksız) | – | – | – | – |
| HAR (ağırlıksız) | – | – | – | – |
| iTransformer (ağırlıksız) | – | – | – | – |


### ana · girdi=ff3 · haftalik (h=1) · HAR gecikmesi 1/4/52 (2 haftalıkta eşdeğer dönem sayıları) · ayrım 2012


**MSE, ortalama hata (düşük iyi)**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+ortak (ağırlıksız) | 0,881 | 0,9864 | 0,8615 | 0,9134 |
| HAR+ortak (kriz ağırlıklı, W=2) | 0,8818 | 0,9806 | 0,8635 | 0,9164 |
| HAR (ağırlıksız) | 0,9293 | 1,1704 | 0,8848 | 0,9155 |
| HAR (kriz ağırlıklı, W=2) | 0,9253 | 1,1478 | 0,8842 | 0,9162 |
| PatchTST (ağırlıksız) | 0,8722 | 0,9876 | 0,8508 | 0,9066 |
| PatchTST (kriz ağırlıklı, W=2) | 0,8738 | 0,9827 | 0,8536 | 0,9106 |


**MSE: iyileşme, ağırlıksız HAR'a göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+ortak (ağırlıksız) | +5,2% [+0,9, +9,6] p=0,01 q=0,02 | +15,7% [-4,5, +35,9] p=0,07 q=0,07 | +2,6% [+1,1, +4,1] p=0,00 q=0,00 | +0,2% [-3,0, +3,5] p=0,45 q=0,61 |
| HAR+ortak (kriz ağırlıklı, W=2) | +5,1% [+0,6, +9,7] p=0,01 q=0,02 | +16,2% [-4,8, +37,2] p=0,07 q=0,07 | +2,4% [+0,8, +4,0] p=0,00 q=0,00 | -0,1% [-3,5, +3,3] p=0,52 q=0,61 |
| HAR (ağırlıksız) | – | – | – | – |
| HAR (kriz ağırlıklı, W=2) | +0,4% [-0,0, +0,9] p=0,03 q=0,03 | +1,9% [+0,3, +3,6] p=0,01 q=0,07 | +0,1% [-0,3, +0,4] p=0,33 q=0,33 | -0,1% [-0,6, +0,4] p=0,61 q=0,61 |
| PatchTST (ağırlıksız) | +6,2% [+1,8, +10,5] p=0,00 q=0,01 | +15,6% [-4,4, +35,6] p=0,07 q=0,07 | +3,8% [+2,1, +5,6] p=0,00 q=0,00 | +1,0% [-2,8, +4,7] p=0,31 q=0,61 |
| PatchTST (kriz ağırlıklı, W=2) | +6,0% [+1,4, +10,6] p=0,01 q=0,01 | +16,0% [-5,0, +37,1] p=0,07 q=0,07 | +3,5% [+1,7, +5,4] p=0,00 q=0,00 | +0,5% [-3,4, +4,5] p=0,40 q=0,61 |


**MSE: iyileşme, ağırlıksız HAR+ortak'a göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+ortak (ağırlıksız) | – | – | – | – |
| HAR+ortak (kriz ağırlıklı, W=2) | -0,1% [-0,3, +0,1] p=0,78 q=0,99 | +0,6% [-0,5, +1,7] p=0,15 q=0,74 | -0,2% [-0,4, -0,1] p=1,00 q=1,00 | -0,3% [-0,6, -0,0] p=0,98 q=0,98 |
| HAR (ağırlıksız) | -5,5% [-10,1, -0,9] p=0,99 q=0,99 | -18,7% [-42,6, +5,3] p=0,93 q=0,93 | -2,7% [-4,3, -1,2] p=1,00 q=1,00 | -0,2% [-3,5, +3,0] p=0,55 q=0,72 |
| HAR (kriz ağırlıklı, W=2) | -5,0% [-9,2, -0,8] p=0,99 q=0,99 | -16,4% [-38,4, +5,7] p=0,92 q=0,93 | -2,6% [-4,0, -1,2] p=1,00 q=1,00 | -0,3% [-3,5, +2,9] p=0,57 q=0,72 |
| PatchTST (ağırlıksız) | +1,0% [+0,4, +1,6] p=0,00 q=0,00 | -0,1% [-1,4, +1,2] p=0,58 q=0,93 | +1,2% [+0,6, +1,9] p=0,00 q=0,00 | +0,7% [-0,4, +1,9] p=0,10 q=0,49 |
| PatchTST (kriz ağırlıklı, W=2) | +0,8% [+0,2, +1,5] p=0,01 q=0,02 | +0,4% [-1,3, +2,1] p=0,34 q=0,84 | +0,9% [+0,2, +1,6] p=0,00 q=0,01 | +0,3% [-0,9, +1,5] p=0,30 q=0,72 |


**MSE: iyileşme, kendi ağırlıksız haline göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+ortak (ağırlıksız) | – | – | – | – |
| HAR+ortak (kriz ağırlıklı, W=2) | -0,1% [-0,3, +0,1] p=0,78 q=0,86 | +0,6% [-0,5, +1,7] p=0,15 q=0,22 | -0,2% [-0,4, -0,1] p=1,00 q=1,00 | -0,3% [-0,6, -0,0] p=0,98 q=0,98 |
| HAR (ağırlıksız) | – | – | – | – |
| HAR (kriz ağırlıklı, W=2) | +0,4% [-0,0, +0,9] p=0,03 q=0,10 | +1,9% [+0,3, +3,6] p=0,01 q=0,04 | +0,1% [-0,3, +0,4] p=0,33 q=1,00 | -0,1% [-0,6, +0,4] p=0,61 q=0,98 |
| PatchTST (ağırlıksız) | – | – | – | – |
| PatchTST (kriz ağırlıklı, W=2) | -0,2% [-0,5, +0,2] p=0,86 q=0,86 | +0,5% [-1,0, +2,0] p=0,26 q=0,26 | -0,3% [-0,5, -0,1] p=1,00 q=1,00 | -0,4% [-0,9, +0,0] p=0,97 q=0,98 |


**QLIKE, ortalama hata (düşük iyi)**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+ortak (ağırlıksız) | 0,4518 | 0,5105 | 0,441 | 0,4585 |
| HAR+ortak (kriz ağırlıklı, W=2) | 0,4515 | 0,5041 | 0,4417 | 0,4604 |
| HAR (ağırlıksız) | 0,4882 | 0,6842 | 0,452 | 0,4522 |
| HAR (kriz ağırlıklı, W=2) | 0,4837 | 0,6624 | 0,4507 | 0,4517 |
| PatchTST (ağırlıksız) | 0,4459 | 0,5102 | 0,434 | 0,456 |
| PatchTST (kriz ağırlıklı, W=2) | 0,4454 | 0,5025 | 0,4349 | 0,4584 |


**QLIKE: iyileşme, ağırlıksız HAR'a göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+ortak (ağırlıksız) | +7,5% [-1,3, +16,2] p=0,05 q=0,05 | +25,4% [-12,5, +63,3] p=0,10 q=0,10 | +2,4% [+0,7, +4,2] p=0,00 q=0,01 | -1,4% [-6,0, +3,2] p=0,72 q=0,78 |
| HAR+ortak (kriz ağırlıklı, W=2) | +7,5% [-1,6, +16,6] p=0,05 q=0,05 | +26,3% [-12,9, +65,5] p=0,10 q=0,10 | +2,3% [+0,4, +4,2] p=0,01 q=0,01 | -1,8% [-6,4, +2,8] p=0,78 q=0,78 |
| HAR (ağırlıksız) | – | – | – | – |
| HAR (kriz ağırlıklı, W=2) | +0,9% [+0,0, +1,8] p=0,02 q=0,05 | +3,2% [-0,4, +6,8] p=0,04 q=0,10 | +0,3% [-0,1, +0,7] p=0,08 q=0,08 | +0,1% [-0,5, +0,7] p=0,37 q=0,78 |
| PatchTST (ağırlıksız) | +8,7% [-0,1, +17,4] p=0,03 q=0,05 | +25,4% [-12,3, +63,1] p=0,10 q=0,10 | +4,0% [+1,8, +6,2] p=0,00 q=0,00 | -0,8% [-6,1, +4,4] p=0,62 q=0,78 |
| PatchTST (kriz ağırlıklı, W=2) | +8,8% [-0,4, +17,9] p=0,03 q=0,05 | +26,5% [-12,7, +65,8] p=0,09 q=0,10 | +3,8% [+1,5, +6,1] p=0,00 q=0,00 | -1,4% [-6,7, +3,9] p=0,69 q=0,78 |


**QLIKE: iyileşme, ağırlıksız HAR+ortak'a göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+ortak (ağırlıksız) | – | – | – | – |
| HAR+ortak (kriz ağırlıklı, W=2) | +0,1% [-0,3, +0,5] p=0,34 q=0,56 | +1,2% [-0,6, +3,1] p=0,09 q=0,37 | -0,2% [-0,3, +0,0] p=0,97 q=1,00 | -0,4% [-0,7, -0,1] p=1,00 q=1,00 |
| HAR (ağırlıksız) | -8,1% [-17,5, +1,4] p=0,95 q=0,95 | -34,0% [-84,8, +16,8] p=0,90 q=0,90 | -2,5% [-4,3, -0,7] p=1,00 q=1,00 | +1,4% [-3,1, +5,9] p=0,28 q=0,46 |
| HAR (kriz ağırlıklı, W=2) | -7,1% [-15,7, +1,5] p=0,95 q=0,95 | -29,8% [-75,8, +16,3] p=0,90 q=0,90 | -2,2% [-3,9, -0,5] p=0,99 q=1,00 | +1,5% [-3,1, +6,1] p=0,26 q=0,46 |
| PatchTST (ağırlıksız) | +1,3% [+0,4, +2,2] p=0,00 q=0,01 | +0,1% [-2,2, +2,3] p=0,48 q=0,80 | +1,6% [+0,6, +2,5] p=0,00 q=0,00 | +0,6% [-1,0, +2,1] p=0,25 q=0,46 |
| PatchTST (kriz ağırlıklı, W=2) | +1,4% [+0,4, +2,4] p=0,00 q=0,01 | +1,6% [-1,3, +4,5] p=0,15 q=0,37 | +1,4% [+0,3, +2,4] p=0,00 q=0,01 | +0,0% [-1,5, +1,6] p=0,49 q=0,62 |


**QLIKE: iyileşme, kendi ağırlıksız haline göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+ortak (ağırlıksız) | – | – | – | – |
| HAR+ortak (kriz ağırlıklı, W=2) | +0,1% [-0,3, +0,5] p=0,34 q=0,34 | +1,2% [-0,6, +3,1] p=0,09 q=0,11 | -0,2% [-0,3, +0,0] p=0,97 q=0,97 | -0,4% [-0,7, -0,1] p=1,00 q=1,00 |
| HAR (ağırlıksız) | – | – | – | – |
| HAR (kriz ağırlıklı, W=2) | +0,9% [+0,0, +1,8] p=0,02 q=0,07 | +3,2% [-0,4, +6,8] p=0,04 q=0,11 | +0,3% [-0,1, +0,7] p=0,08 q=0,23 | +0,1% [-0,5, +0,7] p=0,37 q=1,00 |
| PatchTST (ağırlıksız) | – | – | – | – |
| PatchTST (kriz ağırlıklı, W=2) | +0,1% [-0,4, +0,6] p=0,34 q=0,34 | +1,5% [-0,9, +3,9] p=0,11 q=0,11 | -0,2% [-0,5, +0,1] p=0,91 q=0,97 | -0,5% [-1,0, -0,1] p=0,98 q=1,00 |


### burcu · girdi=ham+ads · haftalik (h=1) · HAR gecikmesi 1/4/13 (2 haftalıkta eşdeğer dönem sayıları) · ayrım 2012


**MSE, ortalama hata (düşük iyi)**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+DY (ağırlıksız) | 0,8492 | 1,1918 | 0,7859 | 0,8051 |
| HAR+Lasso (ağırlıksız) | 0,8661 | 1,2702 | 0,7914 | 0,8087 |
| HAR+ortak+DY (ağırlıksız) | 0,8496 | 1,1773 | 0,789 | 0,7991 |
| HAR+ortak+Lasso (ağırlıksız) | 0,8481 | 1,173 | 0,7881 | 0,8035 |
| HAR+ortak (ağırlıksız) | 0,8478 | 1,1732 | 0,7877 | 0,8022 |
| HAR (ağırlıksız) | 0,8846 | 1,3793 | 0,7932 | 0,8079 |
| iTransformer (ağırlıksız) | 0,8353 | 1,1408 | 0,7788 | 0,8095 |


**MSE: iyileşme, ağırlıksız HAR'a göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+DY (ağırlıksız) | +4,0% [-0,7, +8,7] p=0,05 q=0,08 | +13,6% [-4,5, +31,7] p=0,07 q=0,09 | +0,9% [-0,3, +2,1] p=0,07 q=0,22 | +0,4% [-2,0, +2,7] p=0,39 q=0,55 |
| HAR+Lasso (ağırlıksız) | +2,1% [-0,8, +5,0] p=0,08 q=0,08 | +7,9% [-3,1, +18,9] p=0,08 q=0,09 | +0,2% [-0,6, +1,0] p=0,30 q=0,30 | -0,1% [-1,8, +1,6] p=0,55 q=0,55 |
| HAR+ortak+DY (ağırlıksız) | +4,0% [-1,5, +9,4] p=0,08 q=0,08 | +14,6% [-6,2, +35,5] p=0,09 q=0,09 | +0,5% [-1,1, +2,2] p=0,27 q=0,30 | +1,1% [-2,0, +4,2] p=0,25 q=0,55 |
| HAR+ortak+Lasso (ağırlıksız) | +4,1% [-1,4, +9,7] p=0,07 q=0,08 | +15,0% [-6,3, +36,2] p=0,09 q=0,09 | +0,6% [-0,9, +2,2] p=0,21 q=0,30 | +0,5% [-2,3, +3,4] p=0,35 q=0,55 |
| HAR+ortak (ağırlıksız) | +4,2% [-1,4, +9,7] p=0,07 q=0,08 | +14,9% [-6,1, +36,0] p=0,08 q=0,09 | +0,7% [-0,9, +2,2] p=0,19 q=0,30 | +0,7% [-2,0, +3,4] p=0,31 q=0,55 |
| HAR (ağırlıksız) | – | – | – | – |
| iTransformer (ağırlıksız) | +5,6% [-0,7, +11,9] p=0,04 q=0,08 | +17,3% [-6,5, +41,1] p=0,08 q=0,09 | +1,8% [-0,2, +3,8] p=0,04 q=0,22 | -0,2% [-3,9, +3,5] p=0,54 q=0,55 |


**MSE: iyileşme, ağırlıksız HAR+ortak'a göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+DY (ağırlıksız) | -0,2% [-1,2, +0,9] p=0,62 q=0,93 | -1,6% [-5,4, +2,3] p=0,79 q=0,92 | +0,2% [-0,6, +1,1] p=0,30 q=0,82 | -0,4% [-1,9, +1,2] p=0,67 q=0,81 |
| HAR+Lasso (ağırlıksız) | -2,2% [-5,0, +0,7] p=0,93 q=0,93 | -8,3% [-20,2, +3,6] p=0,91 q=0,92 | -0,5% [-1,5, +0,6] p=0,82 q=0,82 | -0,8% [-2,6, +1,0] p=0,81 q=0,81 |
| HAR+ortak+DY (ağırlıksız) | -0,2% [-0,5, +0,1] p=0,89 q=0,93 | -0,4% [-1,0, +0,3] p=0,86 q=0,92 | -0,2% [-0,5, +0,2] p=0,82 q=0,82 | +0,4% [-0,3, +1,1] p=0,13 q=0,78 |
| HAR+ortak+Lasso (ağırlıksız) | -0,0% [-0,2, +0,1] p=0,69 q=0,93 | +0,0% [-0,3, +0,3] p=0,45 q=0,92 | -0,0% [-0,2, +0,1] p=0,75 q=0,82 | -0,2% [-0,6, +0,2] p=0,78 q=0,81 |
| HAR+ortak (ağırlıksız) | – | – | – | – |
| HAR (ağırlıksız) | -4,3% [-10,1, +1,4] p=0,93 q=0,93 | -17,6% [-42,4, +7,2] p=0,92 q=0,92 | -0,7% [-2,3, +0,9] p=0,81 q=0,82 | -0,7% [-3,4, +2,0] p=0,69 q=0,81 |
| iTransformer (ağırlıksız) | +1,5% [+0,3, +2,7] p=0,01 q=0,05 | +2,8% [-1,1, +6,6] p=0,08 q=0,49 | +1,1% [-0,0, +2,3] p=0,03 q=0,15 | -0,9% [-3,8, +2,0] p=0,73 q=0,81 |


**MSE: iyileşme, kendi ağırlıksız haline göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+DY (ağırlıksız) | – | – | – | – |
| HAR+Lasso (ağırlıksız) | – | – | – | – |
| HAR+ortak+DY (ağırlıksız) | – | – | – | – |
| HAR+ortak+Lasso (ağırlıksız) | – | – | – | – |
| HAR+ortak (ağırlıksız) | – | – | – | – |
| HAR (ağırlıksız) | – | – | – | – |
| iTransformer (ağırlıksız) | – | – | – | – |


**QLIKE, ortalama hata (düşük iyi)**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+DY (ağırlıksız) | 0,435 | 0,766 | 0,3739 | 0,3709 |
| HAR+Lasso (ağırlıksız) | 0,4537 | 0,8732 | 0,3762 | 0,3727 |
| HAR+ortak+DY (ağırlıksız) | 0,4339 | 0,745 | 0,3765 | 0,3714 |
| HAR+ortak+Lasso (ağırlıksız) | 0,4322 | 0,7389 | 0,3755 | 0,3725 |
| HAR+ortak (ağırlıksız) | 0,4323 | 0,7392 | 0,3756 | 0,3718 |
| HAR (ağırlıksız) | 0,4815 | 1,0436 | 0,3777 | 0,3703 |
| iTransformer (ağırlıksız) | 0,4211 | 0,6956 | 0,3704 | 0,3753 |


**QLIKE: iyileşme, ağırlıksız HAR'a göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+DY (ağırlıksız) | +9,7% [-4,8, +24,1] p=0,10 q=0,12 | +26,6% [-14,2, +67,4] p=0,10 q=0,11 | +1,0% [-0,2, +2,2] p=0,05 q=0,15 | -0,2% [-2,7, +2,4] p=0,55 q=0,76 |
| HAR+Lasso (ağırlıksız) | +5,8% [-3,3, +14,9] p=0,11 q=0,12 | +16,3% [-9,4, +42,1] p=0,11 q=0,11 | +0,4% [-0,4, +1,2] p=0,15 q=0,30 | -0,7% [-2,5, +1,2] p=0,76 q=0,76 |
| HAR+ortak+DY (ağırlıksız) | +9,9% [-6,4, +26,1] p=0,12 q=0,12 | +28,6% [-17,3, +74,6] p=0,11 q=0,11 | +0,3% [-1,3, +1,9] p=0,35 q=0,35 | -0,3% [-3,6, +3,0] p=0,57 q=0,76 |
| HAR+ortak+Lasso (ağırlıksız) | +10,2% [-6,2, +26,7] p=0,11 q=0,12 | +29,2% [-17,3, +75,7] p=0,11 q=0,11 | +0,6% [-1,1, +2,2] p=0,25 q=0,30 | -0,6% [-4,0, +2,7] p=0,64 q=0,76 |
| HAR+ortak (ağırlıksız) | +10,2% [-6,2, +26,6] p=0,11 q=0,12 | +29,2% [-17,1, +75,5] p=0,11 q=0,11 | +0,6% [-1,1, +2,2] p=0,25 q=0,30 | -0,4% [-3,6, +2,8] p=0,60 q=0,76 |
| HAR (ağırlıksız) | – | – | – | – |
| iTransformer (ağırlıksız) | +12,5% [-6,3, +31,4] p=0,10 q=0,12 | +33,3% [-19,8, +86,5] p=0,11 q=0,11 | +1,9% [-0,1, +4,0] p=0,03 q=0,15 | -1,4% [-5,8, +3,0] p=0,73 q=0,76 |


**QLIKE: iyileşme, ağırlıksız HAR+ortak'a göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+DY (ağırlıksız) | -0,6% [-2,9, +1,7] p=0,71 q=0,98 | -3,6% [-11,6, +4,4] p=0,81 q=0,94 | +0,5% [-0,4, +1,3] p=0,16 q=0,47 | +0,2% [-1,2, +1,7] p=0,38 q=0,80 |
| HAR+Lasso (ağırlıksız) | -4,9% [-13,1, +3,2] p=0,88 q=0,98 | -18,1% [-47,2, +10,9] p=0,89 q=0,94 | -0,2% [-1,3, +1,0] p=0,60 q=0,90 | -0,3% [-2,2, +1,6] p=0,60 q=0,85 |
| HAR+ortak+DY (ağırlıksız) | -0,4% [-0,8, -0,0] p=0,98 q=0,98 | -0,8% [-1,8, +0,2] p=0,94 q=0,94 | -0,2% [-0,6, +0,1] p=0,90 q=0,90 | +0,1% [-0,4, +0,6] p=0,34 q=0,80 |
| HAR+ortak+Lasso (ağırlıksız) | +0,0% [-0,1, +0,2] p=0,41 q=0,98 | +0,0% [-0,4, +0,5] p=0,41 q=0,94 | +0,0% [-0,1, +0,2] p=0,46 q=0,90 | -0,2% [-0,6, +0,2] p=0,85 q=0,85 |
| HAR+ortak (ağırlıksız) | – | – | – | – |
| HAR (ağırlıksız) | -11,4% [-29,7, +6,9] p=0,89 q=0,98 | -41,2% [-106,5, +24,2] p=0,89 q=0,94 | -0,6% [-2,2, +1,1] p=0,75 q=0,90 | +0,4% [-2,8, +3,6] p=0,40 q=0,80 |
| iTransformer (ağırlıksız) | +2,6% [-0,4, +5,5] p=0,04 q=0,26 | +5,9% [-4,4, +16,2] p=0,13 q=0,80 | +1,4% [+0,3, +2,5] p=0,01 q=0,05 | -1,0% [-3,7, +1,8] p=0,75 q=0,85 |


**QLIKE: iyileşme, kendi ağırlıksız haline göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+DY (ağırlıksız) | – | – | – | – |
| HAR+Lasso (ağırlıksız) | – | – | – | – |
| HAR+ortak+DY (ağırlıksız) | – | – | – | – |
| HAR+ortak+Lasso (ağırlıksız) | – | – | – | – |
| HAR+ortak (ağırlıksız) | – | – | – | – |
| HAR (ağırlıksız) | – | – | – | – |
| iTransformer (ağırlıksız) | – | – | – | – |


### ana · girdi=ham · 2haftalik (h=1) · HAR gecikmesi 1/4/13 (2 haftalıkta eşdeğer dönem sayıları) · ayrım 2012


**MSE, ortalama hata (düşük iyi)**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+DY (ağırlıksız) | 0,5679 | 1,0985 | 0,4644 | 0,429 |
| HAR+DY (kriz ağırlıklı, W=2) | 0,5652 | 1,0556 | 0,4695 | 0,4284 |
| HAR+Lasso (ağırlıksız) | 0,5784 | 1,1435 | 0,4681 | 0,4321 |
| HAR+Lasso (kriz ağırlıklı, W=2) | 0,5773 | 1,0984 | 0,4756 | 0,432 |
| HAR+ortak+DY (ağırlıksız) | 0,5726 | 1,1141 | 0,4668 | 0,4311 |
| HAR+ortak+DY (kriz ağırlıklı, W=2) | 0,5698 | 1,0714 | 0,4719 | 0,43 |
| HAR+ortak+Lasso (ağırlıksız) | 0,5679 | 1,0937 | 0,4652 | 0,4314 |
| HAR+ortak+Lasso (kriz ağırlıklı, W=2) | 0,567 | 1,0545 | 0,4718 | 0,4311 |
| HAR+ortak (ağırlıksız) | 0,5668 | 1,0958 | 0,4635 | 0,4295 |
| HAR+ortak (kriz ağırlıklı, W=2) | 0,5652 | 1,0568 | 0,4692 | 0,4297 |
| HAR (ağırlıksız) | 0,5866 | 1,2146 | 0,464 | 0,4316 |
| HAR (kriz ağırlıklı, W=2) | 0,5825 | 1,1636 | 0,469 | 0,4305 |
| PatchTST (ağırlıksız) | 0,5603 | 1,1004 | 0,4548 | 0,436 |
| PatchTST (kriz ağırlıklı, W=2) | 0,5623 | 1,0488 | 0,4673 | 0,4322 |
| iTransformer (ağırlıksız) | 0,5567 | 1,0766 | 0,4551 | 0,4355 |
| iTransformer (kriz ağırlıklı, W=2) | 0,5553 | 1,0311 | 0,4624 | 0,4278 |


**MSE: iyileşme, ağırlıksız HAR'a göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+DY (ağırlıksız) | +3,2% [-3,0, +9,3] p=0,16 q=0,29 | +9,6% [-7,5, +26,6] p=0,14 q=0,19 | -0,1% [-2,1, +1,9] p=0,53 q=0,99 | +0,6% [-3,2, +4,4] p=0,38 q=0,58 |
| HAR+DY (kriz ağırlıklı, W=2) | +3,6% [-4,6, +11,9] p=0,19 q=0,29 | +13,1% [-9,8, +36,0] p=0,14 q=0,19 | -1,2% [-3,8, +1,4] p=0,81 q=0,99 | +0,7% [-4,0, +5,5] p=0,38 q=0,58 |
| HAR+Lasso (ağırlıksız) | +1,4% [-2,4, +5,2] p=0,23 q=0,29 | +5,9% [-4,4, +16,1] p=0,14 q=0,19 | -0,9% [-2,2, +0,4] p=0,91 q=0,99 | -0,1% [-2,1, +1,9] p=0,54 q=0,58 |
| HAR+Lasso (kriz ağırlıklı, W=2) | +1,6% [-4,5, +7,7] p=0,31 q=0,31 | +9,6% [-7,1, +26,2] p=0,13 q=0,19 | -2,5% [-4,6, -0,4] p=0,99 q=0,99 | -0,1% [-3,2, +3,0] p=0,53 q=0,58 |
| HAR+ortak+DY (ağırlıksız) | +2,4% [-3,9, +8,7] p=0,23 q=0,29 | +8,3% [-9,2, +25,8] p=0,18 q=0,19 | -0,6% [-2,6, +1,4] p=0,73 q=0,99 | +0,1% [-5,6, +5,9] p=0,48 q=0,58 |
| HAR+ortak+DY (kriz ağırlıklı, W=2) | +2,9% [-5,5, +11,2] p=0,25 q=0,29 | +11,8% [-11,6, +35,2] p=0,17 q=0,19 | -1,7% [-4,2, +0,8] p=0,91 q=0,99 | +0,4% [-6,1, +6,8] p=0,46 q=0,58 |
| HAR+ortak+Lasso (ağırlıksız) | +3,2% [-3,7, +10,1] p=0,18 q=0,29 | +10,0% [-9,0, +28,9] p=0,16 q=0,19 | -0,3% [-2,3, +1,8] p=0,60 q=0,99 | +0,0% [-6,1, +6,2] p=0,50 q=0,58 |
| HAR+ortak+Lasso (kriz ağırlıklı, W=2) | +3,3% [-5,6, +12,3] p=0,23 q=0,29 | +13,2% [-11,5, +37,9] p=0,15 q=0,19 | -1,7% [-4,3, +1,0] p=0,89 q=0,99 | +0,1% [-6,7, +6,9] p=0,49 q=0,58 |
| HAR+ortak (ağırlıksız) | +3,4% [-3,3, +10,0] p=0,16 q=0,29 | +9,8% [-8,7, +28,3] p=0,15 q=0,19 | +0,1% [-1,9, +2,1] p=0,46 q=0,99 | +0,5% [-5,2, +6,2] p=0,43 q=0,58 |
| HAR+ortak (kriz ağırlıklı, W=2) | +3,7% [-5,0, +12,3] p=0,21 q=0,29 | +13,0% [-11,3, +37,3] p=0,15 q=0,19 | -1,1% [-3,7, +1,5] p=0,80 q=0,99 | +0,4% [-6,0, +6,9] p=0,45 q=0,58 |
| HAR (ağırlıksız) | – | – | – | – |
| HAR (kriz ağırlıklı, W=2) | +0,7% [-1,5, +3,0] p=0,27 q=0,29 | +4,2% [-1,7, +10,1] p=0,09 q=0,19 | -1,1% [-2,0, -0,2] p=0,99 q=0,99 | +0,3% [-1,2, +1,7] p=0,37 q=0,58 |
| PatchTST (ağırlıksız) | +4,5% [-4,0, +13,0] p=0,15 q=0,29 | +9,4% [-13,3, +32,1] p=0,21 q=0,21 | +2,0% [-1,3, +5,3] p=0,12 q=0,99 | -1,0% [-11,0, +9,0] p=0,58 q=0,58 |
| PatchTST (kriz ağırlıklı, W=2) | +4,2% [-6,1, +14,4] p=0,21 q=0,29 | +13,6% [-13,9, +41,2] p=0,17 q=0,19 | -0,7% [-4,5, +3,1] p=0,64 q=0,99 | -0,1% [-10,1, +9,8] p=0,51 q=0,58 |
| iTransformer (ağırlıksız) | +5,1% [-3,2, +13,4] p=0,12 q=0,29 | +11,4% [-10,5, +33,2] p=0,16 q=0,19 | +1,9% [-1,7, +5,5] p=0,15 q=0,99 | -0,9% [-12,9, +11,1] p=0,56 q=0,58 |
| iTransformer (kriz ağırlıklı, W=2) | +5,3% [-4,8, +15,4] p=0,15 q=0,29 | +15,1% [-11,9, +42,2] p=0,14 q=0,19 | +0,4% [-3,4, +4,1] p=0,43 q=0,99 | +0,9% [-9,8, +11,5] p=0,44 q=0,58 |


**MSE: iyileşme, ağırlıksız HAR+ortak'a göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+DY (ağırlıksız) | -0,2% [-1,2, +0,8] p=0,65 q=1,00 | -0,2% [-2,0, +1,5] p=0,61 q=0,83 | -0,2% [-1,3, +0,9] p=0,63 q=1,00 | +0,1% [-2,7, +2,9] p=0,47 q=0,81 |
| HAR+DY (kriz ağırlıklı, W=2) | +0,3% [-1,7, +2,2] p=0,39 q=1,00 | +3,7% [-1,3, +8,7] p=0,08 q=0,48 | -1,3% [-2,7, +0,2] p=0,96 q=1,00 | +0,3% [-2,7, +3,2] p=0,43 q=0,81 |
| HAR+Lasso (ağırlıksız) | -2,1% [-5,2, +1,1] p=0,90 q=1,00 | -4,4% [-13,6, +4,9] p=0,82 q=0,91 | -1,0% [-2,3, +0,3] p=0,93 q=1,00 | -0,6% [-5,0, +3,8] p=0,61 q=0,81 |
| HAR+Lasso (kriz ağırlıklı, W=2) | -1,9% [-3,3, -0,4] p=0,99 q=1,00 | -0,2% [-2,9, +2,4] p=0,57 q=0,83 | -2,6% [-4,2, -1,0] p=1,00 q=1,00 | -0,6% [-5,1, +3,9] p=0,60 q=0,81 |
| HAR+ortak+DY (ağırlıksız) | -1,0% [-1,7, -0,3] p=1,00 q=1,00 | -1,7% [-2,9, -0,4] p=0,99 q=0,99 | -0,7% [-1,4, +0,0] p=0,97 q=1,00 | -0,4% [-1,3, +0,5] p=0,79 q=0,81 |
| HAR+ortak+DY (kriz ağırlıklı, W=2) | -0,5% [-2,4, +1,3] p=0,71 q=1,00 | +2,2% [-3,3, +7,7] p=0,22 q=0,48 | -1,8% [-2,8, -0,8] p=1,00 q=1,00 | -0,1% [-1,8, +1,5] p=0,56 q=0,81 |
| HAR+ortak+Lasso (ağırlıksız) | -0,2% [-0,6, +0,2] p=0,82 q=1,00 | +0,2% [-0,6, +0,9] p=0,32 q=0,59 | -0,4% [-0,8, +0,0] p=0,97 q=1,00 | -0,5% [-1,5, +0,6] p=0,81 q=0,81 |
| HAR+ortak+Lasso (kriz ağırlıklı, W=2) | -0,0% [-2,5, +2,4] p=0,51 q=1,00 | +3,8% [-3,2, +10,7] p=0,15 q=0,48 | -1,8% [-2,8, -0,8] p=1,00 q=1,00 | -0,4% [-2,2, +1,5] p=0,66 q=0,81 |
| HAR+ortak (ağırlıksız) | – | – | – | – |
| HAR+ortak (kriz ağırlıklı, W=2) | +0,3% [-1,9, +2,5] p=0,40 q=1,00 | +3,6% [-2,9, +10,0] p=0,14 q=0,48 | -1,2% [-2,1, -0,4] p=1,00 q=1,00 | -0,1% [-1,6, +1,5] p=0,52 q=0,81 |
| HAR (ağırlıksız) | -3,5% [-10,4, +3,4] p=0,84 q=1,00 | -10,8% [-31,4, +9,7] p=0,85 q=0,91 | -0,1% [-2,1, +1,9] p=0,54 q=1,00 | -0,5% [-6,2, +5,3] p=0,57 q=0,81 |
| HAR (kriz ağırlıklı, W=2) | -2,8% [-7,6, +2,0] p=0,87 q=1,00 | -6,2% [-20,2, +7,9] p=0,80 q=0,91 | -1,2% [-3,1, +0,7] p=0,89 q=1,00 | -0,2% [-6,2, +5,7] p=0,53 q=0,81 |
| PatchTST (ağırlıksız) | +1,1% [-1,4, +3,7] p=0,19 q=0,95 | -0,4% [-5,9, +5,0] p=0,56 q=0,83 | +1,9% [-0,2, +3,9] p=0,04 q=0,50 | -1,5% [-7,2, +4,1] p=0,70 q=0,81 |
| PatchTST (kriz ağırlıklı, W=2) | +0,8% [-3,1, +4,7] p=0,34 q=1,00 | +4,3% [-6,0, +14,6] p=0,21 q=0,48 | -0,8% [-3,1, +1,4] p=0,76 q=1,00 | -0,6% [-6,1, +4,8] p=0,59 q=0,81 |
| iTransformer (ağırlıksız) | +1,8% [-0,6, +4,1] p=0,07 q=0,95 | +1,8% [-2,7, +6,2] p=0,22 q=0,48 | +1,8% [-0,5, +4,2] p=0,07 q=0,50 | -1,4% [-8,7, +5,9] p=0,64 q=0,81 |
| iTransformer (kriz ağırlıklı, W=2) | +2,0% [-1,7, +5,8] p=0,15 q=0,95 | +5,9% [-3,8, +15,7] p=0,12 q=0,48 | +0,2% [-1,9, +2,4] p=0,41 q=1,00 | +0,4% [-5,5, +6,2] p=0,45 q=0,81 |


**MSE: iyileşme, kendi ağırlıksız haline göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+DY (ağırlıksız) | – | – | – | – |
| HAR+DY (kriz ağırlıklı, W=2) | +0,5% [-1,8, +2,7] p=0,34 q=0,51 | +3,9% [-2,6, +10,4] p=0,12 q=0,14 | -1,1% [-2,0, -0,2] p=0,99 q=1,00 | +0,2% [-1,3, +1,7] p=0,42 q=0,52 |
| HAR+Lasso (ağırlıksız) | – | – | – | – |
| HAR+Lasso (kriz ağırlıklı, W=2) | +0,2% [-2,2, +2,6] p=0,44 q=0,51 | +3,9% [-2,9, +10,8] p=0,13 q=0,14 | -1,6% [-2,6, -0,6] p=1,00 q=1,00 | +0,0% [-1,6, +1,6] p=0,50 q=0,52 |
| HAR+ortak+DY (ağırlıksız) | – | – | – | – |
| HAR+ortak+DY (kriz ağırlıklı, W=2) | +0,5% [-1,8, +2,7] p=0,34 q=0,51 | +3,8% [-2,7, +10,3] p=0,13 q=0,14 | -1,1% [-2,0, -0,2] p=0,99 q=1,00 | +0,2% [-1,3, +1,8] p=0,38 q=0,52 |
| HAR+ortak+Lasso (ağırlıksız) | – | – | – | – |
| HAR+ortak+Lasso (kriz ağırlıklı, W=2) | +0,1% [-2,1, +2,4] p=0,45 q=0,51 | +3,6% [-2,9, +10,1] p=0,14 q=0,14 | -1,4% [-2,3, -0,5] p=1,00 q=1,00 | +0,1% [-1,6, +1,7] p=0,47 q=0,52 |
| HAR+ortak (ağırlıksız) | – | – | – | – |
| HAR+ortak (kriz ağırlıklı, W=2) | +0,3% [-1,9, +2,5] p=0,40 q=0,51 | +3,6% [-2,9, +10,0] p=0,14 q=0,14 | -1,2% [-2,1, -0,4] p=1,00 q=1,00 | -0,1% [-1,6, +1,5] p=0,52 q=0,52 |
| HAR (ağırlıksız) | – | – | – | – |
| HAR (kriz ağırlıklı, W=2) | +0,7% [-1,5, +3,0] p=0,27 q=0,51 | +4,2% [-1,7, +10,1] p=0,09 q=0,14 | -1,1% [-2,0, -0,2] p=0,99 q=1,00 | +0,3% [-1,2, +1,7] p=0,37 q=0,52 |
| PatchTST (ağırlıksız) | – | – | – | – |
| PatchTST (kriz ağırlıklı, W=2) | -0,4% [-2,8, +2,0] p=0,61 q=0,61 | +4,7% [-1,0, +10,4] p=0,06 q=0,14 | -2,7% [-4,4, -1,0] p=1,00 q=1,00 | +0,9% [-2,4, +4,2] p=0,30 q=0,52 |
| iTransformer (ağırlıksız) | – | – | – | – |
| iTransformer (kriz ağırlıklı, W=2) | +0,2% [-2,0, +2,5] p=0,41 q=0,51 | +4,2% [-1,8, +10,3] p=0,09 q=0,14 | -1,6% [-2,9, -0,3] p=0,99 q=1,00 | +1,8% [-1,1, +4,6] p=0,12 q=0,52 |


**QLIKE, ortalama hata (düşük iyi)**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+DY (ağırlıksız) | 0,3646 | 1,0281 | 0,2351 | 0,2166 |
| HAR+DY (kriz ağırlıklı, W=2) | 0,3532 | 0,9444 | 0,2378 | 0,2173 |
| HAR+Lasso (ağırlıksız) | 0,3832 | 1,1309 | 0,2372 | 0,2181 |
| HAR+Lasso (kriz ağırlıklı, W=2) | 0,3711 | 1,0353 | 0,2414 | 0,2197 |
| HAR+ortak+DY (ağırlıksız) | 0,3685 | 1,0467 | 0,2361 | 0,217 |
| HAR+ortak+DY (kriz ağırlıklı, W=2) | 0,357 | 0,9637 | 0,2386 | 0,2171 |
| HAR+ortak+Lasso (ağırlıksız) | 0,362 | 1,009 | 0,2357 | 0,2188 |
| HAR+ortak+Lasso (kriz ağırlıklı, W=2) | 0,3518 | 0,9302 | 0,2388 | 0,2193 |
| HAR+ortak (ağırlıksız) | 0,3623 | 1,0155 | 0,2347 | 0,2175 |
| HAR+ortak (kriz ağırlıklı, W=2) | 0,352 | 0,9382 | 0,2376 | 0,2183 |
| HAR (ağırlıksız) | 0,4061 | 1,2786 | 0,2357 | 0,2163 |
| HAR (kriz ağırlıklı, W=2) | 0,3921 | 1,1766 | 0,239 | 0,2172 |
| PatchTST (ağırlıksız) | 0,3535 | 0,9826 | 0,2306 | 0,2226 |
| PatchTST (kriz ağırlıklı, W=2) | 0,3451 | 0,8986 | 0,2371 | 0,2213 |
| iTransformer (ağırlıksız) | 0,3486 | 0,959 | 0,2294 | 0,221 |
| iTransformer (kriz ağırlıklı, W=2) | 0,3389 | 0,8785 | 0,2336 | 0,2177 |


**QLIKE: iyileşme, ağırlıksız HAR'a göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+DY (ağırlıksız) | +10,2% [-9,3, +29,7] p=0,15 q=0,18 | +19,6% [-16,4, +55,6] p=0,15 q=0,17 | +0,3% [-1,6, +2,1] p=0,39 q=1,00 | -0,1% [-4,2, +3,9] p=0,53 q=0,80 |
| HAR+DY (kriz ağırlıklı, W=2) | +13,0% [-12,5, +38,5] p=0,16 q=0,18 | +26,1% [-21,0, +73,2] p=0,14 q=0,17 | -0,9% [-3,2, +1,4] p=0,78 q=1,00 | -0,5% [-5,6, +4,7] p=0,57 q=0,80 |
| HAR+Lasso (ağırlıksız) | +5,6% [-5,9, +17,2] p=0,17 q=0,18 | +11,6% [-9,7, +32,8] p=0,15 q=0,17 | -0,6% [-1,7, +0,5] p=0,87 q=1,00 | -0,8% [-3,2, +1,5] p=0,76 q=0,80 |
| HAR+Lasso (kriz ağırlıklı, W=2) | +8,6% [-10,0, +27,2] p=0,18 q=0,18 | +19,0% [-15,2, +53,2] p=0,14 q=0,17 | -2,4% [-4,0, -0,8] p=1,00 q=1,00 | -1,6% [-5,2, +2,0] p=0,80 q=0,80 |
| HAR+ortak+DY (ağırlıksız) | +9,3% [-10,0, +28,5] p=0,17 q=0,18 | +18,1% [-17,5, +53,8] p=0,16 q=0,17 | -0,2% [-2,0, +1,7] p=0,57 q=1,00 | -0,4% [-6,9, +6,1] p=0,54 q=0,80 |
| HAR+ortak+DY (kriz ağırlıklı, W=2) | +12,1% [-13,2, +37,4] p=0,18 q=0,18 | +24,6% [-22,1, +71,4] p=0,15 q=0,17 | -1,2% [-3,4, +0,9] p=0,87 q=1,00 | -0,4% [-7,7, +7,0] p=0,54 q=0,80 |
| HAR+ortak+Lasso (ağırlıksız) | +10,8% [-10,6, +32,3] p=0,16 q=0,18 | +21,1% [-18,3, +60,5] p=0,15 q=0,17 | +0,0% [-1,8, +1,8] p=0,50 q=1,00 | -1,2% [-8,1, +5,8] p=0,63 q=0,80 |
| HAR+ortak+Lasso (kriz ağırlıklı, W=2) | +13,4% [-13,9, +40,6] p=0,17 q=0,18 | +27,2% [-22,8, +77,3] p=0,15 q=0,17 | -1,3% [-3,5, +0,9] p=0,88 q=1,00 | -1,4% [-9,0, +6,3] p=0,64 q=0,80 |
| HAR+ortak (ağırlıksız) | +10,8% [-10,1, +31,6] p=0,16 q=0,18 | +20,6% [-17,9, +59,0] p=0,15 q=0,17 | +0,4% [-1,4, +2,2] p=0,32 q=1,00 | -0,6% [-7,0, +5,9] p=0,57 q=0,80 |
| HAR+ortak (kriz ağırlıklı, W=2) | +13,3% [-13,3, +39,9] p=0,16 q=0,18 | +26,6% [-22,5, +75,7] p=0,15 q=0,17 | -0,8% [-3,0, +1,4] p=0,76 q=1,00 | -1,0% [-8,2, +6,3] p=0,60 q=0,80 |
| HAR (ağırlıksız) | – | – | – | – |
| HAR (kriz ağırlıklı, W=2) | +3,4% [-3,7, +10,5] p=0,17 q=0,18 | +8,0% [-4,9, +20,9] p=0,12 q=0,17 | -1,4% [-2,2, -0,6] p=1,00 q=1,00 | -0,4% [-1,9, +1,0] p=0,72 q=0,80 |
| PatchTST (ağırlıksız) | +13,0% [-13,2, +39,1] p=0,17 q=0,18 | +23,2% [-24,9, +71,2] p=0,18 q=0,18 | +2,1% [-0,9, +5,2] p=0,08 q=0,62 | -2,9% [-14,6, +8,8] p=0,69 q=0,80 |
| PatchTST (kriz ağırlıklı, W=2) | +15,0% [-15,6, +45,6] p=0,17 q=0,18 | +29,7% [-26,3, +85,8] p=0,15 q=0,17 | -0,6% [-3,8, +2,6] p=0,64 q=1,00 | -2,3% [-13,4, +8,8] p=0,66 q=0,80 |
| iTransformer (ağırlıksız) | +14,1% [-11,5, +39,8] p=0,14 q=0,18 | +25,0% [-21,9, +71,9] p=0,15 q=0,17 | +2,7% [-0,5, +5,9] p=0,05 q=0,62 | -2,2% [-15,6, +11,2] p=0,62 q=0,80 |
| iTransformer (kriz ağırlıklı, W=2) | +16,5% [-14,2, +47,2] p=0,15 q=0,18 | +31,3% [-24,8, +87,4] p=0,14 q=0,17 | +0,9% [-2,2, +4,0] p=0,29 q=1,00 | -0,7% [-12,2, +10,9] p=0,54 q=0,80 |


**QLIKE: iyileşme, ağırlıksız HAR+ortak'a göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+DY (ağırlıksız) | -0,7% [-2,4, +1,1] p=0,77 q=0,96 | -1,2% [-4,4, +1,9] p=0,78 q=0,91 | -0,2% [-1,4, +1,1] p=0,59 q=1,00 | +0,4% [-2,9, +3,8] p=0,40 q=0,82 |
| HAR+DY (kriz ağırlıklı, W=2) | +2,5% [-2,8, +7,8] p=0,18 q=0,48 | +7,0% [-3,9, +17,9] p=0,11 q=0,36 | -1,3% [-2,8, +0,2] p=0,95 q=1,00 | +0,1% [-3,2, +3,3] p=0,48 q=0,82 |
| HAR+Lasso (ağırlıksız) | -5,8% [-16,3, +4,7] p=0,86 q=0,96 | -11,4% [-33,1, +10,4] p=0,84 q=0,91 | -1,0% [-2,3, +0,3] p=0,94 q=1,00 | -0,3% [-5,0, +4,5] p=0,54 q=0,82 |
| HAR+Lasso (kriz ağırlıklı, W=2) | -2,4% [-5,3, +0,4] p=0,95 q=0,96 | -2,0% [-7,6, +3,7] p=0,75 q=0,91 | -2,8% [-4,4, -1,3] p=1,00 q=1,00 | -1,0% [-5,8, +3,8] p=0,66 q=0,82 |
| HAR+ortak+DY (ağırlıksız) | -1,7% [-3,6, +0,2] p=0,96 q=0,96 | -3,1% [-6,8, +0,7] p=0,94 q=0,94 | -0,6% [-1,3, +0,2] p=0,93 q=1,00 | +0,2% [-0,5, +1,0] p=0,29 q=0,82 |
| HAR+ortak+DY (kriz ağırlıklı, W=2) | +1,5% [-3,6, +6,5] p=0,29 q=0,54 | +5,1% [-5,3, +15,5] p=0,17 q=0,36 | -1,6% [-2,5, -0,8] p=1,00 q=1,00 | +0,2% [-1,9, +2,3] p=0,43 q=0,82 |
| HAR+ortak+Lasso (ağırlıksız) | +0,1% [-0,7, +0,9] p=0,43 q=0,71 | +0,6% [-0,8, +2,1] p=0,19 q=0,36 | -0,4% [-0,8, +0,0] p=0,97 q=1,00 | -0,6% [-1,8, +0,6] p=0,83 q=0,83 |
| HAR+ortak+Lasso (kriz ağırlıklı, W=2) | +2,9% [-4,3, +10,1] p=0,22 q=0,48 | +8,4% [-6,3, +23,1] p=0,14 q=0,36 | -1,7% [-2,6, -0,9] p=1,00 q=1,00 | -0,8% [-2,9, +1,3] p=0,77 q=0,82 |
| HAR+ortak (ağırlıksız) | – | – | – | – |
| HAR+ortak (kriz ağırlıklı, W=2) | +2,8% [-3,7, +9,3] p=0,20 q=0,48 | +7,6% [-5,8, +21,0] p=0,14 q=0,36 | -1,2% [-2,0, -0,4] p=1,00 q=1,00 | -0,4% [-2,1, +1,4] p=0,66 q=0,82 |
| HAR (ağırlıksız) | -12,1% [-35,5, +11,3] p=0,84 q=0,96 | -25,9% [-74,3, +22,5] p=0,85 q=0,91 | -0,4% [-2,2, +1,4] p=0,68 q=1,00 | +0,6% [-5,8, +7,0] p=0,43 q=0,82 |
| HAR (kriz ağırlıklı, W=2) | -8,2% [-23,7, +7,3] p=0,85 q=0,96 | -15,9% [-48,2, +16,4] p=0,83 q=0,91 | -1,8% [-3,6, +0,0] p=0,97 q=1,00 | +0,1% [-6,2, +6,5] p=0,48 q=0,82 |
| PatchTST (ağırlıksız) | +2,4% [-3,9, +8,7] p=0,22 q=0,48 | +3,2% [-9,2, +15,7] p=0,31 q=0,51 | +1,7% [-0,4, +3,9] p=0,06 q=0,43 | -2,3% [-9,3, +4,7] p=0,74 q=0,82 |
| PatchTST (kriz ağırlıklı, W=2) | +4,7% [-6,3, +15,8] p=0,20 q=0,48 | +11,5% [-10,7, +33,8] p=0,16 q=0,36 | -1,0% [-3,1, +1,1] p=0,82 q=1,00 | -1,7% [-8,2, +4,7] p=0,70 q=0,82 |
| iTransformer (ağırlıksız) | +3,8% [-1,8, +9,3] p=0,09 q=0,48 | +5,6% [-5,3, +16,4] p=0,16 q=0,36 | +2,3% [+0,0, +4,5] p=0,03 q=0,38 | -1,6% [-10,1, +6,9] p=0,64 q=0,82 |
| iTransformer (kriz ağırlıklı, W=2) | +6,4% [-4,8, +17,6] p=0,13 q=0,48 | +13,5% [-9,0, +36,0] p=0,12 q=0,36 | +0,5% [-1,5, +2,5] p=0,32 q=1,00 | -0,1% [-6,5, +6,4] p=0,51 q=0,82 |


**QLIKE: iyileşme, kendi ağırlıksız haline göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+DY (ağırlıksız) | – | – | – | – |
| HAR+DY (kriz ağırlıklı, W=2) | +3,1% [-3,6, +9,9] p=0,18 q=0,21 | +8,1% [-5,7, +21,9] p=0,13 q=0,14 | -1,1% [-1,9, -0,4] p=1,00 q=1,00 | -0,3% [-2,0, +1,3] p=0,66 q=0,79 |
| HAR+Lasso (ağırlıksız) | – | – | – | – |
| HAR+Lasso (kriz ağırlıklı, W=2) | +3,2% [-4,3, +10,7] p=0,21 q=0,21 | +8,5% [-6,2, +23,1] p=0,13 q=0,14 | -1,8% [-2,6, -1,0] p=1,00 q=1,00 | -0,7% [-2,4, +1,0] p=0,79 q=0,79 |
| HAR+ortak+DY (ağırlıksız) | – | – | – | – |
| HAR+ortak+DY (kriz ağırlıklı, W=2) | +3,1% [-3,6, +9,8] p=0,18 q=0,21 | +7,9% [-5,7, +21,5] p=0,13 q=0,14 | -1,0% [-1,9, -0,2] p=0,99 q=1,00 | -0,0% [-1,8, +1,8] p=0,51 q=0,79 |
| HAR+ortak+Lasso (ağırlıksız) | – | – | – | – |
| HAR+ortak+Lasso (kriz ağırlıklı, W=2) | +2,8% [-3,7, +9,4] p=0,20 q=0,21 | +7,8% [-5,7, +21,4] p=0,13 q=0,14 | -1,3% [-2,1, -0,6] p=1,00 q=1,00 | -0,2% [-2,0, +1,6] p=0,59 q=0,79 |
| HAR+ortak (ağırlıksız) | – | – | – | – |
| HAR+ortak (kriz ağırlıklı, W=2) | +2,8% [-3,7, +9,3] p=0,20 q=0,21 | +7,6% [-5,8, +21,0] p=0,14 q=0,14 | -1,2% [-2,0, -0,4] p=1,00 q=1,00 | -0,4% [-2,1, +1,4] p=0,66 q=0,79 |
| HAR (ağırlıksız) | – | – | – | – |
| HAR (kriz ağırlıklı, W=2) | +3,4% [-3,7, +10,5] p=0,17 q=0,21 | +8,0% [-4,9, +20,9] p=0,12 q=0,14 | -1,4% [-2,2, -0,6] p=1,00 q=1,00 | -0,4% [-1,9, +1,0] p=0,72 q=0,79 |
| PatchTST (ağırlıksız) | – | – | – | – |
| PatchTST (kriz ağırlıklı, W=2) | +2,4% [-3,3, +8,0] p=0,21 q=0,21 | +8,5% [-2,4, +19,5] p=0,07 q=0,14 | -2,8% [-4,4, -1,2] p=1,00 q=1,00 | +0,6% [-3,1, +4,2] p=0,38 q=0,79 |
| iTransformer (ağırlıksız) | – | – | – | – |
| iTransformer (kriz ağırlıklı, W=2) | +2,8% [-3,4, +8,9] p=0,19 q=0,21 | +8,4% [-4,2, +20,9] p=0,10 q=0,14 | -1,8% [-3,1, -0,5] p=1,00 q=1,00 | +1,5% [-2,3, +5,3] p=0,22 q=0,79 |


### ana · girdi=ham · 2haftalik (h=1) · HAR gecikmesi 1/4/13 (2 haftalıkta eşdeğer dönem sayıları) · ayrım 2015


**MSE, ortalama hata (düşük iyi)**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+DY (ağırlıksız) | 0,5679 | 1,0985 | 0,4643 | 0,4292 |
| HAR+DY (kriz ağırlıklı, W=5) | 0,5754 | 1,03 | 0,4866 | 0,4364 |
| HAR+Lasso (ağırlıksız) | 0,5784 | 1,1432 | 0,4682 | 0,4321 |
| HAR+Lasso (kriz ağırlıklı, W=5) | 0,6841 | 1,1272 | 0,5975 | 0,5562 |
| HAR+ortak+DY (ağırlıksız) | 0,572 | 1,1123 | 0,4665 | 0,4307 |
| HAR+ortak+DY (kriz ağırlıklı, W=5) | 0,5748 | 1,032 | 0,4855 | 0,4336 |
| HAR+ortak+Lasso (ağırlıksız) | 0,5679 | 1,0937 | 0,4652 | 0,4315 |
| HAR+ortak+Lasso (kriz ağırlıklı, W=5) | 0,6795 | 1,1301 | 0,5915 | 0,5501 |
| HAR+ortak (ağırlıksız) | 0,5668 | 1,0958 | 0,4635 | 0,4295 |
| HAR+ortak (kriz ağırlıklı, W=5) | 0,5697 | 1,0208 | 0,4816 | 0,4346 |
| HAR (ağırlıksız) | 0,5866 | 1,2146 | 0,464 | 0,4316 |
| HAR (kriz ağırlıklı, W=5) | 0,583 | 1,1034 | 0,4814 | 0,4336 |
| PatchTST (ağırlıksız) | 0,5569 | 1,0845 | 0,4539 | 0,4336 |
| PatchTST (kriz ağırlıklı, W=5) | 0,5849 | 1,0003 | 0,5038 | 0,4494 |
| iTransformer (ağırlıksız) | 0,5573 | 1,0525 | 0,4606 | 0,4489 |
| iTransformer (kriz ağırlıklı, W=2) | 0,5728 | 1,0424 | 0,4811 | 0,4842 |


**MSE: iyileşme, ağırlıksız HAR'a göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+DY (ağırlıksız) | +3,2% [-2,9, +9,3] p=0,15 q=0,49 | +9,6% [-7,5, +26,6] p=0,14 q=0,22 | -0,1% [-2,1, +1,9] p=0,52 q=1,00 | +0,6% [-3,3, +4,4] p=0,39 q=0,92 |
| HAR+DY (kriz ağırlıklı, W=5) | +1,9% [-8,0, +11,8] p=0,35 q=0,49 | +15,2% [-12,0, +42,4] p=0,14 q=0,22 | -4,9% [-8,1, -1,7] p=1,00 q=1,00 | -1,1% [-6,0, +3,7] p=0,67 q=0,92 |
| HAR+Lasso (ağırlıksız) | +1,4% [-2,4, +5,2] p=0,23 q=0,49 | +5,9% [-4,4, +16,2] p=0,14 q=0,22 | -0,9% [-2,2, +0,4] p=0,91 q=1,00 | -0,1% [-2,2, +1,9] p=0,55 q=0,92 |
| HAR+Lasso (kriz ağırlıklı, W=5) | -16,6% [-28,9, -4,3] p=1,00 q=1,00 | +7,2% [-22,7, +37,0] p=0,32 q=0,34 | -28,8% [-36,5, -21,0] p=1,00 q=1,00 | -28,9% [-43,0, -14,7] p=1,00 q=1,00 |
| HAR+ortak+DY (ağırlıksız) | +2,5% [-3,9, +8,8] p=0,22 q=0,49 | +8,4% [-9,2, +26,1] p=0,18 q=0,22 | -0,5% [-2,5, +1,4] p=0,71 q=1,00 | +0,2% [-5,7, +6,1] p=0,47 q=0,92 |
| HAR+ortak+DY (kriz ağırlıklı, W=5) | +2,0% [-9,0, +13,0] p=0,36 q=0,49 | +15,0% [-15,6, +45,7] p=0,17 q=0,22 | -4,6% [-8,1, -1,1] p=0,99 q=1,00 | -0,5% [-8,6, +7,6] p=0,55 q=0,92 |
| HAR+ortak+Lasso (ağırlıksız) | +3,2% [-3,7, +10,1] p=0,18 q=0,49 | +10,0% [-9,0, +28,9] p=0,16 q=0,22 | -0,3% [-2,3, +1,8] p=0,60 q=1,00 | +0,0% [-6,1, +6,2] p=0,50 q=0,92 |
| HAR+ortak+Lasso (kriz ağırlıklı, W=5) | -15,8% [-29,0, -2,7] p=0,99 q=1,00 | +7,0% [-25,7, +39,6] p=0,34 q=0,34 | -27,5% [-35,2, -19,8] p=1,00 q=1,00 | -27,5% [-40,8, -14,1] p=1,00 q=1,00 |
| HAR+ortak (ağırlıksız) | +3,4% [-3,3, +10,0] p=0,16 q=0,49 | +9,8% [-8,7, +28,3] p=0,15 q=0,22 | +0,1% [-1,9, +2,1] p=0,46 q=1,00 | +0,5% [-5,2, +6,2] p=0,43 q=0,92 |
| HAR+ortak (kriz ağırlıklı, W=5) | +2,9% [-8,3, +14,1] p=0,31 q=0,49 | +16,0% [-15,2, +47,1] p=0,16 q=0,22 | -3,8% [-7,4, -0,2] p=0,98 q=1,00 | -0,7% [-8,7, +7,3] p=0,57 q=0,92 |
| HAR (ağırlıksız) | – | – | – | – |
| HAR (kriz ağırlıklı, W=5) | +0,6% [-4,7, +5,9] p=0,41 q=0,51 | +9,2% [-4,9, +23,2] p=0,10 q=0,22 | -3,7% [-5,8, -1,7] p=1,00 q=1,00 | -0,5% [-4,0, +3,0] p=0,60 q=0,92 |
| PatchTST (ağırlıksız) | +5,1% [-3,4, +13,5] p=0,12 q=0,49 | +10,7% [-11,4, +32,8] p=0,18 q=0,22 | +2,2% [-1,2, +5,5] p=0,10 q=1,00 | -0,5% [-9,6, +8,7] p=0,54 q=0,92 |
| PatchTST (kriz ağırlıklı, W=5) | +0,3% [-13,4, +13,9] p=0,48 q=0,56 | +17,6% [-18,8, +54,0] p=0,17 q=0,22 | -8,6% [-14,2, -2,9] p=1,00 q=1,00 | -4,1% [-16,8, +8,5] p=0,74 q=0,92 |
| iTransformer (ağırlıksız) | +5,0% [-4,2, +14,2] p=0,15 q=0,49 | +13,3% [-10,8, +37,5] p=0,14 q=0,22 | +0,7% [-3,2, +4,7] p=0,36 q=1,00 | -4,0% [-17,8, +9,7] p=0,71 q=0,92 |
| iTransformer (kriz ağırlıklı, W=2) | +2,4% [-9,9, +14,6] p=0,35 q=0,49 | +14,2% [-18,9, +47,3] p=0,20 q=0,24 | -3,7% [-8,7, +1,4] p=0,92 q=1,00 | -12,2% [-31,3, +6,9] p=0,89 q=1,00 |


**MSE: iyileşme, ağırlıksız HAR+ortak'a göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+DY (ağırlıksız) | -0,2% [-1,2, +0,8] p=0,65 q=1,00 | -0,2% [-2,0, +1,5] p=0,61 q=0,83 | -0,2% [-1,2, +0,9] p=0,62 q=1,00 | +0,1% [-2,7, +2,9] p=0,48 q=1,00 |
| HAR+DY (kriz ağırlıklı, W=5) | -1,5% [-5,2, +2,2] p=0,78 q=1,00 | +6,0% [-3,8, +15,8] p=0,12 q=0,61 | -5,0% [-7,3, -2,7] p=1,00 q=1,00 | -1,6% [-5,8, +2,6] p=0,77 q=1,00 |
| HAR+Lasso (ağırlıksız) | -2,1% [-5,2, +1,1] p=0,90 q=1,00 | -4,3% [-13,5, +4,9] p=0,82 q=0,91 | -1,0% [-2,3, +0,3] p=0,94 q=1,00 | -0,6% [-5,0, +3,7] p=0,61 q=1,00 |
| HAR+Lasso (kriz ağırlıklı, W=5) | -20,7% [-27,8, -13,6] p=1,00 q=1,00 | -2,9% [-16,3, +10,6] p=0,66 q=0,83 | -28,9% [-36,3, -21,6] p=1,00 q=1,00 | -29,5% [-45,3, -13,7] p=1,00 q=1,00 |
| HAR+ortak+DY (ağırlıksız) | -0,9% [-1,5, -0,3] p=1,00 q=1,00 | -1,5% [-2,6, -0,4] p=0,99 q=0,99 | -0,7% [-1,3, +0,0] p=0,97 q=1,00 | -0,3% [-1,1, +0,5] p=0,75 q=1,00 |
| HAR+ortak+DY (kriz ağırlıklı, W=5) | -1,4% [-6,1, +3,2] p=0,72 q=1,00 | +5,8% [-7,8, +19,4] p=0,20 q=0,61 | -4,7% [-6,8, -2,7] p=1,00 q=1,00 | -1,0% [-4,9, +3,0] p=0,68 q=1,00 |
| HAR+ortak+Lasso (ağırlıksız) | -0,2% [-0,6, +0,2] p=0,81 q=1,00 | +0,2% [-0,6, +1,0] p=0,31 q=0,64 | -0,4% [-0,8, +0,0] p=0,96 q=1,00 | -0,5% [-1,5, +0,6] p=0,81 q=1,00 |
| HAR+ortak+Lasso (kriz ağırlıklı, W=5) | -19,9% [-27,7, -12,1] p=1,00 q=1,00 | -3,1% [-19,8, +13,5] p=0,64 q=0,83 | -27,6% [-34,9, -20,3] p=1,00 q=1,00 | -28,1% [-42,3, -13,8] p=1,00 q=1,00 |
| HAR+ortak (ağırlıksız) | – | – | – | – |
| HAR+ortak (kriz ağırlıklı, W=5) | -0,5% [-5,3, +4,3] p=0,58 q=1,00 | +6,8% [-7,3, +21,0] p=0,18 q=0,61 | -3,9% [-6,0, -1,8] p=1,00 q=1,00 | -1,2% [-5,0, +2,7] p=0,73 q=1,00 |
| HAR (ağırlıksız) | -3,5% [-10,4, +3,4] p=0,84 q=1,00 | -10,8% [-31,4, +9,7] p=0,85 q=0,91 | -0,1% [-2,1, +1,9] p=0,54 q=1,00 | -0,5% [-6,2, +5,3] p=0,57 q=1,00 |
| HAR (kriz ağırlıklı, W=5) | -2,9% [-5,4, -0,3] p=0,99 q=1,00 | -0,7% [-6,2, +4,8] p=0,60 q=0,83 | -3,9% [-6,2, -1,6] p=1,00 q=1,00 | -1,0% [-7,5, +5,5] p=0,61 q=1,00 |
| PatchTST (ağırlıksız) | +1,7% [-0,6, +4,1] p=0,08 q=1,00 | +1,0% [-3,8, +5,9] p=0,34 q=0,64 | +2,1% [+0,0, +4,1] p=0,02 q=0,36 | -0,9% [-6,2, +4,3] p=0,64 q=1,00 |
| PatchTST (kriz ağırlıklı, W=5) | -3,2% [-10,7, +4,3] p=0,80 q=1,00 | +8,7% [-11,4, +28,8] p=0,20 q=0,61 | -8,7% [-12,9, -4,5] p=1,00 q=1,00 | -4,7% [-13,3, +4,0] p=0,85 q=1,00 |
| iTransformer (ağırlıksız) | +1,7% [-1,5, +4,9] p=0,15 q=1,00 | +4,0% [-3,0, +10,9] p=0,14 q=0,61 | +0,6% [-2,2, +3,4] p=0,33 q=1,00 | -4,5% [-13,9, +4,8] p=0,83 q=1,00 |
| iTransformer (kriz ağırlıklı, W=2) | -1,1% [-7,4, +5,3] p=0,63 q=1,00 | +4,9% [-11,6, +21,3] p=0,28 q=0,64 | -3,8% [-7,9, +0,4] p=0,96 q=1,00 | -12,8% [-27,6, +2,1] p=0,95 q=1,00 |


**MSE: iyileşme, kendi ağırlıksız haline göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+DY (ağırlıksız) | – | – | – | – |
| HAR+DY (kriz ağırlıklı, W=5) | -1,3% [-5,4, +2,7] p=0,74 q=1,00 | +6,2% [-5,1, +17,6] p=0,15 q=0,28 | -4,8% [-6,6, -3,0] p=1,00 q=1,00 | -1,7% [-5,1, +1,7] p=0,83 q=1,00 |
| HAR+Lasso (ağırlıksız) | – | – | – | – |
| HAR+Lasso (kriz ağırlıklı, W=5) | -18,3% [-27,3, -9,2] p=1,00 q=1,00 | +1,4% [-19,6, +22,4] p=0,45 q=0,51 | -27,6% [-34,7, -20,6] p=1,00 q=1,00 | -28,7% [-42,7, -14,7] p=1,00 q=1,00 |
| HAR+ortak+DY (ağırlıksız) | – | – | – | – |
| HAR+ortak+DY (kriz ağırlıklı, W=5) | -0,5% [-5,4, +4,5] p=0,58 q=1,00 | +7,2% [-7,1, +21,6] p=0,17 q=0,28 | -4,1% [-6,2, -1,9] p=1,00 q=1,00 | -0,7% [-4,6, +3,3] p=0,63 q=1,00 |
| HAR+ortak+Lasso (ağırlıksız) | – | – | – | – |
| HAR+ortak+Lasso (kriz ağırlıklı, W=5) | -19,7% [-27,2, -12,1] p=1,00 q=1,00 | -3,3% [-19,4, +12,8] p=0,66 q=0,66 | -27,1% [-34,3, -20,0] p=1,00 q=1,00 | -27,5% [-41,8, -13,2] p=1,00 q=1,00 |
| HAR+ortak (ağırlıksız) | – | – | – | – |
| HAR+ortak (kriz ağırlıklı, W=5) | -0,5% [-5,3, +4,3] p=0,58 q=1,00 | +6,8% [-7,3, +21,0] p=0,18 q=0,28 | -3,9% [-6,0, -1,8] p=1,00 q=1,00 | -1,2% [-5,0, +2,7] p=0,73 q=1,00 |
| HAR (ağırlıksız) | – | – | – | – |
| HAR (kriz ağırlıklı, W=5) | +0,6% [-4,7, +5,9] p=0,41 q=1,00 | +9,2% [-4,9, +23,2] p=0,10 q=0,28 | -3,7% [-5,8, -1,7] p=1,00 q=1,00 | -0,5% [-4,0, +3,0] p=0,60 q=1,00 |
| PatchTST (ağırlıksız) | – | – | – | – |
| PatchTST (kriz ağırlıklı, W=5) | -5,0% [-11,0, +0,9] p=0,95 q=1,00 | +7,8% [-8,4, +24,0] p=0,18 q=0,28 | -11,0% [-14,5, -7,5] p=1,00 q=1,00 | -3,7% [-10,3, +2,9] p=0,86 q=1,00 |
| iTransformer (ağırlıksız) | – | – | – | – |
| iTransformer (kriz ağırlıklı, W=2) | -2,8% [-6,7, +1,1] p=0,92 q=1,00 | +1,0% [-10,0, +11,9] p=0,43 q=0,51 | -4,4% [-7,1, -1,8] p=1,00 q=1,00 | -7,9% [-13,8, -2,0] p=0,99 q=1,00 |


**QLIKE, ortalama hata (düşük iyi)**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+DY (ağırlıksız) | 0,3647 | 1,0283 | 0,2351 | 0,2167 |
| HAR+DY (kriz ağırlıklı, W=5) | 0,3499 | 0,8799 | 0,2464 | 0,2198 |
| HAR+Lasso (ağırlıksız) | 0,3831 | 1,1302 | 0,2372 | 0,2181 |
| HAR+Lasso (kriz ağırlıklı, W=5) | 0,4098 | 0,9694 | 0,3005 | 0,2833 |
| HAR+ortak+DY (ağırlıksız) | 0,3679 | 1,0421 | 0,2363 | 0,2169 |
| HAR+ortak+DY (kriz ağırlıklı, W=5) | 0,3475 | 0,8709 | 0,2454 | 0,2194 |
| HAR+ortak+Lasso (ağırlıksız) | 0,362 | 1,0088 | 0,2357 | 0,2188 |
| HAR+ortak+Lasso (kriz ağırlıklı, W=5) | 0,4056 | 0,9545 | 0,2984 | 0,2795 |
| HAR+ortak (ağırlıksız) | 0,3623 | 1,0155 | 0,2347 | 0,2175 |
| HAR+ortak (kriz ağırlıklı, W=5) | 0,3435 | 0,8549 | 0,2437 | 0,2215 |
| HAR (ağırlıksız) | 0,4061 | 1,2786 | 0,2357 | 0,2163 |
| HAR (kriz ağırlıklı, W=5) | 0,377 | 1,0482 | 0,2459 | 0,2207 |
| PatchTST (ağırlıksız) | 0,3501 | 0,9643 | 0,2302 | 0,2204 |
| PatchTST (kriz ağırlıklı, W=5) | 0,3402 | 0,774 | 0,2555 | 0,2317 |
| iTransformer (ağırlıksız) | 0,3438 | 0,9158 | 0,2321 | 0,2284 |
| iTransformer (kriz ağırlıklı, W=2) | 0,3468 | 0,8898 | 0,2408 | 0,2467 |


**QLIKE: iyileşme, ağırlıksız HAR'a göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+DY (ağırlıksız) | +10,2% [-9,3, +29,6] p=0,15 q=0,24 | +19,6% [-16,4, +55,6] p=0,15 q=0,20 | +0,3% [-1,6, +2,1] p=0,39 q=1,00 | -0,2% [-4,3, +3,9] p=0,54 q=1,00 |
| HAR+DY (kriz ağırlıklı, W=5) | +13,8% [-16,1, +43,8] p=0,18 q=0,24 | +31,2% [-23,8, +86,2] p=0,14 q=0,20 | -4,5% [-7,2, -1,8] p=1,00 q=1,00 | -1,6% [-7,7, +4,5] p=0,70 q=1,00 |
| HAR+Lasso (ağırlıksız) | +5,7% [-5,9, +17,2] p=0,17 q=0,24 | +11,6% [-9,7, +32,9] p=0,15 q=0,20 | -0,6% [-1,7, +0,5] p=0,87 q=1,00 | -0,9% [-3,3, +1,5] p=0,76 q=1,00 |
| HAR+Lasso (kriz ağırlıklı, W=5) | -0,9% [-32,8, +31,0] p=0,52 q=0,52 | +24,2% [-34,2, +82,6] p=0,21 q=0,22 | -27,5% [-34,0, -21,0] p=1,00 q=1,00 | -31,0% [-43,6, -18,3] p=1,00 q=1,00 |
| HAR+ortak+DY (ağırlıksız) | +9,4% [-10,2, +29,0] p=0,17 q=0,24 | +18,5% [-17,7, +54,7] p=0,16 q=0,20 | -0,2% [-2,1, +1,6] p=0,60 q=1,00 | -0,3% [-6,8, +6,2] p=0,53 q=1,00 |
| HAR+ortak+DY (kriz ağırlıklı, W=5) | +14,4% [-18,1, +47,0] p=0,19 q=0,24 | +31,9% [-28,1, +91,9] p=0,15 q=0,20 | -4,1% [-7,0, -1,2] p=1,00 q=1,00 | -1,5% [-10,8, +7,9] p=0,62 q=1,00 |
| HAR+ortak+Lasso (ağırlıksız) | +10,9% [-10,6, +32,3] p=0,16 q=0,24 | +21,1% [-18,3, +60,5] p=0,15 q=0,20 | +0,0% [-1,8, +1,8] p=0,50 q=1,00 | -1,2% [-8,2, +5,8] p=0,63 q=1,00 |
| HAR+ortak+Lasso (kriz ağırlıklı, W=5) | +0,1% [-34,2, +34,5] p=0,50 q=0,52 | +25,3% [-37,6, +88,3] p=0,22 q=0,22 | -26,6% [-33,6, -19,6] p=1,00 q=1,00 | -29,2% [-42,8, -15,7] p=1,00 q=1,00 |
| HAR+ortak (ağırlıksız) | +10,8% [-10,1, +31,6] p=0,16 q=0,24 | +20,6% [-17,9, +59,0] p=0,15 q=0,20 | +0,4% [-1,4, +2,2] p=0,32 q=1,00 | -0,6% [-7,0, +5,9] p=0,57 q=1,00 |
| HAR+ortak (kriz ağırlıklı, W=5) | +15,4% [-17,9, +48,7] p=0,18 q=0,24 | +33,1% [-28,2, +94,5] p=0,15 q=0,20 | -3,4% [-6,3, -0,4] p=0,99 q=1,00 | -2,4% [-11,4, +6,6] p=0,70 q=1,00 |
| HAR (ağırlıksız) | – | – | – | – |
| HAR (kriz ağırlıklı, W=5) | +7,2% [-9,3, +23,6] p=0,20 q=0,24 | +18,0% [-11,8, +47,8] p=0,12 q=0,20 | -4,3% [-6,2, -2,5] p=1,00 q=1,00 | -2,1% [-5,7, +1,6] p=0,86 q=1,00 |
| PatchTST (ağırlıksız) | +13,8% [-12,2, +39,8] p=0,15 q=0,24 | +24,6% [-23,0, +72,1] p=0,16 q=0,20 | +2,3% [-0,8, +5,4] p=0,07 q=1,00 | -1,9% [-12,5, +8,7] p=0,64 q=1,00 |
| PatchTST (kriz ağırlıklı, W=5) | +16,2% [-23,0, +55,5] p=0,21 q=0,24 | +39,5% [-32,0, +110,9] p=0,14 q=0,20 | -8,4% [-13,1, -3,7] p=1,00 q=1,00 | -7,1% [-20,6, +6,4] p=0,85 q=1,00 |
| iTransformer (ağırlıksız) | +15,3% [-12,5, +43,2] p=0,14 q=0,24 | +28,4% [-22,4, +79,1] p=0,14 q=0,20 | +1,5% [-1,9, +5,0] p=0,19 q=1,00 | -5,6% [-20,9, +9,7] p=0,76 q=1,00 |
| iTransformer (kriz ağırlıklı, W=2) | +14,6% [-19,5, +48,7] p=0,20 q=0,24 | +30,4% [-32,7, +93,5] p=0,18 q=0,20 | -2,1% [-7,0, +2,7] p=0,80 q=1,00 | -14,1% [-35,5, +7,4] p=0,90 q=1,00 |


**QLIKE: iyileşme, ağırlıksız HAR+ortak'a göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+DY (ağırlıksız) | -0,7% [-2,4, +1,1] p=0,77 q=0,98 | -1,3% [-4,4, +1,9] p=0,78 q=0,91 | -0,1% [-1,4, +1,1] p=0,59 q=1,00 | +0,4% [-3,0, +3,7] p=0,41 q=1,00 |
| HAR+DY (kriz ağırlıklı, W=5) | +3,4% [-7,0, +13,8] p=0,26 q=0,62 | +13,3% [-7,7, +34,4] p=0,11 q=0,41 | -5,0% [-7,2, -2,8] p=1,00 q=1,00 | -1,0% [-5,3, +3,2] p=0,68 q=1,00 |
| HAR+Lasso (ağırlıksız) | -5,7% [-16,2, +4,7] p=0,86 q=0,98 | -11,3% [-33,0, +10,3] p=0,84 q=0,91 | -1,0% [-2,3, +0,2] p=0,94 q=1,00 | -0,3% [-5,0, +4,4] p=0,55 q=1,00 |
| HAR+Lasso (kriz ağırlıklı, W=5) | -13,1% [-26,1, -0,1] p=0,98 q=0,98 | +4,5% [-21,0, +30,1] p=0,36 q=0,55 | -28,0% [-34,5, -21,5] p=1,00 q=1,00 | -30,2% [-43,2, -17,3] p=1,00 q=1,00 |
| HAR+ortak+DY (ağırlıksız) | -1,6% [-3,1, +0,0] p=0,97 q=0,98 | -2,6% [-5,7, +0,4] p=0,95 q=0,95 | -0,7% [-1,4, +0,1] p=0,96 q=1,00 | +0,3% [-0,5, +1,1] p=0,23 q=1,00 |
| HAR+ortak+DY (kriz ağırlıklı, W=5) | +4,1% [-9,1, +17,2] p=0,27 q=0,62 | +14,2% [-13,0, +41,4] p=0,16 q=0,41 | -4,5% [-6,3, -2,7] p=1,00 q=1,00 | -0,9% [-5,8, +4,0] p=0,63 q=1,00 |
| HAR+ortak+Lasso (ağırlıksız) | +0,1% [-0,7, +0,9] p=0,42 q=0,79 | +0,7% [-0,8, +2,1] p=0,19 q=0,41 | -0,4% [-0,8, +0,0] p=0,97 q=1,00 | -0,6% [-1,8, +0,6] p=0,83 q=1,00 |
| HAR+ortak+Lasso (kriz ağırlıklı, W=5) | -11,9% [-27,7, +3,8] p=0,93 q=0,98 | +6,0% [-25,3, +37,3] p=0,35 q=0,55 | -27,1% [-34,1, -20,2] p=1,00 q=1,00 | -28,5% [-41,2, -15,8] p=1,00 q=1,00 |
| HAR+ortak (ağırlıksız) | – | – | – | – |
| HAR+ortak (kriz ağırlıklı, W=5) | +5,2% [-8,8, +19,1] p=0,23 q=0,62 | +15,8% [-13,1, +44,7] p=0,15 q=0,41 | -3,8% [-5,6, -2,0] p=1,00 q=1,00 | -1,8% [-6,1, +2,5] p=0,79 q=1,00 |
| HAR (ağırlıksız) | -12,1% [-35,5, +11,3] p=0,84 q=0,98 | -25,9% [-74,3, +22,5] p=0,85 q=0,91 | -0,4% [-2,2, +1,4] p=0,68 q=1,00 | +0,6% [-5,8, +7,0] p=0,43 q=1,00 |
| HAR (kriz ağırlıklı, W=5) | -4,1% [-9,7, +1,5] p=0,92 q=0,98 | -3,2% [-14,8, +8,3] p=0,71 q=0,91 | -4,8% [-7,0, -2,5] p=1,00 q=1,00 | -1,5% [-8,0, +5,1] p=0,67 q=1,00 |
| PatchTST (ağırlıksız) | +3,4% [-2,7, +9,4] p=0,14 q=0,62 | +5,0% [-6,8, +16,9] p=0,21 q=0,41 | +1,9% [-0,3, +4,2] p=0,05 q=0,69 | -1,3% [-7,7, +5,1] p=0,66 q=1,00 |
| PatchTST (kriz ağırlıklı, W=5) | +6,1% [-14,7, +26,9] p=0,28 q=0,62 | +23,8% [-18,0, +65,6] p=0,14 q=0,41 | -8,8% [-12,6, -5,1] p=1,00 q=1,00 | -6,5% [-15,9, +2,9] p=0,91 q=1,00 |
| iTransformer (ağırlıksız) | +5,1% [-3,0, +13,2] p=0,11 q=0,62 | +9,8% [-6,0, +25,6] p=0,12 q=0,41 | +1,1% [-1,5, +3,8] p=0,20 q=1,00 | -5,0% [-15,8, +5,7] p=0,82 q=1,00 |
| iTransformer (kriz ağırlıklı, W=2) | +4,3% [-10,9, +19,4] p=0,29 q=0,62 | +12,4% [-18,8, +43,6] p=0,22 q=0,41 | -2,6% [-6,9, +1,8] p=0,88 q=1,00 | -13,4% [-30,4, +3,6] p=0,93 q=1,00 |


**QLIKE: iyileşme, kendi ağırlıksız haline göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+DY (ağırlıksız) | – | – | – | – |
| HAR+DY (kriz ağırlıklı, W=5) | +4,1% [-7,8, +15,9] p=0,25 q=0,50 | +14,4% [-9,4, +38,2] p=0,12 q=0,23 | -4,8% [-6,4, -3,2] p=1,00 q=1,00 | -1,4% [-5,3, +2,5] p=0,76 q=1,00 |
| HAR+Lasso (ağırlıksız) | – | – | – | – |
| HAR+Lasso (kriz ağırlıklı, W=5) | -7,0% [-28,7, +14,8] p=0,73 q=0,84 | +14,2% [-27,8, +56,3] p=0,26 q=0,34 | -26,7% [-32,8, -20,5] p=1,00 q=1,00 | -29,9% [-41,8, -17,9] p=1,00 q=1,00 |
| HAR+ortak+DY (ağırlıksız) | – | – | – | – |
| HAR+ortak+DY (kriz ağırlıklı, W=5) | +5,5% [-8,9, +20,0] p=0,23 q=0,50 | +16,4% [-12,9, +45,8] p=0,14 q=0,23 | -3,8% [-5,8, -1,9] p=1,00 q=1,00 | -1,2% [-5,7, +3,4] p=0,69 q=1,00 |
| HAR+ortak+Lasso (ağırlıksız) | – | – | – | – |
| HAR+ortak+Lasso (kriz ağırlıklı, W=5) | -12,0% [-27,1, +3,0] p=0,94 q=0,94 | +5,4% [-24,9, +35,6] p=0,36 q=0,38 | -26,6% [-33,4, -19,8] p=1,00 q=1,00 | -27,7% [-40,3, -15,2] p=1,00 q=1,00 |
| HAR+ortak (ağırlıksız) | – | – | – | – |
| HAR+ortak (kriz ağırlıklı, W=5) | +5,2% [-8,8, +19,1] p=0,23 q=0,50 | +15,8% [-13,1, +44,7] p=0,15 q=0,23 | -3,8% [-5,6, -2,0] p=1,00 q=1,00 | -1,8% [-6,1, +2,5] p=0,79 q=1,00 |
| HAR (ağırlıksız) | – | – | – | – |
| HAR (kriz ağırlıklı, W=5) | +7,2% [-9,3, +23,6] p=0,20 q=0,50 | +18,0% [-11,8, +47,8] p=0,12 q=0,23 | -4,3% [-6,2, -2,5] p=1,00 q=1,00 | -2,1% [-5,7, +1,6] p=0,86 q=1,00 |
| PatchTST (ağırlıksız) | – | – | – | – |
| PatchTST (kriz ağırlıklı, W=5) | +2,8% [-12,8, +18,5] p=0,36 q=0,58 | +19,7% [-12,3, +51,7] p=0,12 q=0,23 | -11,0% [-13,8, -8,1] p=1,00 q=1,00 | -5,1% [-11,7, +1,4] p=0,93 q=1,00 |
| iTransformer (ağırlıksız) | – | – | – | – |
| iTransformer (kriz ağırlıklı, W=2) | -0,9% [-9,3, +7,5] p=0,58 q=0,77 | +2,8% [-15,7, +21,4] p=0,38 q=0,38 | -3,7% [-6,7, -0,7] p=0,99 q=1,00 | -8,0% [-15,3, -0,7] p=0,98 q=1,00 |


### ana · girdi=ham · 2haftalik (h=1) · HAR gecikmesi 1/4/52 (2 haftalıkta eşdeğer dönem sayıları) · ayrım 2012


**MSE, ortalama hata (düşük iyi)**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+DY (ağırlıksız) | 0,5556 | 1,066 | 0,456 | 0,4298 |
| HAR+DY (kriz ağırlıklı, W=2) | 0,5551 | 1,0303 | 0,4623 | 0,4316 |
| HAR+Lasso (ağırlıksız) | 0,5735 | 1,1154 | 0,4677 | 0,4467 |
| HAR+Lasso (kriz ağırlıklı, W=2) | 0,5972 | 1,0844 | 0,502 | 0,4754 |
| HAR+ortak+DY (ağırlıksız) | 0,5633 | 1,0977 | 0,459 | 0,434 |
| HAR+ortak+DY (kriz ağırlıklı, W=2) | 0,5613 | 1,0616 | 0,4636 | 0,4333 |
| HAR+ortak+Lasso (ağırlıksız) | 0,5586 | 1,0827 | 0,4562 | 0,4354 |
| HAR+ortak+Lasso (kriz ağırlıklı, W=2) | 0,5595 | 1,0511 | 0,4635 | 0,4371 |
| HAR+ortak (ağırlıksız) | 0,5573 | 1,0832 | 0,4546 | 0,4334 |
| HAR+ortak (kriz ağırlıklı, W=2) | 0,5573 | 1,0513 | 0,4608 | 0,4351 |
| HAR (ağırlıksız) | 0,5819 | 1,1846 | 0,4642 | 0,445 |
| HAR (kriz ağırlıklı, W=2) | 0,5791 | 1,1331 | 0,471 | 0,4479 |
| PatchTST (ağırlıksız) | 0,5598 | 1,1126 | 0,4519 | 0,4336 |
| PatchTST (kriz ağırlıklı, W=2) | 0,5606 | 1,0505 | 0,465 | 0,428 |
| iTransformer (ağırlıksız) | 0,5598 | 1,0656 | 0,4611 | 0,4532 |
| iTransformer (kriz ağırlıklı, W=2) | 0,5662 | 1,0695 | 0,468 | 0,4442 |


**MSE: iyileşme, ağırlıksız HAR'a göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+DY (ağırlıksız) | +4,5% [-1,1, +10,1] p=0,06 q=0,22 | +10,0% [-5,5, +25,5] p=0,11 q=0,19 | +1,8% [-0,5, +4,0] p=0,06 q=0,30 | +3,4% [-1,2, +8,0] p=0,08 q=0,43 |
| HAR+DY (kriz ağırlıklı, W=2) | +4,6% [-2,6, +11,9] p=0,11 q=0,22 | +13,0% [-7,0, +33,1] p=0,11 q=0,19 | +0,4% [-2,5, +3,3] p=0,39 q=0,69 | +3,0% [-2,1, +8,1] p=0,13 q=0,43 |
| HAR+Lasso (ağırlıksız) | +1,4% [-2,2, +5,1] p=0,22 q=0,27 | +5,8% [-3,7, +15,4] p=0,12 q=0,19 | -0,8% [-2,4, +0,9] p=0,82 q=0,94 | -0,4% [-2,1, +1,4] p=0,66 q=0,77 |
| HAR+Lasso (kriz ağırlıklı, W=2) | -2,6% [-9,8, +4,6] p=0,76 q=0,76 | +8,5% [-9,6, +26,5] p=0,18 q=0,19 | -8,1% [-12,3, -4,0] p=1,00 q=1,00 | -6,8% [-11,1, -2,6] p=1,00 q=1,00 |
| HAR+ortak+DY (ağırlıksız) | +3,2% [-2,4, +8,8] p=0,13 q=0,22 | +7,3% [-8,3, +23,0] p=0,18 q=0,19 | +1,1% [-1,4, +3,6] p=0,19 q=0,57 | +2,5% [-4,4, +9,3] p=0,24 q=0,43 |
| HAR+ortak+DY (kriz ağırlıklı, W=2) | +3,5% [-3,5, +10,6] p=0,16 q=0,22 | +10,4% [-9,6, +30,4] p=0,16 q=0,19 | +0,1% [-2,8, +3,1] p=0,46 q=0,69 | +2,6% [-4,1, +9,3] p=0,23 q=0,43 |
| HAR+ortak+Lasso (ağırlıksız) | +4,0% [-1,8, +9,8] p=0,09 q=0,22 | +8,6% [-7,7, +24,9] p=0,15 q=0,19 | +1,7% [-0,7, +4,1] p=0,08 q=0,30 | +2,2% [-4,3, +8,6] p=0,26 q=0,43 |
| HAR+ortak+Lasso (kriz ağırlıklı, W=2) | +3,9% [-3,5, +11,2] p=0,15 q=0,22 | +11,3% [-9,2, +31,8] p=0,14 q=0,19 | +0,2% [-2,9, +3,2] p=0,46 q=0,69 | +1,8% [-4,8, +8,4] p=0,30 q=0,45 |
| HAR+ortak (ağırlıksız) | +4,2% [-1,5, +10,0] p=0,08 q=0,22 | +8,6% [-7,7, +24,8] p=0,15 q=0,19 | +2,1% [-0,4, +4,5] p=0,05 q=0,30 | +2,6% [-3,6, +8,8] p=0,21 q=0,43 |
| HAR+ortak (kriz ağırlıklı, W=2) | +4,2% [-3,0, +11,5] p=0,13 q=0,22 | +11,3% [-9,2, +31,7] p=0,14 q=0,19 | +0,7% [-2,3, +3,8] p=0,32 q=0,69 | +2,2% [-4,2, +8,6] p=0,25 q=0,43 |
| HAR (ağırlıksız) | – | – | – | – |
| HAR (kriz ağırlıklı, W=2) | +0,5% [-1,8, +2,8] p=0,34 q=0,37 | +4,3% [-1,1, +9,8] p=0,06 q=0,19 | -1,5% [-2,8, -0,1] p=0,98 q=1,00 | -0,7% [-2,5, +1,2] p=0,76 q=0,81 |
| PatchTST (ağırlıksız) | +3,8% [-1,3, +8,9] p=0,07 q=0,22 | +6,1% [-7,5, +19,6] p=0,19 q=0,19 | +2,7% [-0,9, +6,2] p=0,07 q=0,30 | +2,5% [-4,9, +10,0] p=0,25 q=0,43 |
| PatchTST (kriz ağırlıklı, W=2) | +3,7% [-3,5, +10,8] p=0,16 q=0,22 | +11,3% [-8,3, +31,0] p=0,13 q=0,19 | -0,2% [-4,5, +4,2] p=0,53 q=0,72 | +3,8% [-2,6, +10,2] p=0,12 q=0,43 |
| iTransformer (ağırlıksız) | +3,8% [-2,3, +9,8] p=0,11 q=0,22 | +10,0% [-5,1, +25,2] p=0,10 q=0,19 | +0,7% [-3,9, +5,3] p=0,39 q=0,69 | -1,9% [-12,1, +8,4] p=0,64 q=0,77 |
| iTransformer (kriz ağırlıklı, W=2) | +2,7% [-4,5, +9,9] p=0,23 q=0,27 | +9,7% [-8,8, +28,2] p=0,16 q=0,19 | -0,8% [-5,9, +4,3] p=0,62 q=0,78 | +0,2% [-10,7, +11,0] p=0,49 q=0,67 |


**MSE: iyileşme, ağırlıksız HAR+ortak'a göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+DY (ağırlıksız) | +0,3% [-0,8, +1,4] p=0,30 q=1,00 | +1,6% [+0,2, +3,0] p=0,02 q=0,17 | -0,3% [-1,6, +1,0] p=0,68 q=1,00 | +0,8% [-1,8, +3,4] p=0,27 q=0,94 |
| HAR+DY (kriz ağırlıklı, W=2) | +0,4% [-1,8, +2,6] p=0,36 q=1,00 | +4,9% [+0,3, +9,5] p=0,02 q=0,17 | -1,7% [-3,4, +0,0] p=0,97 q=1,00 | +0,4% [-3,1, +3,9] p=0,41 q=0,94 |
| HAR+Lasso (ağırlıksız) | -2,9% [-5,5, -0,3] p=0,99 q=1,00 | -3,0% [-10,4, +4,4] p=0,78 q=0,92 | -2,9% [-4,8, -1,0] p=1,00 q=1,00 | -3,1% [-8,2, +2,1] p=0,88 q=0,94 |
| HAR+Lasso (kriz ağırlıklı, W=2) | -7,2% [-10,1, -4,2] p=1,00 q=1,00 | -0,1% [-3,0, +2,8] p=0,53 q=0,79 | -10,4% [-14,2, -6,6] p=1,00 q=1,00 | -9,7% [-17,9, -1,5] p=0,99 q=0,99 |
| HAR+ortak+DY (ağırlıksız) | -1,1% [-1,7, -0,4] p=1,00 q=1,00 | -1,3% [-2,3, -0,4] p=0,99 q=0,99 | -1,0% [-1,7, -0,2] p=0,99 q=1,00 | -0,1% [-1,8, +1,5] p=0,57 q=0,94 |
| HAR+ortak+DY (kriz ağırlıklı, W=2) | -0,7% [-2,3, +0,9] p=0,81 q=1,00 | +2,0% [-2,3, +6,3] p=0,18 q=0,46 | -2,0% [-3,1, -0,9] p=1,00 q=1,00 | +0,0% [-1,8, +1,8] p=0,49 q=0,94 |
| HAR+ortak+Lasso (ağırlıksız) | -0,2% [-0,5, +0,0] p=0,95 q=1,00 | +0,1% [-0,3, +0,4] p=0,39 q=0,65 | -0,4% [-0,7, -0,0] p=0,98 q=1,00 | -0,5% [-1,4, +0,5] p=0,83 q=0,94 |
| HAR+ortak+Lasso (kriz ağırlıklı, W=2) | -0,4% [-2,3, +1,5] p=0,66 q=1,00 | +3,0% [-1,8, +7,8] p=0,12 q=0,44 | -2,0% [-3,3, -0,7] p=1,00 q=1,00 | -0,9% [-2,8, +1,1] p=0,80 q=0,94 |
| HAR+ortak (ağırlıksız) | – | – | – | – |
| HAR+ortak (kriz ağırlıklı, W=2) | -0,0% [-1,8, +1,8] p=0,50 q=1,00 | +2,9% [-1,8, +7,7] p=0,12 q=0,44 | -1,4% [-2,5, -0,3] p=0,99 q=1,00 | -0,4% [-2,1, +1,3] p=0,67 q=0,94 |
| HAR (ağırlıksız) | -4,4% [-10,4, +1,6] p=0,92 q=1,00 | -9,4% [-27,1, +8,4] p=0,85 q=0,92 | -2,1% [-4,6, +0,4] p=0,95 q=1,00 | -2,7% [-9,0, +3,7] p=0,79 q=0,94 |
| HAR (kriz ağırlıklı, W=2) | -3,9% [-8,1, +0,2] p=0,97 q=1,00 | -4,6% [-16,6, +7,4] p=0,77 q=0,92 | -3,6% [-6,2, -1,1] p=1,00 q=1,00 | -3,4% [-10,5, +3,8] p=0,82 q=0,94 |
| PatchTST (ağırlıksız) | -0,5% [-2,5, +1,6] p=0,67 q=1,00 | -2,7% [-7,6, +2,2] p=0,86 q=0,92 | +0,6% [-1,1, +2,3] p=0,26 q=1,00 | -0,1% [-3,5, +3,4] p=0,51 q=0,94 |
| PatchTST (kriz ağırlıklı, W=2) | -0,6% [-3,2, +2,0] p=0,68 q=1,00 | +3,0% [-2,8, +8,8] p=0,16 q=0,46 | -2,3% [-4,9, +0,4] p=0,95 q=1,00 | +1,2% [-2,0, +4,5] p=0,23 q=0,94 |
| iTransformer (ağırlıksız) | -0,5% [-2,9, +2,0] p=0,64 q=1,00 | +1,6% [-3,5, +6,7] p=0,27 q=0,57 | -1,4% [-4,5, +1,6] p=0,82 q=1,00 | -4,6% [-12,6, +3,4] p=0,87 q=0,94 |
| iTransformer (kriz ağırlıklı, W=2) | -1,6% [-4,5, +1,3] p=0,86 q=1,00 | +1,3% [-3,9, +6,5] p=0,32 q=0,60 | -3,0% [-6,4, +0,5] p=0,95 q=1,00 | -2,5% [-10,5, +5,5] p=0,73 q=0,94 |


**MSE: iyileşme, kendi ağırlıksız haline göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+DY (ağırlıksız) | – | – | – | – |
| HAR+DY (kriz ağırlıklı, W=2) | +0,1% [-1,8, +2,0] p=0,46 q=0,76 | +3,3% [-1,8, +8,5] p=0,11 q=0,16 | -1,4% [-2,5, -0,3] p=0,99 q=1,00 | -0,4% [-2,1, +1,2] p=0,69 q=0,86 |
| HAR+Lasso (ağırlıksız) | – | – | – | – |
| HAR+Lasso (kriz ağırlıklı, W=2) | -4,1% [-7,9, -0,4] p=0,98 q=0,98 | +2,8% [-6,3, +11,9] p=0,28 q=0,32 | -7,3% [-10,0, -4,7] p=1,00 q=1,00 | -6,4% [-10,3, -2,6] p=1,00 q=1,00 |
| HAR+ortak+DY (ağırlıksız) | – | – | – | – |
| HAR+ortak+DY (kriz ağırlıklı, W=2) | +0,4% [-1,5, +2,2] p=0,35 q=0,76 | +3,3% [-1,5, +8,1] p=0,09 q=0,16 | -1,0% [-2,1, +0,1] p=0,96 q=1,00 | +0,2% [-1,6, +1,9] p=0,43 q=0,86 |
| HAR+ortak+Lasso (ağırlıksız) | – | – | – | – |
| HAR+ortak+Lasso (kriz ağırlıklı, W=2) | -0,2% [-2,0, +1,6] p=0,57 q=0,76 | +2,9% [-1,8, +7,7] p=0,12 q=0,16 | -1,6% [-2,7, -0,5] p=1,00 q=1,00 | -0,4% [-2,3, +1,5] p=0,65 q=0,86 |
| HAR+ortak (ağırlıksız) | – | – | – | – |
| HAR+ortak (kriz ağırlıklı, W=2) | -0,0% [-1,8, +1,8] p=0,50 q=0,76 | +2,9% [-1,8, +7,7] p=0,12 q=0,16 | -1,4% [-2,5, -0,3] p=0,99 q=1,00 | -0,4% [-2,1, +1,3] p=0,67 q=0,86 |
| HAR (ağırlıksız) | – | – | – | – |
| HAR (kriz ağırlıklı, W=2) | +0,5% [-1,8, +2,8] p=0,34 q=0,76 | +4,3% [-1,1, +9,8] p=0,06 q=0,16 | -1,5% [-2,8, -0,1] p=0,98 q=1,00 | -0,7% [-2,5, +1,2] p=0,76 q=0,86 |
| PatchTST (ağırlıksız) | – | – | – | – |
| PatchTST (kriz ağırlıklı, W=2) | -0,1% [-3,1, +2,8] p=0,54 q=0,76 | +5,6% [-1,3, +12,5] p=0,06 q=0,16 | -2,9% [-5,3, -0,5] p=0,99 q=1,00 | +1,3% [-2,5, +5,1] p=0,25 q=0,86 |
| iTransformer (ağırlıksız) | – | – | – | – |
| iTransformer (kriz ağırlıklı, W=2) | -1,1% [-2,9, +0,7] p=0,89 q=0,98 | -0,4% [-5,4, +4,7] p=0,56 q=0,56 | -1,5% [-2,9, -0,1] p=0,98 q=1,00 | +2,0% [+0,0, +4,0] p=0,03 q=0,23 |


**QLIKE, ortalama hata (düşük iyi)**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+DY (ağırlıksız) | 0,3467 | 0,9366 | 0,2315 | 0,2168 |
| HAR+DY (kriz ağırlıklı, W=2) | 0,3389 | 0,8717 | 0,2348 | 0,2189 |
| HAR+Lasso (ağırlıksız) | 0,3657 | 1,0224 | 0,2374 | 0,2257 |
| HAR+Lasso (kriz ağırlıklı, W=2) | 0,3655 | 0,9417 | 0,253 | 0,2405 |
| HAR+ortak+DY (ağırlıksız) | 0,354 | 0,9791 | 0,2319 | 0,2164 |
| HAR+ortak+DY (kriz ağırlıklı, W=2) | 0,3455 | 0,9148 | 0,2343 | 0,2172 |
| HAR+ortak+Lasso (ağırlıksız) | 0,3492 | 0,955 | 0,231 | 0,2191 |
| HAR+ortak+Lasso (kriz ağırlıklı, W=2) | 0,3425 | 0,8948 | 0,2347 | 0,221 |
| HAR+ortak (ağırlıksız) | 0,3488 | 0,9565 | 0,2302 | 0,2181 |
| HAR+ortak (kriz ağırlıklı, W=2) | 0,342 | 0,8972 | 0,2336 | 0,22 |
| HAR (ağırlıksız) | 0,3846 | 1,1433 | 0,2365 | 0,2239 |
| HAR (kriz ağırlıklı, W=2) | 0,3738 | 1,0553 | 0,2407 | 0,2271 |
| PatchTST (ağırlıksız) | 0,3579 | 1,0236 | 0,2279 | 0,2178 |
| PatchTST (kriz ağırlıklı, W=2) | 0,3463 | 0,9152 | 0,2352 | 0,2171 |
| iTransformer (ağırlıksız) | 0,3466 | 0,938 | 0,2311 | 0,2267 |
| iTransformer (kriz ağırlıklı, W=2) | 0,3489 | 0,9398 | 0,2335 | 0,2213 |


**QLIKE: iyileşme, ağırlıksız HAR'a göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+DY (ağırlıksız) | +9,9% [-6,3, +26,1] p=0,12 q=0,20 | +18,1% [-13,9, +50,0] p=0,14 q=0,20 | +2,1% [-0,1, +4,4] p=0,03 q=0,13 | +3,2% [-1,6, +8,0] p=0,10 q=0,49 |
| HAR+DY (kriz ağırlıklı, W=2) | +11,9% [-9,1, +32,9] p=0,13 q=0,20 | +23,8% [-17,4, +64,9] p=0,13 q=0,20 | +0,7% [-1,9, +3,3] p=0,30 q=0,41 | +2,2% [-3,0, +7,4] p=0,20 q=0,49 |
| HAR+Lasso (ağırlıksız) | +4,9% [-5,2, +15,0] p=0,17 q=0,20 | +10,6% [-9,3, +30,4] p=0,15 q=0,20 | -0,4% [-1,7, +0,9] p=0,72 q=0,83 | -0,8% [-2,7, +1,1] p=0,79 q=0,92 |
| HAR+Lasso (kriz ağırlıklı, W=2) | +5,0% [-14,0, +24,0] p=0,30 q=0,30 | +17,6% [-19,5, +54,7] p=0,18 q=0,20 | -7,0% [-10,1, -3,9] p=1,00 q=1,00 | -7,4% [-10,6, -4,3] p=1,00 q=1,00 |
| HAR+ortak+DY (ağırlıksız) | +8,0% [-7,5, +23,4] p=0,16 q=0,20 | +14,4% [-16,6, +45,3] p=0,19 q=0,20 | +1,9% [-0,5, +4,4] p=0,06 q=0,18 | +3,4% [-3,6, +10,3] p=0,17 q=0,49 |
| HAR+ortak+DY (kriz ağırlıklı, W=2) | +10,2% [-9,8, +30,2] p=0,16 q=0,20 | +20,0% [-19,8, +59,8] p=0,17 q=0,20 | +0,9% [-1,6, +3,5] p=0,24 q=0,41 | +3,0% [-3,9, +9,9] p=0,20 q=0,49 |
| HAR+ortak+Lasso (ağırlıksız) | +9,2% [-7,4, +25,8] p=0,14 q=0,20 | +16,5% [-16,6, +49,5] p=0,17 q=0,20 | +2,3% [+0,1, +4,6] p=0,02 q=0,11 | +2,1% [-4,3, +8,6] p=0,26 q=0,49 |
| HAR+ortak+Lasso (kriz ağırlıklı, W=2) | +10,9% [-10,1, +32,0] p=0,16 q=0,20 | +21,7% [-20,0, +63,4] p=0,16 q=0,20 | +0,8% [-1,8, +3,3] p=0,28 q=0,41 | +1,3% [-5,1, +7,7] p=0,34 q=0,52 |
| HAR+ortak (ağırlıksız) | +9,3% [-7,1, +25,8] p=0,13 q=0,20 | +16,3% [-16,5, +49,1] p=0,17 q=0,20 | +2,7% [+0,3, +5,0] p=0,01 q=0,11 | +2,6% [-3,7, +8,9] p=0,21 q=0,49 |
| HAR+ortak (kriz ağırlıklı, W=2) | +11,1% [-9,8, +31,9] p=0,15 q=0,20 | +21,5% [-19,8, +62,9] p=0,16 q=0,20 | +1,2% [-1,4, +3,9] p=0,18 q=0,39 | +1,8% [-4,7, +8,3] p=0,30 q=0,50 |
| HAR (ağırlıksız) | – | – | – | – |
| HAR (kriz ağırlıklı, W=2) | +2,8% [-3,4, +9,0] p=0,19 q=0,20 | +7,7% [-4,0, +19,4] p=0,10 q=0,20 | -1,8% [-2,9, -0,6] p=1,00 q=1,00 | -1,4% [-3,0, +0,2] p=0,95 q=1,00 |
| PatchTST (ağırlıksız) | +7,0% [-6,0, +19,9] p=0,15 q=0,20 | +10,5% [-15,5, +36,4] p=0,22 q=0,22 | +3,6% [+0,1, +7,2] p=0,02 q=0,11 | +2,7% [-5,1, +10,6] p=0,25 q=0,49 |
| PatchTST (kriz ağırlıklı, W=2) | +10,0% [-9,1, +29,1] p=0,15 q=0,20 | +19,9% [-18,0, +57,9] p=0,16 q=0,20 | +0,6% [-3,4, +4,5] p=0,39 q=0,49 | +3,0% [-3,1, +9,2] p=0,17 q=0,49 |
| iTransformer (ağırlıksız) | +9,9% [-6,0, +25,8] p=0,11 q=0,20 | +18,0% [-13,1, +49,0] p=0,13 q=0,20 | +2,3% [-1,8, +6,4] p=0,14 q=0,35 | -1,2% [-11,0, +8,6] p=0,60 q=0,74 |
| iTransformer (kriz ağırlıklı, W=2) | +9,3% [-9,2, +27,8] p=0,16 q=0,20 | +17,8% [-19,0, +54,6] p=0,18 q=0,20 | +1,3% [-3,1, +5,6] p=0,29 q=0,41 | +1,1% [-8,6, +10,9] p=0,41 q=0,56 |


**QLIKE: iyileşme, ağırlıksız HAR+ortak'a göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+DY (ağırlıksız) | +0,6% [-0,8, +2,0] p=0,20 q=0,80 | +2,1% [-0,4, +4,5] p=0,05 q=0,40 | -0,6% [-1,9, +0,8] p=0,80 q=1,00 | +0,6% [-1,7, +2,9] p=0,30 q=0,97 |
| HAR+DY (kriz ağırlıklı, W=2) | +2,9% [-2,6, +8,3] p=0,15 q=0,80 | +8,9% [-1,7, +19,5] p=0,06 q=0,40 | -2,0% [-3,6, -0,5] p=0,99 q=1,00 | -0,4% [-3,4, +2,6] p=0,60 q=0,97 |
| HAR+Lasso (ağırlıksız) | -4,8% [-11,9, +2,3] p=0,91 q=1,00 | -6,9% [-22,4, +8,6] p=0,80 q=0,96 | -3,1% [-5,1, -1,2] p=1,00 q=1,00 | -3,5% [-8,6, +1,7] p=0,90 q=0,97 |
| HAR+Lasso (kriz ağırlıklı, W=2) | -4,8% [-8,2, -1,4] p=1,00 q=1,00 | +1,6% [-3,8, +6,9] p=0,29 q=0,50 | -9,9% [-13,3, -6,6] p=1,00 q=1,00 | -10,3% [-17,3, -3,3] p=1,00 q=1,00 |
| HAR+ortak+DY (ağırlıksız) | -1,5% [-2,8, -0,1] p=0,98 q=1,00 | -2,4% [-4,9, +0,2] p=0,96 q=0,96 | -0,8% [-1,5, +0,0] p=0,97 q=1,00 | +0,8% [-0,7, +2,3] p=0,16 q=0,97 |
| HAR+ortak+DY (kriz ağırlıklı, W=2) | +1,0% [-3,0, +5,0] p=0,32 q=0,80 | +4,4% [-4,1, +12,8] p=0,16 q=0,40 | -1,8% [-2,7, -0,9] p=1,00 q=1,00 | +0,4% [-1,7, +2,4] p=0,36 q=0,97 |
| HAR+ortak+Lasso (ağırlıksız) | -0,1% [-0,4, +0,2] p=0,76 q=1,00 | +0,2% [-0,3, +0,7] p=0,26 q=0,50 | -0,3% [-0,7, -0,0] p=0,97 q=1,00 | -0,5% [-1,5, +0,5] p=0,82 q=0,97 |
| HAR+ortak+Lasso (kriz ağırlıklı, W=2) | +1,8% [-3,4, +7,0] p=0,25 q=0,80 | +6,5% [-4,3, +17,2] p=0,12 q=0,40 | -2,0% [-3,0, -0,9] p=1,00 q=1,00 | -1,3% [-3,5, +0,8] p=0,88 q=0,97 |
| HAR+ortak (ağırlıksız) | – | – | – | – |
| HAR+ortak (kriz ağırlıklı, W=2) | +2,0% [-3,0, +6,9] p=0,22 q=0,80 | +6,2% [-4,1, +16,5] p=0,12 q=0,40 | -1,5% [-2,4, -0,6] p=1,00 q=1,00 | -0,9% [-2,6, +0,9] p=0,83 q=0,97 |
| HAR (ağırlıksız) | -10,3% [-28,4, +7,9] p=0,87 q=1,00 | -19,5% [-58,7, +19,7] p=0,83 q=0,96 | -2,7% [-5,2, -0,3] p=0,99 q=1,00 | -2,7% [-9,2, +3,8] p=0,79 q=0,97 |
| HAR (kriz ağırlıklı, W=2) | -7,2% [-18,8, +4,5] p=0,89 q=1,00 | -10,3% [-35,9, +15,2] p=0,78 q=0,96 | -4,6% [-7,2, -1,9] p=1,00 q=1,00 | -4,1% [-11,3, +3,1] p=0,86 q=0,97 |
| PatchTST (ağırlıksız) | -2,6% [-7,8, +2,6] p=0,84 q=1,00 | -7,0% [-17,5, +3,5] p=0,90 q=0,96 | +1,0% [-0,9, +2,9] p=0,15 q=1,00 | +0,1% [-4,0, +4,2] p=0,48 q=0,97 |
| PatchTST (kriz ağırlıklı, W=2) | +0,7% [-3,0, +4,5] p=0,35 q=0,80 | +4,3% [-3,4, +12,0] p=0,14 q=0,40 | -2,2% [-4,6, +0,3] p=0,96 q=1,00 | +0,4% [-2,6, +3,5] p=0,39 q=0,97 |
| iTransformer (ağırlıksız) | +0,6% [-3,2, +4,5] p=0,37 q=0,80 | +1,9% [-6,7, +10,6] p=0,33 q=0,50 | -0,4% [-3,3, +2,4] p=0,61 q=1,00 | -3,9% [-12,6, +4,7] p=0,81 q=0,97 |
| iTransformer (kriz ağırlıklı, W=2) | -0,0% [-3,8, +3,7] p=0,50 q=0,95 | +1,7% [-6,0, +9,5] p=0,33 q=0,50 | -1,5% [-4,4, +1,5] p=0,83 q=1,00 | -1,5% [-9,2, +6,2] p=0,65 q=0,97 |


**QLIKE: iyileşme, kendi ağırlıksız haline göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+DY (ağırlıksız) | – | – | – | – |
| HAR+DY (kriz ağırlıklı, W=2) | +2,3% [-3,1, +7,6] p=0,20 q=0,30 | +6,9% [-4,4, +18,2] p=0,12 q=0,17 | -1,4% [-2,4, -0,5] p=1,00 q=1,00 | -1,0% [-2,6, +0,6] p=0,88 q=1,00 |
| HAR+Lasso (ağırlıksız) | – | – | – | – |
| HAR+Lasso (kriz ağırlıklı, W=2) | +0,0% [-9,4, +9,4] p=0,50 q=0,57 | +7,9% [-11,4, +27,2] p=0,21 q=0,24 | -6,6% [-8,6, -4,5] p=1,00 q=1,00 | -6,6% [-9,4, -3,8] p=1,00 q=1,00 |
| HAR+ortak+DY (ağırlıksız) | – | – | – | – |
| HAR+ortak+DY (kriz ağırlıklı, W=2) | +2,4% [-2,7, +7,5] p=0,18 q=0,30 | +6,6% [-3,9, +17,0] p=0,11 q=0,17 | -1,0% [-2,0, -0,0] p=0,97 q=1,00 | -0,4% [-2,2, +1,4] p=0,66 q=1,00 |
| HAR+ortak+Lasso (ağırlıksız) | – | – | – | – |
| HAR+ortak+Lasso (kriz ağırlıklı, W=2) | +1,9% [-3,1, +6,9] p=0,23 q=0,30 | +6,3% [-4,1, +16,7] p=0,12 q=0,17 | -1,6% [-2,6, -0,6] p=1,00 q=1,00 | -0,8% [-2,8, +1,1] p=0,79 q=1,00 |
| HAR+ortak (ağırlıksız) | – | – | – | – |
| HAR+ortak (kriz ağırlıklı, W=2) | +2,0% [-3,0, +6,9] p=0,22 q=0,30 | +6,2% [-4,1, +16,5] p=0,12 q=0,17 | -1,5% [-2,4, -0,6] p=1,00 q=1,00 | -0,9% [-2,6, +0,9] p=0,83 q=1,00 |
| HAR (ağırlıksız) | – | – | – | – |
| HAR (kriz ağırlıklı, W=2) | +2,8% [-3,4, +9,0] p=0,19 q=0,30 | +7,7% [-4,0, +19,4] p=0,10 q=0,17 | -1,8% [-2,9, -0,6] p=1,00 q=1,00 | -1,4% [-3,0, +0,2] p=0,95 q=1,00 |
| PatchTST (ağırlıksız) | – | – | – | – |
| PatchTST (kriz ağırlıklı, W=2) | +3,3% [-4,1, +10,6] p=0,19 q=0,30 | +10,6% [-3,6, +24,8] p=0,08 q=0,17 | -3,2% [-5,3, -1,1] p=1,00 q=1,00 | +0,3% [-3,5, +4,2] p=0,44 q=1,00 |
| iTransformer (ağırlıksız) | – | – | – | – |
| iTransformer (kriz ağırlıklı, W=2) | -0,7% [-4,8, +3,5] p=0,62 q=0,62 | -0,2% [-9,7, +9,3] p=0,52 q=0,52 | -1,0% [-2,2, +0,1] p=0,96 q=1,00 | +2,3% [-0,4, +5,1] p=0,05 q=0,39 |


### ana · girdi=ham · 2haftalik (h=1) · HAR gecikmesi 1/4/52 (2 haftalıkta eşdeğer dönem sayıları) · ayrım 2015


**MSE, ortalama hata (düşük iyi)**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+DY (ağırlıksız) | 0,5556 | 1,0658 | 0,456 | 0,43 |
| HAR+DY (kriz ağırlıklı, W=5) | 0,571 | 1,0184 | 0,4836 | 0,4459 |
| HAR+Lasso (ağırlıksız) | 0,5736 | 1,1152 | 0,4678 | 0,4468 |
| HAR+Lasso (kriz ağırlıklı, W=5) | 0,6939 | 1,1203 | 0,6106 | 0,5907 |
| HAR+ortak+DY (ağırlıksız) | 0,5589 | 1,0795 | 0,4572 | 0,4318 |
| HAR+ortak+DY (kriz ağırlıklı, W=5) | 0,5719 | 1,0325 | 0,482 | 0,4444 |
| HAR+ortak+Lasso (ağırlıksız) | 0,5573 | 1,0832 | 0,4546 | 0,4334 |
| HAR+ortak+Lasso (kriz ağırlıklı, W=5) | 0,6799 | 1,1383 | 0,5904 | 0,5644 |
| HAR+ortak (ağırlıksız) | 0,5573 | 1,0832 | 0,4546 | 0,4334 |
| HAR+ortak (kriz ağırlıklı, W=5) | 0,5672 | 1,0275 | 0,4773 | 0,4448 |
| HAR (ağırlıksız) | 0,5819 | 1,1846 | 0,4642 | 0,445 |
| HAR (kriz ağırlıklı, W=5) | 0,5852 | 1,0793 | 0,4888 | 0,459 |
| PatchTST (ağırlıksız) | 0,5584 | 1,0994 | 0,4527 | 0,4333 |
| PatchTST (kriz ağırlıklı, W=5) | 0,5866 | 1,0273 | 0,5006 | 0,4431 |
| iTransformer (ağırlıksız) | 0,5633 | 1,0674 | 0,4649 | 0,4559 |
| iTransformer (kriz ağırlıklı, W=2) | 0,5586 | 1,0486 | 0,4629 | 0,4394 |


**MSE: iyileşme, ağırlıksız HAR'a göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+DY (ağırlıksız) | +4,5% [-1,0, +10,1] p=0,06 q=0,28 | +10,0% [-5,4, +25,5] p=0,11 q=0,20 | +1,8% [-0,5, +4,0] p=0,06 q=0,31 | +3,4% [-1,2, +8,0] p=0,08 q=0,62 |
| HAR+DY (kriz ağırlıklı, W=5) | +1,9% [-6,5, +10,3] p=0,33 q=0,49 | +14,0% [-8,8, +36,9] p=0,12 q=0,20 | -4,2% [-7,9, -0,4] p=0,99 q=1,00 | -0,2% [-5,4, +5,0] p=0,53 q=0,80 |
| HAR+Lasso (ağırlıksız) | +1,4% [-2,2, +5,1] p=0,22 q=0,41 | +5,9% [-3,7, +15,4] p=0,12 q=0,20 | -0,8% [-2,4, +0,9] p=0,82 q=1,00 | -0,4% [-2,2, +1,3] p=0,68 q=0,84 |
| HAR+Lasso (kriz ağırlıklı, W=5) | -19,2% [-30,3, -8,2] p=1,00 q=1,00 | +5,4% [-17,6, +28,5] p=0,32 q=0,35 | -31,5% [-41,3, -21,8] p=1,00 q=1,00 | -32,8% [-47,8, -17,7] p=1,00 q=1,00 |
| HAR+ortak+DY (ağırlıksız) | +4,0% [-2,0, +9,9] p=0,10 q=0,29 | +8,9% [-7,9, +25,6] p=0,15 q=0,20 | +1,5% [-1,0, +4,0] p=0,12 q=0,37 | +3,0% [-3,7, +9,7] p=0,20 q=0,62 |
| HAR+ortak+DY (kriz ağırlıklı, W=5) | +1,7% [-7,4, +10,8] p=0,36 q=0,49 | +12,8% [-12,2, +37,9] p=0,16 q=0,20 | -3,8% [-8,1, +0,4] p=0,96 q=1,00 | +0,1% [-7,8, +8,0] p=0,49 q=0,80 |
| HAR+ortak+Lasso (ağırlıksız) | +4,2% [-1,5, +10,0] p=0,08 q=0,28 | +8,6% [-7,7, +24,8] p=0,15 q=0,20 | +2,1% [-0,4, +4,5] p=0,05 q=0,31 | +2,6% [-3,6, +8,8] p=0,21 q=0,62 |
| HAR+ortak+Lasso (kriz ağırlıklı, W=5) | -16,8% [-27,4, -6,2] p=1,00 q=1,00 | +3,9% [-20,3, +28,1] p=0,38 q=0,38 | -27,2% [-35,7, -18,7] p=1,00 q=1,00 | -26,9% [-39,4, -14,3] p=1,00 q=1,00 |
| HAR+ortak (ağırlıksız) | +4,2% [-1,5, +10,0] p=0,08 q=0,28 | +8,6% [-7,7, +24,8] p=0,15 q=0,20 | +2,1% [-0,4, +4,5] p=0,05 q=0,31 | +2,6% [-3,6, +8,8] p=0,21 q=0,62 |
| HAR+ortak (kriz ağırlıklı, W=5) | +2,5% [-6,6, +11,6] p=0,29 q=0,49 | +13,3% [-12,0, +38,6] p=0,16 q=0,20 | -2,8% [-7,0, +1,4] p=0,90 q=1,00 | +0,0% [-7,5, +7,6] p=0,50 q=0,80 |
| HAR (ağırlıksız) | – | – | – | – |
| HAR (kriz ağırlıklı, W=5) | -0,6% [-5,7, +4,6] p=0,59 q=0,68 | +8,9% [-3,4, +21,2] p=0,08 q=0,20 | -5,3% [-8,4, -2,2] p=1,00 q=1,00 | -3,2% [-7,8, +1,5] p=0,90 q=1,00 |
| PatchTST (ağırlıksız) | +4,0% [-1,4, +9,5] p=0,07 q=0,28 | +7,2% [-7,6, +21,9] p=0,17 q=0,20 | +2,5% [-1,2, +6,1] p=0,09 q=0,35 | +2,6% [-3,5, +8,7] p=0,20 q=0,62 |
| PatchTST (kriz ağırlıklı, W=5) | -0,8% [-10,8, +9,1] p=0,56 q=0,68 | +13,3% [-13,6, +40,2] p=0,17 q=0,20 | -7,8% [-13,9, -1,8] p=0,99 q=1,00 | +0,4% [-8,7, +9,5] p=0,46 q=0,80 |
| iTransformer (ağırlıksız) | +3,2% [-3,2, +9,6] p=0,16 q=0,35 | +9,9% [-6,4, +26,2] p=0,12 q=0,20 | -0,1% [-5,0, +4,7] p=0,52 q=1,00 | -2,5% [-13,0, +8,1] p=0,67 q=0,84 |
| iTransformer (kriz ağırlıklı, W=2) | +4,0% [-3,2, +11,2] p=0,14 q=0,35 | +11,5% [-7,8, +30,8] p=0,13 q=0,20 | +0,3% [-4,0, +4,6] p=0,45 q=1,00 | +1,3% [-7,1, +9,6] p=0,39 q=0,80 |


**MSE: iyileşme, ağırlıksız HAR+ortak'a göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+DY (ağırlıksız) | +0,3% [-0,8, +1,4] p=0,30 q=1,00 | +1,6% [+0,2, +3,1] p=0,02 q=0,26 | -0,3% [-1,6, +1,0] p=0,68 q=1,00 | +0,8% [-1,8, +3,4] p=0,28 q=1,00 |
| HAR+DY (kriz ağırlıklı, W=5) | -2,5% [-6,2, +1,2] p=0,90 q=1,00 | +6,0% [-1,8, +13,7] p=0,07 q=0,43 | -6,4% [-9,4, -3,4] p=1,00 q=1,00 | -2,9% [-9,6, +3,8] p=0,80 q=1,00 |
| HAR+Lasso (ağırlıksız) | -2,9% [-5,5, -0,4] p=0,99 q=1,00 | -2,9% [-10,3, +4,4] p=0,78 q=0,85 | -2,9% [-4,9, -1,0] p=1,00 q=1,00 | -3,1% [-8,2, +2,0] p=0,88 q=1,00 |
| HAR+Lasso (kriz ağırlıklı, W=5) | -24,5% [-32,1, -16,9] p=1,00 q=1,00 | -3,4% [-11,9, +5,1] p=0,78 q=0,85 | -34,3% [-43,9, -24,7] p=1,00 q=1,00 | -36,3% [-56,0, -16,6] p=1,00 q=1,00 |
| HAR+ortak+DY (ağırlıksız) | -0,3% [-0,8, +0,2] p=0,88 q=1,00 | +0,3% [-0,4, +1,1] p=0,19 q=0,43 | -0,6% [-1,2, -0,0] p=0,98 q=1,00 | +0,4% [-0,9, +1,6] p=0,29 q=1,00 |
| HAR+ortak+DY (kriz ağırlıklı, W=5) | -2,6% [-6,6, +1,3] p=0,91 q=1,00 | +4,7% [-5,3, +14,7] p=0,18 q=0,43 | -6,0% [-8,8, -3,3] p=1,00 q=1,00 | -2,6% [-7,5, +2,4] p=0,84 q=1,00 |
| HAR+ortak+Lasso (ağırlıksız) | +0,0% [+nan, +nan] | +0,0% [+nan, +nan] | +0,0% [+nan, +nan] | +0,0% [+nan, +nan] |
| HAR+ortak+Lasso (kriz ağırlıklı, W=5) | -22,0% [-28,8, -15,2] p=1,00 q=1,00 | -5,1% [-14,8, +4,7] p=0,84 q=0,85 | -29,9% [-38,2, -21,5] p=1,00 q=1,00 | -30,2% [-46,4, -14,0] p=1,00 q=1,00 |
| HAR+ortak (ağırlıksız) | – | – | – | – |
| HAR+ortak (kriz ağırlıklı, W=5) | -1,8% [-5,6, +2,1] p=0,82 q=1,00 | +5,1% [-5,0, +15,3] p=0,16 q=0,43 | -5,0% [-7,6, -2,4] p=1,00 q=1,00 | -2,6% [-7,0, +1,8] p=0,88 q=1,00 |
| HAR (ağırlıksız) | -4,4% [-10,4, +1,6] p=0,92 q=1,00 | -9,4% [-27,1, +8,4] p=0,85 q=0,85 | -2,1% [-4,6, +0,4] p=0,95 q=1,00 | -2,7% [-9,0, +3,7] p=0,79 q=1,00 |
| HAR (kriz ağırlıklı, W=5) | -5,0% [-8,2, -1,8] p=1,00 q=1,00 | +0,4% [-5,2, +5,9] p=0,45 q=0,70 | -7,5% [-11,0, -4,0] p=1,00 q=1,00 | -5,9% [-14,9, +3,1] p=0,90 q=1,00 |
| PatchTST (ağırlıksız) | -0,2% [-2,3, +1,9] p=0,57 q=1,00 | -1,5% [-6,5, +3,5] p=0,72 q=0,85 | +0,4% [-1,5, +2,3] p=0,34 q=1,00 | +0,0% [-3,5, +3,5] p=0,50 q=1,00 |
| PatchTST (kriz ağırlıklı, W=5) | -5,3% [-10,5, -0,1] p=0,98 q=1,00 | +5,2% [-7,4, +17,8] p=0,21 q=0,43 | -10,1% [-14,7, -5,6] p=1,00 q=1,00 | -2,2% [-9,2, +4,8] p=0,73 q=1,00 |
| iTransformer (ağırlıksız) | -1,1% [-3,8, +1,6] p=0,78 q=1,00 | +1,5% [-4,1, +7,0] p=0,30 q=0,53 | -2,3% [-5,7, +1,2] p=0,90 q=1,00 | -5,2% [-14,6, +4,2] p=0,86 q=1,00 |
| iTransformer (kriz ağırlıklı, W=2) | -0,2% [-2,6, +2,1] p=0,58 q=1,00 | +3,2% [-1,7, +8,1] p=0,11 q=0,43 | -1,8% [-4,4, +0,7] p=0,92 q=1,00 | -1,4% [-6,9, +4,1] p=0,69 q=1,00 |


**MSE: iyileşme, kendi ağırlıksız haline göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+DY (ağırlıksız) | – | – | – | – |
| HAR+DY (kriz ağırlıklı, W=5) | -2,8% [-6,2, +0,7] p=0,94 q=1,00 | +4,5% [-4,0, +12,9] p=0,15 q=0,30 | -6,1% [-8,5, -3,6] p=1,00 q=1,00 | -3,7% [-8,4, +1,0] p=0,93 q=1,00 |
| HAR+Lasso (ağırlıksız) | – | – | – | – |
| HAR+Lasso (kriz ağırlıklı, W=5) | -21,0% [-29,1, -12,9] p=1,00 q=1,00 | -0,5% [-15,1, +14,2] p=0,52 q=0,60 | -30,5% [-39,1, -22,0] p=1,00 q=1,00 | -32,2% [-47,4, -17,0] p=1,00 q=1,00 |
| HAR+ortak+DY (ağırlıksız) | – | – | – | – |
| HAR+ortak+DY (kriz ağırlıklı, W=5) | -2,3% [-6,0, +1,3] p=0,89 q=1,00 | +4,4% [-5,1, +13,8] p=0,19 q=0,30 | -5,4% [-8,0, -2,8] p=1,00 q=1,00 | -2,9% [-7,6, +1,7] p=0,89 q=1,00 |
| HAR+ortak+Lasso (ağırlıksız) | – | – | – | – |
| HAR+ortak+Lasso (kriz ağırlıklı, W=5) | -22,0% [-28,8, -15,2] p=1,00 q=1,00 | -5,1% [-14,8, +4,7] p=0,84 q=0,84 | -29,9% [-38,2, -21,5] p=1,00 q=1,00 | -30,2% [-46,4, -14,0] p=1,00 q=1,00 |
| HAR+ortak (ağırlıksız) | – | – | – | – |
| HAR+ortak (kriz ağırlıklı, W=5) | -1,8% [-5,6, +2,1] p=0,82 q=1,00 | +5,1% [-5,0, +15,3] p=0,16 q=0,30 | -5,0% [-7,6, -2,4] p=1,00 q=1,00 | -2,6% [-7,0, +1,8] p=0,88 q=1,00 |
| HAR (ağırlıksız) | – | – | – | – |
| HAR (kriz ağırlıklı, W=5) | -0,6% [-5,7, +4,6] p=0,59 q=1,00 | +8,9% [-3,4, +21,2] p=0,08 q=0,30 | -5,3% [-8,4, -2,2] p=1,00 q=1,00 | -3,2% [-7,8, +1,5] p=0,90 q=1,00 |
| PatchTST (ağırlıksız) | – | – | – | – |
| PatchTST (kriz ağırlıklı, W=5) | -5,1% [-10,7, +0,6] p=0,96 q=1,00 | +6,6% [-7,3, +20,4] p=0,18 q=0,30 | -10,6% [-14,7, -6,4] p=1,00 q=1,00 | -2,3% [-10,1, +5,6] p=0,71 q=1,00 |
| iTransformer (ağırlıksız) | – | – | – | – |
| iTransformer (kriz ağırlıklı, W=2) | +0,8% [-1,0, +2,7] p=0,18 q=1,00 | +1,8% [-3,1, +6,6] p=0,24 q=0,32 | +0,4% [-1,3, +2,1] p=0,31 q=1,00 | +3,6% [-0,4, +7,6] p=0,04 q=0,34 |


**QLIKE, ortalama hata (düşük iyi)**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+DY (ağırlıksız) | 0,3467 | 0,9366 | 0,2315 | 0,2169 |
| HAR+DY (kriz ağırlıklı, W=5) | 0,341 | 0,8317 | 0,2452 | 0,2258 |
| HAR+Lasso (ağırlıksız) | 0,3656 | 1,022 | 0,2375 | 0,2258 |
| HAR+Lasso (kriz ağırlıklı, W=5) | 0,4072 | 0,9424 | 0,3028 | 0,2957 |
| HAR+ortak+DY (ağırlıksız) | 0,3486 | 0,9472 | 0,2317 | 0,2174 |
| HAR+ortak+DY (kriz ağırlıklı, W=5) | 0,3417 | 0,8422 | 0,244 | 0,2262 |
| HAR+ortak+Lasso (ağırlıksız) | 0,3488 | 0,9565 | 0,2302 | 0,2181 |
| HAR+ortak+Lasso (kriz ağırlıklı, W=5) | 0,4025 | 0,9586 | 0,2939 | 0,2829 |
| HAR+ortak (ağırlıksız) | 0,3488 | 0,9565 | 0,2302 | 0,2181 |
| HAR+ortak (kriz ağırlıklı, W=5) | 0,3395 | 0,8398 | 0,2418 | 0,226 |
| HAR (ağırlıksız) | 0,3846 | 1,1433 | 0,2365 | 0,2239 |
| HAR (kriz ağırlıklı, W=5) | 0,3652 | 0,9529 | 0,2504 | 0,2348 |
| PatchTST (ağırlıksız) | 0,356 | 1,007 | 0,2288 | 0,2187 |
| PatchTST (kriz ağırlıklı, W=5) | 0,3462 | 0,8216 | 0,2534 | 0,2272 |
| iTransformer (ağırlıksız) | 0,348 | 0,9387 | 0,2327 | 0,2284 |
| iTransformer (kriz ağırlıklı, W=2) | 0,3434 | 0,9108 | 0,2326 | 0,2208 |


**QLIKE: iyileşme, ağırlıksız HAR'a göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+DY (ağırlıksız) | +9,9% [-6,3, +26,1] p=0,12 q=0,27 | +18,1% [-13,9, +50,0] p=0,14 q=0,21 | +2,1% [-0,1, +4,4] p=0,03 q=0,14 | +3,1% [-1,7, +8,0] p=0,11 q=0,76 |
| HAR+DY (kriz ağırlıklı, W=5) | +11,3% [-12,6, +35,3] p=0,18 q=0,27 | +27,2% [-19,4, +73,9] p=0,13 q=0,21 | -3,7% [-6,6, -0,7] p=0,99 q=1,00 | -0,8% [-6,0, +4,3] p=0,62 q=0,88 |
| HAR+Lasso (ağırlıksız) | +4,9% [-5,2, +15,1] p=0,17 q=0,27 | +10,6% [-9,3, +30,5] p=0,15 q=0,21 | -0,4% [-1,7, +0,9] p=0,73 q=1,00 | -0,8% [-2,7, +1,1] p=0,80 q=1,00 |
| HAR+Lasso (kriz ağırlıklı, W=5) | -5,9% [-30,2, +18,4] p=0,68 q=0,68 | +17,6% [-29,2, +64,4] p=0,23 q=0,25 | -28,0% [-35,1, -20,9] p=1,00 q=1,00 | -32,0% [-42,9, -21,2] p=1,00 q=1,00 |
| HAR+ortak+DY (ağırlıksız) | +9,4% [-7,7, +26,4] p=0,14 q=0,27 | +17,2% [-16,7, +51,0] p=0,16 q=0,21 | +2,0% [-0,3, +4,4] p=0,05 q=0,14 | +2,9% [-3,8, +9,6] p=0,20 q=0,76 |
| HAR+ortak+DY (kriz ağırlıklı, W=5) | +11,2% [-14,4, +36,7] p=0,20 q=0,27 | +26,3% [-23,9, +76,6] p=0,16 q=0,21 | -3,2% [-6,7, +0,3] p=0,96 q=1,00 | -1,0% [-9,0, +6,9] p=0,60 q=0,88 |
| HAR+ortak+Lasso (ağırlıksız) | +9,3% [-7,1, +25,8] p=0,13 q=0,27 | +16,3% [-16,5, +49,1] p=0,17 q=0,21 | +2,7% [+0,3, +5,0] p=0,01 q=0,10 | +2,6% [-3,7, +8,9] p=0,21 q=0,76 |
| HAR+ortak+Lasso (kriz ağırlıklı, W=5) | -4,6% [-29,2, +19,9] p=0,64 q=0,68 | +16,2% [-31,7, +64,0] p=0,26 q=0,26 | -24,2% [-30,7, -17,8] p=1,00 q=1,00 | -26,3% [-36,8, -15,8] p=1,00 q=1,00 |
| HAR+ortak (ağırlıksız) | +9,3% [-7,1, +25,8] p=0,13 q=0,27 | +16,3% [-16,5, +49,1] p=0,17 q=0,21 | +2,7% [+0,3, +5,0] p=0,01 q=0,10 | +2,6% [-3,7, +8,9] p=0,21 q=0,76 |
| HAR+ortak (kriz ağırlıklı, W=5) | +11,7% [-14,0, +37,5] p=0,19 q=0,27 | +26,5% [-24,3, +77,4] p=0,16 q=0,21 | -2,2% [-5,7, +1,2] p=0,90 q=1,00 | -0,9% [-8,4, +6,5] p=0,60 q=0,88 |
| HAR (ağırlıksız) | – | – | – | – |
| HAR (kriz ağırlıklı, W=5) | +5,1% [-8,8, +18,9] p=0,24 q=0,27 | +16,7% [-9,4, +42,7] p=0,11 q=0,21 | -5,9% [-8,5, -3,2] p=1,00 q=1,00 | -4,8% [-9,0, -0,7] p=0,99 q=1,00 |
| PatchTST (ağırlıksız) | +7,5% [-6,3, +21,2] p=0,14 q=0,27 | +11,9% [-15,6, +39,5] p=0,20 q=0,23 | +3,2% [-0,4, +6,9] p=0,04 q=0,14 | +2,3% [-4,5, +9,1] p=0,25 q=0,76 |
| PatchTST (kriz ağırlıklı, W=5) | +10,0% [-16,6, +36,6] p=0,23 q=0,27 | +28,1% [-24,0, +80,3] p=0,15 q=0,21 | -7,2% [-12,1, -2,2] p=1,00 q=1,00 | -1,5% [-9,8, +6,9] p=0,64 q=0,88 |
| iTransformer (ağırlıksız) | +9,5% [-7,2, +26,2] p=0,13 q=0,27 | +17,9% [-15,1, +50,8] p=0,15 q=0,21 | +1,6% [-2,8, +6,0] p=0,24 q=0,51 | -2,0% [-12,3, +8,3] p=0,65 q=0,88 |
| iTransformer (kriz ağırlıklı, W=2) | +10,7% [-9,0, +30,4] p=0,14 q=0,27 | +20,3% [-18,7, +59,3] p=0,16 q=0,21 | +1,6% [-2,1, +5,4] p=0,20 q=0,49 | +1,4% [-6,6, +9,3] p=0,37 q=0,88 |


**QLIKE: iyileşme, ağırlıksız HAR+ortak'a göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+DY (ağırlıksız) | +0,6% [-0,8, +2,0] p=0,20 q=0,80 | +2,1% [-0,4, +4,6] p=0,05 q=0,28 | -0,6% [-1,9, +0,8] p=0,80 q=1,00 | +0,6% [-1,8, +2,9] p=0,32 q=1,00 |
| HAR+DY (kriz ağırlıklı, W=5) | +2,2% [-6,6, +11,1] p=0,31 q=0,80 | +13,0% [-4,2, +30,3] p=0,07 q=0,28 | -6,5% [-9,1, -3,9] p=1,00 q=1,00 | -3,5% [-9,5, +2,4] p=0,87 q=1,00 |
| HAR+Lasso (ağırlıksız) | -4,8% [-11,9, +2,2] p=0,91 q=1,00 | -6,8% [-22,3, +8,6] p=0,80 q=0,87 | -3,2% [-5,2, -1,2] p=1,00 q=1,00 | -3,5% [-8,7, +1,6] p=0,91 q=1,00 |
| HAR+Lasso (kriz ağırlıklı, W=5) | -16,7% [-26,2, -7,3] p=1,00 q=1,00 | +1,5% [-15,6, +18,5] p=0,43 q=0,65 | -31,5% [-39,1, -23,9] p=1,00 q=1,00 | -35,6% [-50,9, -20,2] p=1,00 q=1,00 |
| HAR+ortak+DY (ağırlıksız) | +0,1% [-0,8, +0,9] p=0,43 q=0,80 | +1,0% [-0,5, +2,4] p=0,10 q=0,28 | -0,7% [-1,2, -0,1] p=0,99 q=1,00 | +0,3% [-1,4, +1,9] p=0,37 q=1,00 |
| HAR+ortak+DY (kriz ağırlıklı, W=5) | +2,0% [-8,2, +12,2] p=0,35 q=0,80 | +12,0% [-9,0, +32,9] p=0,14 q=0,28 | -6,0% [-8,5, -3,5] p=1,00 q=1,00 | -3,7% [-9,1, +1,7] p=0,91 q=1,00 |
| HAR+ortak+Lasso (ağırlıksız) | +0,0% [+nan, +nan] | +0,0% [+nan, +nan] | +0,0% [+nan, +nan] | +0,0% [+nan, +nan] |
| HAR+ortak+Lasso (kriz ağırlıklı, W=5) | -15,4% [-25,1, -5,7] p=1,00 q=1,00 | -0,2% [-18,7, +18,3] p=0,51 q=0,65 | -27,7% [-34,7, -20,7] p=1,00 q=1,00 | -29,7% [-43,2, -16,3] p=1,00 q=1,00 |
| HAR+ortak (ağırlıksız) | – | – | – | – |
| HAR+ortak (kriz ağırlıklı, W=5) | +2,7% [-7,7, +13,1] p=0,31 q=0,80 | +12,2% [-9,5, +33,9] p=0,14 q=0,28 | -5,0% [-7,3, -2,8] p=1,00 q=1,00 | -3,6% [-8,2, +0,9] p=0,94 q=1,00 |
| HAR (ağırlıksız) | -10,3% [-28,4, +7,9] p=0,87 q=1,00 | -19,5% [-58,7, +19,7] p=0,83 q=0,87 | -2,7% [-5,2, -0,3] p=0,99 q=1,00 | -2,7% [-9,2, +3,8] p=0,79 q=1,00 |
| HAR (kriz ağırlıklı, W=5) | -4,7% [-9,6, +0,3] p=0,97 q=1,00 | +0,4% [-9,4, +10,2] p=0,47 q=0,65 | -8,8% [-12,3, -5,2] p=1,00 q=1,00 | -7,6% [-16,5, +1,2] p=0,95 q=1,00 |
| PatchTST (ağırlıksız) | -2,0% [-6,4, +2,3] p=0,82 q=1,00 | -5,3% [-14,1, +3,6] p=0,87 q=0,87 | +0,6% [-1,4, +2,6] p=0,28 q=1,00 | -0,3% [-4,5, +4,0] p=0,55 q=1,00 |
| PatchTST (kriz ağırlıklı, W=5) | +0,7% [-10,9, +12,4] p=0,45 q=0,80 | +14,1% [-9,5, +37,7] p=0,13 q=0,28 | -10,1% [-13,9, -6,3] p=1,00 q=1,00 | -4,2% [-11,1, +2,7] p=0,88 q=1,00 |
| iTransformer (ağırlıksız) | +0,2% [-4,2, +4,7] p=0,46 q=0,80 | +1,9% [-8,0, +11,7] p=0,36 q=0,62 | -1,1% [-4,4, +2,2] p=0,74 q=1,00 | -4,7% [-15,1, +5,6] p=0,81 q=1,00 |
| iTransformer (kriz ağırlıklı, W=2) | +1,6% [-2,6, +5,7] p=0,23 q=0,80 | +4,8% [-3,8, +13,3] p=0,14 q=0,28 | -1,1% [-3,3, +1,1] p=0,83 q=1,00 | -1,3% [-6,6, +4,1] p=0,68 q=1,00 |


**QLIKE: iyileşme, kendi ağırlıksız haline göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+DY (ağırlıksız) | – | – | – | – |
| HAR+DY (kriz ağırlıklı, W=5) | +1,6% [-7,1, +10,4] p=0,36 q=0,48 | +11,2% [-6,9, +29,3] p=0,12 q=0,23 | -5,9% [-8,0, -3,8] p=1,00 q=1,00 | -4,1% [-8,6, +0,4] p=0,96 q=1,00 |
| HAR+Lasso (ağırlıksız) | – | – | – | – |
| HAR+Lasso (kriz ağırlıklı, W=5) | -11,4% [-26,5, +3,7] p=0,93 q=1,00 | +7,8% [-22,5, +38,1] p=0,31 q=0,35 | -27,5% [-33,9, -21,1] p=1,00 q=1,00 | -31,0% [-42,1, -19,9] p=1,00 q=1,00 |
| HAR+ortak+DY (ağırlıksız) | – | – | – | – |
| HAR+ortak+DY (kriz ağırlıklı, W=5) | +2,0% [-7,5, +11,5] p=0,34 q=0,48 | +11,1% [-8,8, +31,0] p=0,14 q=0,23 | -5,3% [-7,6, -3,0] p=1,00 q=1,00 | -4,0% [-8,8, +0,8] p=0,94 q=1,00 |
| HAR+ortak+Lasso (ağırlıksız) | – | – | – | – |
| HAR+ortak+Lasso (kriz ağırlıklı, W=5) | -15,4% [-25,1, -5,7] p=1,00 q=1,00 | -0,2% [-18,7, +18,3] p=0,51 q=0,51 | -27,7% [-34,7, -20,7] p=1,00 q=1,00 | -29,7% [-43,2, -16,3] p=1,00 q=1,00 |
| HAR+ortak (ağırlıksız) | – | – | – | – |
| HAR+ortak (kriz ağırlıklı, W=5) | +2,7% [-7,7, +13,1] p=0,31 q=0,48 | +12,2% [-9,5, +33,9] p=0,14 q=0,23 | -5,0% [-7,3, -2,8] p=1,00 q=1,00 | -3,6% [-8,2, +0,9] p=0,94 q=1,00 |
| HAR (ağırlıksız) | – | – | – | – |
| HAR (kriz ağırlıklı, W=5) | +5,1% [-8,8, +18,9] p=0,24 q=0,48 | +16,7% [-9,4, +42,7] p=0,11 q=0,23 | -5,9% [-8,5, -3,2] p=1,00 q=1,00 | -4,8% [-9,0, -0,7] p=0,99 q=1,00 |
| PatchTST (ağırlıksız) | – | – | – | – |
| PatchTST (kriz ağırlıklı, W=5) | +2,7% [-12,1, +17,6] p=0,36 q=0,48 | +18,4% [-10,7, +47,5] p=0,11 q=0,23 | -10,7% [-14,2, -7,3] p=1,00 q=1,00 | -3,9% [-12,1, +4,2] p=0,82 q=1,00 |
| iTransformer (ağırlıksız) | – | – | – | – |
| iTransformer (kriz ağırlıklı, W=2) | +1,3% [-3,2, +5,8] p=0,28 q=0,48 | +3,0% [-7,3, +13,2] p=0,29 q=0,35 | +0,0% [-1,7, +1,8] p=0,49 q=1,00 | +3,3% [-1,9, +8,6] p=0,11 q=0,90 |


### ana · girdi=ham · haftalik (h=1) · HAR gecikmesi 1/4/13 (2 haftalıkta eşdeğer dönem sayıları) · ayrım 2012


**MSE, ortalama hata (düşük iyi)**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+DY (ağırlıksız) | 0,8492 | 1,1918 | 0,7859 | 0,8051 |
| HAR+DY (kriz ağırlıklı, W=2) | 0,8448 | 1,1398 | 0,7903 | 0,8092 |
| HAR+Lasso (ağırlıksız) | 0,8661 | 1,2702 | 0,7914 | 0,8087 |
| HAR+Lasso (kriz ağırlıklı, W=2) | 0,8612 | 1,2068 | 0,7973 | 0,8132 |
| HAR+ortak+DY (ağırlıksız) | 0,8496 | 1,1773 | 0,789 | 0,7991 |
| HAR+ortak+DY (kriz ağırlıklı, W=2) | 0,8473 | 1,1287 | 0,7953 | 0,8055 |
| HAR+ortak+Lasso (ağırlıksız) | 0,8481 | 1,173 | 0,7881 | 0,8035 |
| HAR+ortak+Lasso (kriz ağırlıklı, W=2) | 0,8459 | 1,1253 | 0,7943 | 0,8092 |
| HAR+ortak (ağırlıksız) | 0,8478 | 1,1732 | 0,7877 | 0,8022 |
| HAR+ortak (kriz ağırlıklı, W=2) | 0,8455 | 1,126 | 0,7937 | 0,8072 |
| HAR (ağırlıksız) | 0,8846 | 1,3793 | 0,7932 | 0,8079 |
| HAR (kriz ağırlıklı, W=2) | 0,8798 | 1,3178 | 0,7989 | 0,8116 |
| PatchTST (ağırlıksız) | 0,8341 | 1,1576 | 0,7744 | 0,7995 |
| PatchTST (kriz ağırlıklı, W=3) | 0,8377 | 1,0662 | 0,7955 | 0,8066 |
| iTransformer (ağırlıksız) | 0,8393 | 1,153 | 0,7813 | 0,8072 |
| iTransformer (kriz ağırlıklı, W=2) | 0,8395 | 1,1121 | 0,7892 | 0,8059 |


**MSE: iyileşme, ağırlıksız HAR'a göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+DY (ağırlıksız) | +4,0% [-0,7, +8,7] p=0,05 q=0,13 | +13,6% [-4,5, +31,7] p=0,07 q=0,10 | +0,9% [-0,3, +2,1] p=0,07 q=0,39 | +0,4% [-2,0, +2,7] p=0,39 q=0,63 |
| HAR+DY (kriz ağırlıklı, W=2) | +4,5% [-1,6, +10,6] p=0,08 q=0,13 | +17,4% [-6,0, +40,7] p=0,07 q=0,10 | +0,4% [-1,2, +2,0] p=0,33 q=0,55 | -0,2% [-3,3, +3,0] p=0,54 q=0,63 |
| HAR+Lasso (ağırlıksız) | +2,1% [-0,8, +5,0] p=0,08 q=0,13 | +7,9% [-3,1, +18,9] p=0,08 q=0,10 | +0,2% [-0,6, +1,0] p=0,30 q=0,55 | -0,1% [-1,8, +1,6] p=0,55 q=0,63 |
| HAR+Lasso (kriz ağırlıklı, W=2) | +2,6% [-1,9, +7,2] p=0,13 q=0,14 | +12,5% [-4,6, +29,6] p=0,08 q=0,10 | -0,5% [-1,8, +0,7] p=0,79 q=0,85 | -0,7% [-3,2, +1,9] p=0,69 q=0,74 |
| HAR+ortak+DY (ağırlıksız) | +4,0% [-1,5, +9,4] p=0,08 q=0,13 | +14,6% [-6,2, +35,5] p=0,09 q=0,10 | +0,5% [-1,1, +2,2] p=0,27 q=0,55 | +1,1% [-2,0, +4,2] p=0,25 q=0,63 |
| HAR+ortak+DY (kriz ağırlıklı, W=2) | +4,2% [-2,6, +11,0] p=0,11 q=0,13 | +18,2% [-7,7, +44,0] p=0,09 q=0,10 | -0,3% [-2,3, +1,8] p=0,60 q=0,70 | +0,3% [-3,5, +4,1] p=0,44 q=0,63 |
| HAR+ortak+Lasso (ağırlıksız) | +4,1% [-1,4, +9,7] p=0,07 q=0,13 | +15,0% [-6,3, +36,2] p=0,09 q=0,10 | +0,6% [-0,9, +2,2] p=0,21 q=0,55 | +0,5% [-2,3, +3,4] p=0,35 q=0,63 |
| HAR+ortak+Lasso (kriz ağırlıklı, W=2) | +4,4% [-2,5, +11,2] p=0,11 q=0,13 | +18,4% [-7,7, +44,5] p=0,09 q=0,10 | -0,1% [-2,1, +1,8] p=0,56 q=0,70 | -0,2% [-3,7, +3,4] p=0,54 q=0,63 |
| HAR+ortak (ağırlıksız) | +4,2% [-1,4, +9,7] p=0,07 q=0,13 | +14,9% [-6,1, +36,0] p=0,08 q=0,10 | +0,7% [-0,9, +2,2] p=0,19 q=0,55 | +0,7% [-2,0, +3,4] p=0,31 q=0,63 |
| HAR+ortak (kriz ağırlıklı, W=2) | +4,4% [-2,4, +11,2] p=0,10 q=0,13 | +18,4% [-7,6, +44,4] p=0,09 q=0,10 | -0,1% [-2,0, +1,9] p=0,53 q=0,70 | +0,1% [-3,3, +3,5] p=0,48 q=0,63 |
| HAR (ağırlıksız) | – | – | – | – |
| HAR (kriz ağırlıklı, W=2) | +0,5% [-1,0, +2,0] p=0,24 q=0,24 | +4,5% [-1,1, +10,0] p=0,06 q=0,10 | -0,7% [-1,2, -0,3] p=1,00 q=1,00 | -0,5% [-1,4, +0,4] p=0,84 q=0,84 |
| PatchTST (ağırlıksız) | +5,7% [-0,6, +12,0] p=0,04 q=0,13 | +16,1% [-8,3, +40,4] p=0,10 q=0,10 | +2,4% [+0,6, +4,1] p=0,00 q=0,06 | +1,0% [-2,1, +4,2] p=0,26 q=0,63 |
| PatchTST (kriz ağırlıklı, W=3) | +5,3% [-3,3, +13,9] p=0,11 q=0,13 | +22,7% [-10,3, +55,7] p=0,09 q=0,10 | -0,3% [-2,8, +2,2] p=0,59 q=0,70 | +0,2% [-4,5, +4,8] p=0,47 q=0,63 |
| iTransformer (ağırlıksız) | +5,1% [-0,8, +11,1] p=0,05 q=0,13 | +16,4% [-6,0, +38,8] p=0,08 q=0,10 | +1,5% [-0,6, +3,5] p=0,08 q=0,39 | +0,1% [-3,4, +3,6] p=0,48 q=0,63 |
| iTransformer (kriz ağırlıklı, W=2) | +5,1% [-2,0, +12,2] p=0,08 q=0,13 | +19,4% [-7,7, +46,4] p=0,08 q=0,10 | +0,5% [-1,7, +2,7] p=0,33 q=0,55 | +0,2% [-3,8, +4,3] p=0,45 q=0,63 |


**MSE: iyileşme, ağırlıksız HAR+ortak'a göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+DY (ağırlıksız) | -0,2% [-1,2, +0,9] p=0,62 q=0,99 | -1,6% [-5,4, +2,3] p=0,79 q=0,92 | +0,2% [-0,6, +1,1] p=0,30 q=1,00 | -0,4% [-1,9, +1,2] p=0,67 q=0,93 |
| HAR+DY (kriz ağırlıklı, W=2) | +0,4% [-0,7, +1,4] p=0,25 q=0,76 | +2,8% [-0,5, +6,2] p=0,05 q=0,23 | -0,3% [-1,2, +0,5] p=0,77 q=1,00 | -0,9% [-2,8, +1,1] p=0,80 q=0,93 |
| HAR+Lasso (ağırlıksız) | -2,2% [-5,0, +0,7] p=0,93 q=0,99 | -8,3% [-20,2, +3,6] p=0,91 q=0,92 | -0,5% [-1,5, +0,6] p=0,82 q=1,00 | -0,8% [-2,6, +1,0] p=0,81 q=0,93 |
| HAR+Lasso (kriz ağırlıklı, W=2) | -1,6% [-2,9, -0,2] p=0,99 q=0,99 | -2,9% [-8,0, +2,3] p=0,86 q=0,92 | -1,2% [-2,2, -0,3] p=0,99 q=1,00 | -1,4% [-3,3, +0,6] p=0,91 q=0,93 |
| HAR+ortak+DY (ağırlıksız) | -0,2% [-0,5, +0,1] p=0,89 q=0,99 | -0,4% [-1,0, +0,3] p=0,86 q=0,92 | -0,2% [-0,5, +0,2] p=0,82 q=1,00 | +0,4% [-0,3, +1,1] p=0,13 q=0,93 |
| HAR+ortak+DY (kriz ağırlıklı, W=2) | +0,1% [-1,3, +1,5] p=0,47 q=0,88 | +3,8% [-1,9, +9,5] p=0,10 q=0,23 | -1,0% [-1,6, -0,3] p=1,00 q=1,00 | -0,4% [-1,8, +1,0] p=0,71 q=0,93 |
| HAR+ortak+Lasso (ağırlıksız) | -0,0% [-0,2, +0,1] p=0,69 q=0,99 | +0,0% [-0,3, +0,3] p=0,45 q=0,75 | -0,0% [-0,2, +0,1] p=0,75 q=1,00 | -0,2% [-0,6, +0,2] p=0,78 q=0,93 |
| HAR+ortak+Lasso (kriz ağırlıklı, W=2) | +0,2% [-1,2, +1,7] p=0,38 q=0,81 | +4,1% [-1,9, +10,1] p=0,09 q=0,23 | -0,8% [-1,3, -0,3] p=1,00 q=1,00 | -0,9% [-2,0, +0,3] p=0,93 q=0,93 |
| HAR+ortak (ağırlıksız) | – | – | – | – |
| HAR+ortak (kriz ağırlıklı, W=2) | +0,3% [-1,1, +1,7] p=0,35 q=0,81 | +4,0% [-1,8, +9,9] p=0,09 q=0,23 | -0,8% [-1,2, -0,3] p=1,00 q=1,00 | -0,6% [-1,6, +0,3] p=0,89 q=0,93 |
| HAR (ağırlıksız) | -4,3% [-10,1, +1,4] p=0,93 q=0,99 | -17,6% [-42,4, +7,2] p=0,92 q=0,92 | -0,7% [-2,3, +0,9] p=0,81 q=1,00 | -0,7% [-3,4, +2,0] p=0,69 q=0,93 |
| HAR (kriz ağırlıklı, W=2) | -3,8% [-8,1, +0,5] p=0,96 q=0,99 | -12,3% [-30,7, +6,1] p=0,90 q=0,92 | -1,4% [-2,8, -0,0] p=0,98 q=1,00 | -1,2% [-3,7, +1,4] p=0,81 q=0,93 |
| PatchTST (ağırlıksız) | +1,6% [+0,3, +2,9] p=0,01 q=0,10 | +1,3% [-3,0, +5,6] p=0,27 q=0,52 | +1,7% [+0,6, +2,8] p=0,00 q=0,02 | +0,3% [-1,9, +2,6] p=0,39 q=0,93 |
| PatchTST (kriz ağırlıklı, W=3) | +1,2% [-2,2, +4,5] p=0,24 q=0,76 | +9,1% [-5,0, +23,3] p=0,11 q=0,23 | -1,0% [-2,3, +0,3] p=0,93 q=1,00 | -0,5% [-3,8, +2,8] p=0,63 q=0,93 |
| iTransformer (ağırlıksız) | +1,0% [+0,1, +1,9] p=0,01 q=0,11 | +1,7% [-0,4, +3,9] p=0,06 q=0,23 | +0,8% [-0,2, +1,8] p=0,06 q=0,43 | -0,6% [-2,7, +1,5] p=0,71 q=0,93 |
| iTransformer (kriz ağırlıklı, W=2) | +1,0% [-0,8, +2,8] p=0,14 q=0,72 | +5,2% [-2,0, +12,4] p=0,08 q=0,23 | -0,2% [-1,2, +0,8] p=0,64 q=1,00 | -0,5% [-2,7, +1,7] p=0,66 q=0,93 |


**MSE: iyileşme, kendi ağırlıksız haline göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+DY (ağırlıksız) | – | – | – | – |
| HAR+DY (kriz ağırlıklı, W=2) | +0,5% [-1,0, +2,0] p=0,25 q=0,48 | +4,4% [-1,8, +10,5] p=0,09 q=0,10 | -0,6% [-1,0, -0,1] p=0,99 q=1,00 | -0,5% [-1,5, +0,4] p=0,85 q=0,94 |
| HAR+Lasso (ağırlıksız) | – | – | – | – |
| HAR+Lasso (kriz ağırlıklı, W=2) | +0,6% [-1,1, +2,2] p=0,25 q=0,48 | +5,0% [-1,6, +11,6] p=0,07 q=0,10 | -0,7% [-1,3, -0,2] p=1,00 q=1,00 | -0,6% [-1,7, +0,6] p=0,83 q=0,94 |
| HAR+ortak+DY (ağırlıksız) | – | – | – | – |
| HAR+ortak+DY (kriz ağırlıklı, W=2) | +0,3% [-1,1, +1,7] p=0,36 q=0,48 | +4,1% [-1,8, +10,0] p=0,09 q=0,10 | -0,8% [-1,3, -0,3] p=1,00 q=1,00 | -0,8% [-1,8, +0,2] p=0,94 q=0,94 |
| HAR+ortak+Lasso (ağırlıksız) | – | – | – | – |
| HAR+ortak+Lasso (kriz ağırlıklı, W=2) | +0,3% [-1,1, +1,6] p=0,36 q=0,48 | +4,1% [-1,7, +9,9] p=0,09 q=0,10 | -0,8% [-1,3, -0,3] p=1,00 q=1,00 | -0,7% [-1,7, +0,3] p=0,92 q=0,94 |
| HAR+ortak (ağırlıksız) | – | – | – | – |
| HAR+ortak (kriz ağırlıklı, W=2) | +0,3% [-1,1, +1,7] p=0,35 q=0,48 | +4,0% [-1,8, +9,9] p=0,09 q=0,10 | -0,8% [-1,2, -0,3] p=1,00 q=1,00 | -0,6% [-1,6, +0,3] p=0,89 q=0,94 |
| HAR (ağırlıksız) | – | – | – | – |
| HAR (kriz ağırlıklı, W=2) | +0,5% [-1,0, +2,0] p=0,24 q=0,48 | +4,5% [-1,1, +10,0] p=0,06 q=0,10 | -0,7% [-1,2, -0,3] p=1,00 q=1,00 | -0,5% [-1,4, +0,4] p=0,84 q=0,94 |
| PatchTST (ağırlıksız) | – | – | – | – |
| PatchTST (kriz ağırlıklı, W=3) | -0,4% [-3,2, +2,4] p=0,62 q=0,62 | +7,9% [-2,9, +18,7] p=0,08 q=0,10 | -2,7% [-4,3, -1,1] p=1,00 q=1,00 | -0,9% [-5,0, +3,2] p=0,66 q=0,94 |
| iTransformer (ağırlıksız) | – | – | – | – |
| iTransformer (kriz ağırlıklı, W=2) | -0,0% [-1,4, +1,3] p=0,52 q=0,59 | +3,5% [-2,1, +9,2] p=0,11 q=0,11 | -1,0% [-1,5, -0,5] p=1,00 q=1,00 | +0,2% [-1,0, +1,3] p=0,39 q=0,94 |


**QLIKE, ortalama hata (düşük iyi)**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+DY (ağırlıksız) | 0,435 | 0,766 | 0,3739 | 0,3709 |
| HAR+DY (kriz ağırlıklı, W=2) | 0,4263 | 0,6966 | 0,3763 | 0,3736 |
| HAR+Lasso (ağırlıksız) | 0,4537 | 0,8732 | 0,3762 | 0,3727 |
| HAR+Lasso (kriz ağırlıklı, W=2) | 0,443 | 0,7857 | 0,3797 | 0,3759 |
| HAR+ortak+DY (ağırlıksız) | 0,4339 | 0,745 | 0,3765 | 0,3714 |
| HAR+ortak+DY (kriz ağırlıklı, W=2) | 0,427 | 0,682 | 0,3799 | 0,3748 |
| HAR+ortak+Lasso (ağırlıksız) | 0,4322 | 0,7389 | 0,3755 | 0,3725 |
| HAR+ortak+Lasso (kriz ağırlıklı, W=2) | 0,4255 | 0,6782 | 0,3788 | 0,3757 |
| HAR+ortak (ağırlıksız) | 0,4323 | 0,7392 | 0,3756 | 0,3718 |
| HAR+ortak (kriz ağırlıklı, W=2) | 0,4255 | 0,6784 | 0,3788 | 0,3746 |
| HAR (ağırlıksız) | 0,4815 | 1,0436 | 0,3777 | 0,3703 |
| HAR (kriz ağırlıklı, W=2) | 0,4699 | 0,9486 | 0,3815 | 0,373 |
| PatchTST (ağırlıksız) | 0,4213 | 0,713 | 0,3674 | 0,3695 |
| PatchTST (kriz ağırlıklı, W=3) | 0,4137 | 0,5994 | 0,3794 | 0,3739 |
| iTransformer (ağırlıksız) | 0,426 | 0,7133 | 0,3729 | 0,3754 |
| iTransformer (kriz ağırlıklı, W=2) | 0,4214 | 0,6612 | 0,3771 | 0,375 |


**QLIKE: iyileşme, ağırlıksız HAR'a göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+DY (ağırlıksız) | +9,7% [-4,8, +24,1] p=0,10 q=0,14 | +26,6% [-14,2, +67,4] p=0,10 q=0,12 | +1,0% [-0,2, +2,2] p=0,05 q=0,39 | -0,2% [-2,7, +2,4] p=0,55 q=0,87 |
| HAR+DY (kriz ağırlıklı, W=2) | +11,5% [-6,7, +29,7] p=0,11 q=0,14 | +33,2% [-18,0, +84,5] p=0,10 q=0,12 | +0,4% [-1,1, +1,8] p=0,32 q=0,66 | -0,9% [-4,2, +2,4] p=0,70 q=0,87 |
| HAR+Lasso (ağırlıksız) | +5,8% [-3,3, +14,9] p=0,11 q=0,14 | +16,3% [-9,4, +42,1] p=0,11 q=0,12 | +0,4% [-0,4, +1,2] p=0,15 q=0,58 | -0,7% [-2,5, +1,2] p=0,76 q=0,87 |
| HAR+Lasso (kriz ağırlıklı, W=2) | +8,0% [-5,8, +21,7] p=0,13 q=0,14 | +24,7% [-14,0, +63,4] p=0,11 q=0,12 | -0,5% [-1,6, +0,5] p=0,84 q=0,90 | -1,5% [-4,1, +1,1] p=0,87 q=0,93 |
| HAR+ortak+DY (ağırlıksız) | +9,9% [-6,4, +26,1] p=0,12 q=0,14 | +28,6% [-17,3, +74,6] p=0,11 q=0,12 | +0,3% [-1,3, +1,9] p=0,35 q=0,66 | -0,3% [-3,6, +3,0] p=0,57 q=0,87 |
| HAR+ortak+DY (kriz ağırlıklı, W=2) | +11,3% [-8,3, +30,9] p=0,13 q=0,14 | +34,6% [-20,7, +90,0] p=0,11 q=0,12 | -0,6% [-2,5, +1,3] p=0,73 q=0,84 | -1,2% [-5,3, +2,9] p=0,72 q=0,87 |
| HAR+ortak+Lasso (ağırlıksız) | +10,2% [-6,2, +26,7] p=0,11 q=0,14 | +29,2% [-17,3, +75,7] p=0,11 q=0,12 | +0,6% [-1,1, +2,2] p=0,25 q=0,63 | -0,6% [-4,0, +2,7] p=0,64 q=0,87 |
| HAR+ortak+Lasso (kriz ağırlıklı, W=2) | +11,6% [-8,1, +31,4] p=0,12 q=0,14 | +35,0% [-20,7, +90,7] p=0,11 q=0,12 | -0,3% [-2,2, +1,6] p=0,62 q=0,80 | -1,5% [-5,6, +2,6] p=0,76 q=0,87 |
| HAR+ortak (ağırlıksız) | +10,2% [-6,2, +26,6] p=0,11 q=0,14 | +29,2% [-17,1, +75,5] p=0,11 q=0,12 | +0,6% [-1,1, +2,2] p=0,25 q=0,63 | -0,4% [-3,6, +2,8] p=0,60 q=0,87 |
| HAR+ortak (kriz ağırlıklı, W=2) | +11,6% [-8,1, +31,3] p=0,12 q=0,14 | +35,0% [-20,6, +90,6] p=0,11 q=0,12 | -0,3% [-2,2, +1,6] p=0,62 q=0,80 | -1,2% [-5,1, +2,8] p=0,72 q=0,87 |
| HAR (ağırlıksız) | – | – | – | – |
| HAR (kriz ağırlıklı, W=2) | +2,4% [-2,5, +7,3] p=0,17 q=0,17 | +9,1% [-4,7, +22,9] p=0,10 q=0,12 | -1,0% [-1,4, -0,6] p=1,00 q=1,00 | -0,7% [-1,6, +0,1] p=0,95 q=0,95 |
| PatchTST (ağırlıksız) | +12,5% [-6,2, +31,2] p=0,09 q=0,14 | +31,7% [-21,3, +84,6] p=0,12 q=0,12 | +2,7% [+0,6, +4,8] p=0,01 q=0,09 | +0,2% [-3,6, +4,0] p=0,46 q=0,87 |
| PatchTST (kriz ağırlıklı, W=3) | +14,1% [-10,1, +38,3] p=0,13 q=0,14 | +42,6% [-25,8, +110,9] p=0,11 q=0,12 | -0,5% [-2,9, +2,0] p=0,64 q=0,80 | -1,0% [-6,1, +4,1] p=0,64 q=0,87 |
| iTransformer (ağırlıksız) | +11,5% [-6,2, +29,3] p=0,10 q=0,14 | +31,6% [-18,5, +81,8] p=0,11 q=0,12 | +1,3% [-0,8, +3,3] p=0,11 q=0,56 | -1,4% [-5,7, +2,9] p=0,74 q=0,87 |
| iTransformer (kriz ağırlıklı, W=2) | +12,5% [-8,1, +33,1] p=0,12 q=0,14 | +36,6% [-21,4, +94,7] p=0,11 q=0,12 | +0,2% [-2,0, +2,3] p=0,44 q=0,74 | -1,3% [-6,0, +3,4] p=0,70 q=0,87 |


**QLIKE: iyileşme, ağırlıksız HAR+ortak'a göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+DY (ağırlıksız) | -0,6% [-2,9, +1,7] p=0,71 q=0,98 | -3,6% [-11,6, +4,4] p=0,81 q=0,94 | +0,5% [-0,4, +1,3] p=0,16 q=0,78 | +0,2% [-1,2, +1,7] p=0,38 q=0,97 |
| HAR+DY (kriz ağırlıklı, W=2) | +1,4% [-0,9, +3,6] p=0,11 q=0,44 | +5,8% [-1,8, +13,3] p=0,07 q=0,26 | -0,2% [-1,1, +0,7] p=0,68 q=1,00 | -0,5% [-2,1, +1,1] p=0,72 q=0,97 |
| HAR+Lasso (ağırlıksız) | -4,9% [-13,1, +3,2] p=0,88 q=0,98 | -18,1% [-47,2, +10,9] p=0,89 q=0,94 | -0,2% [-1,3, +1,0] p=0,60 q=1,00 | -0,3% [-2,2, +1,6] p=0,60 q=0,97 |
| HAR+Lasso (kriz ağırlıklı, W=2) | -2,5% [-5,6, +0,6] p=0,94 q=0,98 | -6,3% [-17,2, +4,6] p=0,87 q=0,94 | -1,1% [-2,2, -0,0] p=0,98 q=1,00 | -1,1% [-2,8, +0,6] p=0,89 q=0,97 |
| HAR+ortak+DY (ağırlıksız) | -0,4% [-0,8, -0,0] p=0,98 q=0,98 | -0,8% [-1,8, +0,2] p=0,94 q=0,94 | -0,2% [-0,6, +0,1] p=0,90 q=1,00 | +0,1% [-0,4, +0,6] p=0,34 q=0,97 |
| HAR+ortak+DY (kriz ağırlıklı, W=2) | +1,2% [-2,4, +4,8] p=0,26 q=0,48 | +7,7% [-5,2, +20,7] p=0,12 q=0,26 | -1,2% [-1,7, -0,6] p=1,00 q=1,00 | -0,8% [-2,1, +0,4] p=0,90 q=0,97 |
| HAR+ortak+Lasso (ağırlıksız) | +0,0% [-0,1, +0,2] p=0,41 q=0,69 | +0,0% [-0,4, +0,5] p=0,41 q=0,69 | +0,0% [-0,1, +0,2] p=0,46 q=1,00 | -0,2% [-0,6, +0,2] p=0,85 q=0,97 |
| HAR+ortak+Lasso (kriz ağırlıklı, W=2) | +1,6% [-2,2, +5,3] p=0,21 q=0,44 | +8,3% [-5,1, +21,6] p=0,12 q=0,26 | -0,9% [-1,3, -0,4] p=1,00 q=1,00 | -1,1% [-2,2, +0,1] p=0,97 q=0,97 |
| HAR+ortak (ağırlıksız) | – | – | – | – |
| HAR+ortak (kriz ağırlıklı, W=2) | +1,6% [-2,1, +5,3] p=0,20 q=0,44 | +8,2% [-5,0, +21,4] p=0,11 q=0,26 | -0,9% [-1,3, -0,5] p=1,00 q=1,00 | -0,8% [-1,7, +0,2] p=0,93 q=0,97 |
| HAR (ağırlıksız) | -11,4% [-29,7, +6,9] p=0,89 q=0,98 | -41,2% [-106,5, +24,2] p=0,89 q=0,94 | -0,6% [-2,2, +1,1] p=0,75 q=1,00 | +0,4% [-2,8, +3,6] p=0,40 q=0,97 |
| HAR (kriz ağırlıklı, W=2) | -8,7% [-21,5, +4,1] p=0,91 q=0,98 | -28,3% [-74,3, +17,7] p=0,88 q=0,94 | -1,6% [-3,1, -0,0] p=0,98 q=1,00 | -0,3% [-3,2, +2,6] p=0,58 q=0,97 |
| PatchTST (ağırlıksız) | +2,5% [-0,3, +5,4] p=0,04 q=0,37 | +3,5% [-6,4, +13,5] p=0,24 q=0,46 | +2,2% [+1,0, +3,4] p=0,00 q=0,00 | +0,6% [-1,7, +2,9] p=0,30 q=0,97 |
| PatchTST (kriz ağırlıklı, W=3) | +4,3% [-4,5, +13,1] p=0,17 q=0,44 | +18,9% [-12,4, +50,3] p=0,12 q=0,26 | -1,0% [-2,3, +0,3] p=0,94 q=1,00 | -0,6% [-3,9, +2,7] p=0,63 q=0,97 |
| iTransformer (ağırlıksız) | +1,5% [-0,3, +3,2] p=0,05 q=0,37 | +3,5% [-2,2, +9,2] p=0,12 q=0,26 | +0,7% [-0,4, +1,8] p=0,09 q=0,71 | -1,0% [-3,2, +1,2] p=0,81 q=0,97 |
| iTransformer (kriz ağırlıklı, W=2) | +2,5% [-2,2, +7,3] p=0,15 q=0,44 | +10,6% [-6,2, +27,3] p=0,11 q=0,26 | -0,4% [-1,4, +0,6] p=0,79 q=1,00 | -0,9% [-3,2, +1,4] p=0,77 q=0,97 |


**QLIKE: iyileşme, kendi ağırlıksız haline göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+DY (ağırlıksız) | – | – | – | – |
| HAR+DY (kriz ağırlıklı, W=2) | +2,0% [-2,1, +6,1] p=0,17 q=0,27 | +9,1% [-5,2, +23,3] p=0,11 q=0,11 | -0,7% [-1,1, -0,2] p=1,00 q=1,00 | -0,7% [-1,6, +0,2] p=0,94 q=0,97 |
| HAR+Lasso (ağırlıksız) | – | – | – | – |
| HAR+Lasso (kriz ağırlıklı, W=2) | +2,3% [-2,6, +7,2] p=0,18 q=0,27 | +10,0% [-5,5, +25,5] p=0,10 q=0,11 | -1,0% [-1,4, -0,5] p=1,00 q=1,00 | -0,8% [-1,9, +0,3] p=0,93 q=0,97 |
| HAR+ortak+DY (ağırlıksız) | – | – | – | – |
| HAR+ortak+DY (kriz ağırlıklı, W=2) | +1,6% [-2,2, +5,4] p=0,20 q=0,27 | +8,5% [-4,9, +21,8] p=0,11 q=0,11 | -0,9% [-1,3, -0,5] p=1,00 q=1,00 | -0,9% [-1,9, +0,0] p=0,97 q=0,97 |
| HAR+ortak+Lasso (ağırlıksız) | – | – | – | – |
| HAR+ortak+Lasso (kriz ağırlıklı, W=2) | +1,5% [-2,1, +5,2] p=0,20 q=0,27 | +8,2% [-4,9, +21,3] p=0,11 q=0,11 | -0,9% [-1,3, -0,5] p=1,00 q=1,00 | -0,9% [-1,8, +0,1] p=0,96 q=0,97 |
| HAR+ortak (ağırlıksız) | – | – | – | – |
| HAR+ortak (kriz ağırlıklı, W=2) | +1,6% [-2,1, +5,3] p=0,20 q=0,27 | +8,2% [-5,0, +21,4] p=0,11 q=0,11 | -0,9% [-1,3, -0,5] p=1,00 q=1,00 | -0,8% [-1,7, +0,2] p=0,93 q=0,97 |
| HAR (ağırlıksız) | – | – | – | – |
| HAR (kriz ağırlıklı, W=2) | +2,4% [-2,5, +7,3] p=0,17 q=0,27 | +9,1% [-4,7, +22,9] p=0,10 q=0,11 | -1,0% [-1,4, -0,6] p=1,00 q=1,00 | -0,7% [-1,6, +0,1] p=0,95 q=0,97 |
| PatchTST (ağırlıksız) | – | – | – | – |
| PatchTST (kriz ağırlıklı, W=3) | +1,8% [-4,8, +8,4] p=0,30 q=0,30 | +15,9% [-7,5, +39,3] p=0,09 q=0,11 | -3,3% [-4,8, -1,8] p=1,00 q=1,00 | -1,2% [-5,3, +3,0] p=0,71 q=0,97 |
| iTransformer (ağırlıksız) | – | – | – | – |
| iTransformer (kriz ağırlıklı, W=2) | +1,1% [-2,1, +4,3] p=0,26 q=0,29 | +7,3% [-4,4, +19,0] p=0,11 q=0,11 | -1,1% [-1,6, -0,7] p=1,00 q=1,00 | +0,1% [-1,0, +1,2] p=0,42 q=0,97 |


### ana · girdi=ham · haftalik (h=1) · HAR gecikmesi 1/4/13 (2 haftalıkta eşdeğer dönem sayıları) · ayrım 2015


**MSE, ortalama hata (düşük iyi)**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+DY (ağırlıksız) | 0,8492 | 1,1918 | 0,7859 | 0,8052 |
| HAR+DY (kriz ağırlıklı, W=5) | 0,8442 | 1,0852 | 0,7996 | 0,8196 |
| HAR+Lasso (ağırlıksız) | 0,8728 | 1,2541 | 0,8023 | 0,8261 |
| HAR+Lasso (kriz ağırlıklı, W=5) | 0,9337 | 1,219 | 0,881 | 0,9078 |
| HAR+ortak+DY (ağırlıksız) | 0,8519 | 1,1841 | 0,7905 | 0,8056 |
| HAR+ortak+DY (kriz ağırlıklı, W=5) | 0,8526 | 1,0865 | 0,8094 | 0,8224 |
| HAR+ortak+Lasso (ağırlıksız) | 0,8481 | 1,1729 | 0,7881 | 0,8035 |
| HAR+ortak+Lasso (kriz ağırlıklı, W=3) | 0,9022 | 1,2 | 0,8471 | 0,8712 |
| HAR+ortak (ağırlıksız) | 0,8478 | 1,1732 | 0,7877 | 0,8022 |
| HAR+ortak (kriz ağırlıklı, W=5) | 0,8486 | 1,0787 | 0,806 | 0,8197 |
| HAR (ağırlıksız) | 0,8846 | 1,3793 | 0,7932 | 0,8079 |
| HAR (kriz ağırlıklı, W=5) | 0,8793 | 1,243 | 0,8121 | 0,8226 |
| PatchTST (ağırlıksız) | 0,8322 | 1,1257 | 0,7779 | 0,8006 |
| PatchTST (kriz ağırlıklı, W=2) | 0,8442 | 1,0648 | 0,8035 | 0,8171 |
| iTransformer (ağırlıksız) | 0,8394 | 1,1551 | 0,7811 | 0,8034 |
| iTransformer (kriz ağırlıklı, W=2) | 0,8405 | 1,059 | 0,8001 | 0,8338 |


**MSE: iyileşme, ağırlıksız HAR'a göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+DY (ağırlıksız) | +4,0% [-0,7, +8,7] p=0,05 q=0,22 | +13,6% [-4,5, +31,6] p=0,07 q=0,12 | +0,9% [-0,3, +2,1] p=0,07 q=0,36 | +0,3% [-2,0, +2,7] p=0,39 q=1,00 |
| HAR+DY (kriz ağırlıklı, W=5) | +4,6% [-3,3, +12,4] p=0,13 q=0,23 | +21,3% [-8,4, +51,1] p=0,08 q=0,12 | -0,8% [-3,0, +1,4] p=0,77 q=1,00 | -1,4% [-5,9, +3,0] p=0,74 q=1,00 |
| HAR+Lasso (ağırlıksız) | +1,3% [-2,8, +5,5] p=0,27 q=0,33 | +9,1% [-6,8, +24,9] p=0,13 q=0,15 | -1,2% [-2,5, +0,2] p=0,95 q=1,00 | -2,3% [-5,6, +1,1] p=0,90 q=1,00 |
| HAR+Lasso (kriz ağırlıklı, W=5) | -5,6% [-13,0, +1,9] p=0,93 q=0,93 | +11,6% [-16,0, +39,2] p=0,21 q=0,21 | -11,1% [-14,3, -7,9] p=1,00 q=1,00 | -12,4% [-19,2, -5,5] p=1,00 q=1,00 |
| HAR+ortak+DY (ağırlıksız) | +3,7% [-1,7, +9,1] p=0,09 q=0,23 | +14,2% [-6,5, +34,8] p=0,09 q=0,12 | +0,3% [-1,2, +1,9] p=0,34 q=0,85 | +0,3% [-2,7, +3,2] p=0,42 q=1,00 |
| HAR+ortak+DY (kriz ağırlıklı, W=5) | +3,6% [-4,7, +11,9] p=0,20 q=0,27 | +21,2% [-10,2, +52,6] p=0,10 q=0,12 | -2,1% [-4,5, +0,4] p=0,95 q=1,00 | -1,8% [-6,6, +3,0] p=0,76 q=1,00 |
| HAR+ortak+Lasso (ağırlıksız) | +4,1% [-1,4, +9,7] p=0,07 q=0,22 | +15,0% [-6,3, +36,2] p=0,09 q=0,12 | +0,6% [-0,9, +2,2] p=0,21 q=0,64 | +0,5% [-2,3, +3,4] p=0,36 q=1,00 |
| HAR+ortak+Lasso (kriz ağırlıklı, W=3) | -2,0% [-9,4, +5,4] p=0,70 q=0,75 | +13,0% [-15,0, +41,0] p=0,18 q=0,20 | -6,8% [-9,5, -4,1] p=1,00 q=1,00 | -7,8% [-14,0, -1,7] p=0,99 q=1,00 |
| HAR+ortak (ağırlıksız) | +4,2% [-1,4, +9,7] p=0,07 q=0,22 | +14,9% [-6,1, +36,0] p=0,08 q=0,12 | +0,7% [-0,9, +2,2] p=0,19 q=0,64 | +0,7% [-2,0, +3,4] p=0,31 q=1,00 |
| HAR+ortak (kriz ağırlıklı, W=5) | +4,1% [-4,3, +12,4] p=0,17 q=0,26 | +21,8% [-10,0, +53,6] p=0,09 q=0,12 | -1,6% [-4,1, +0,9] p=0,90 q=1,00 | -1,5% [-6,1, +3,1] p=0,73 q=1,00 |
| HAR (ağırlıksız) | – | – | – | – |
| HAR (kriz ağırlıklı, W=5) | +0,6% [-2,9, +4,1] p=0,37 q=0,43 | +9,9% [-3,2, +23,0] p=0,07 q=0,12 | -2,4% [-3,5, -1,3] p=1,00 q=1,00 | -1,8% [-4,1, +0,4] p=0,94 q=1,00 |
| PatchTST (ağırlıksız) | +5,9% [-0,9, +12,8] p=0,05 q=0,22 | +18,4% [-7,9, +44,6] p=0,09 q=0,12 | +1,9% [+0,1, +3,8] p=0,02 q=0,32 | +0,9% [-2,2, +4,0] p=0,28 q=1,00 |
| PatchTST (kriz ağırlıklı, W=2) | +4,6% [-3,7, +12,8] p=0,14 q=0,23 | +22,8% [-8,1, +53,7] p=0,08 q=0,12 | -1,3% [-4,0, +1,4] p=0,83 q=1,00 | -1,1% [-6,8, +4,5] p=0,65 q=1,00 |
| iTransformer (ağırlıksız) | +5,1% [-0,7, +11,0] p=0,04 q=0,22 | +16,3% [-5,8, +38,3] p=0,08 q=0,12 | +1,5% [-0,4, +3,5] p=0,06 q=0,36 | +0,6% [-2,9, +4,0] p=0,38 q=1,00 |
| iTransformer (kriz ağırlıklı, W=2) | +5,0% [-4,0, +13,9] p=0,14 q=0,23 | +23,2% [-10,6, +57,1] p=0,09 q=0,12 | -0,9% [-3,7, +1,9] p=0,73 q=1,00 | -3,2% [-9,6, +3,2] p=0,83 q=1,00 |


**MSE: iyileşme, ağırlıksız HAR+ortak'a göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+DY (ağırlıksız) | -0,2% [-1,3, +0,9] p=0,61 q=1,00 | -1,6% [-5,5, +2,3] p=0,79 q=1,00 | +0,2% [-0,6, +1,1] p=0,30 q=1,00 | -0,4% [-1,9, +1,2] p=0,67 q=1,00 |
| HAR+DY (kriz ağırlıklı, W=5) | +0,4% [-2,2, +3,1] p=0,37 q=1,00 | +7,5% [-3,1, +18,1] p=0,09 q=0,26 | -1,5% [-2,7, -0,3] p=0,99 q=1,00 | -2,2% [-5,2, +0,8] p=0,92 q=1,00 |
| HAR+Lasso (ağırlıksız) | -2,9% [-4,8, -1,1] p=1,00 q=1,00 | -6,9% [-13,3, -0,5] p=0,98 q=1,00 | -1,9% [-3,2, -0,5] p=1,00 q=1,00 | -3,0% [-5,6, -0,3] p=0,98 q=1,00 |
| HAR+Lasso (kriz ağırlıklı, W=5) | -10,1% [-13,3, -7,0] p=1,00 q=1,00 | -3,9% [-12,6, +4,8] p=0,81 q=1,00 | -11,8% [-14,9, -8,7] p=1,00 q=1,00 | -13,2% [-19,5, -6,8] p=1,00 q=1,00 |
| HAR+ortak+DY (ağırlıksız) | -0,5% [-0,8, -0,2] p=1,00 q=1,00 | -0,9% [-1,6, -0,3] p=1,00 q=1,00 | -0,4% [-0,6, -0,1] p=0,99 q=1,00 | -0,4% [-0,8, -0,0] p=0,98 q=1,00 |
| HAR+ortak+DY (kriz ağırlıklı, W=5) | -0,6% [-3,5, +2,4] p=0,65 q=1,00 | +7,4% [-4,9, +19,7] p=0,12 q=0,26 | -2,8% [-3,9, -1,7] p=1,00 q=1,00 | -2,5% [-5,1, +0,1] p=0,97 q=1,00 |
| HAR+ortak+Lasso (ağırlıksız) | -0,0% [-0,2, +0,1] p=0,68 q=1,00 | +0,0% [-0,3, +0,3] p=0,45 q=0,85 | -0,0% [-0,2, +0,1] p=0,74 q=1,00 | -0,2% [-0,6, +0,2] p=0,78 q=1,00 |
| HAR+ortak+Lasso (kriz ağırlıklı, W=3) | -6,4% [-9,1, -3,7] p=1,00 q=1,00 | -2,3% [-11,1, +6,5] p=0,69 q=1,00 | -7,5% [-9,9, -5,2] p=1,00 q=1,00 | -8,6% [-13,8, -3,4] p=1,00 q=1,00 |
| HAR+ortak (ağırlıksız) | – | – | – | – |
| HAR+ortak (kriz ağırlıklı, W=5) | -0,1% [-3,1, +3,0] p=0,52 q=1,00 | +8,1% [-4,7, +20,8] p=0,11 q=0,26 | -2,3% [-3,4, -1,2] p=1,00 q=1,00 | -2,2% [-4,6, +0,2] p=0,96 q=1,00 |
| HAR (ağırlıksız) | -4,3% [-10,1, +1,4] p=0,93 q=1,00 | -17,6% [-42,4, +7,2] p=0,92 q=1,00 | -0,7% [-2,3, +0,9] p=0,81 q=1,00 | -0,7% [-3,4, +2,0] p=0,69 q=1,00 |
| HAR (kriz ağırlıklı, W=5) | -3,7% [-6,1, -1,3] p=1,00 q=1,00 | -6,0% [-15,8, +3,9] p=0,88 q=1,00 | -3,1% [-4,4, -1,8] p=1,00 q=1,00 | -2,5% [-5,3, +0,2] p=0,96 q=1,00 |
| PatchTST (ağırlıksız) | +1,8% [+0,3, +3,4] p=0,01 q=0,09 | +4,0% [-2,2, +10,3] p=0,11 q=0,26 | +1,2% [+0,3, +2,2] p=0,01 q=0,10 | +0,2% [-2,0, +2,4] p=0,43 q=1,00 |
| PatchTST (kriz ağırlıklı, W=2) | +0,4% [-2,6, +3,5] p=0,39 q=1,00 | +9,2% [-2,7, +21,1] p=0,07 q=0,26 | -2,0% [-3,7, -0,3] p=0,99 q=1,00 | -1,8% [-6,6, +2,9] p=0,78 q=1,00 |
| iTransformer (ağırlıksız) | +1,0% [+0,3, +1,7] p=0,00 q=0,05 | +1,5% [-0,1, +3,2] p=0,04 q=0,26 | +0,8% [+0,0, +1,7] p=0,02 q=0,16 | -0,1% [-1,9, +1,6] p=0,57 q=1,00 |
| iTransformer (kriz ağırlıklı, W=2) | +0,9% [-3,0, +4,7] p=0,33 q=1,00 | +9,7% [-5,8, +25,2] p=0,11 q=0,26 | -1,6% [-3,7, +0,5] p=0,93 q=1,00 | -3,9% [-9,6, +1,8] p=0,91 q=1,00 |


**MSE: iyileşme, kendi ağırlıksız haline göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+DY (ağırlıksız) | – | – | – | – |
| HAR+DY (kriz ağırlıklı, W=5) | +0,6% [-2,7, +3,9] p=0,36 q=0,85 | +8,9% [-4,7, +22,6] p=0,10 q=0,17 | -1,7% [-2,8, -0,7] p=1,00 q=1,00 | -1,8% [-4,1, +0,5] p=0,93 q=1,00 |
| HAR+Lasso (ağırlıksız) | – | – | – | – |
| HAR+Lasso (kriz ağırlıklı, W=5) | -7,0% [-10,5, -3,4] p=1,00 q=1,00 | +2,8% [-10,3, +15,9] p=0,34 q=0,39 | -9,8% [-12,0, -7,6] p=1,00 q=1,00 | -9,9% [-14,4, -5,4] p=1,00 q=1,00 |
| HAR+ortak+DY (ağırlıksız) | – | – | – | – |
| HAR+ortak+DY (kriz ağırlıklı, W=5) | -0,1% [-3,2, +3,0] p=0,52 q=0,85 | +8,2% [-4,5, +21,0] p=0,10 q=0,17 | -2,4% [-3,5, -1,3] p=1,00 q=1,00 | -2,1% [-4,6, +0,4] p=0,95 q=1,00 |
| HAR+ortak+Lasso (ağırlıksız) | – | – | – | – |
| HAR+ortak+Lasso (kriz ağırlıklı, W=3) | -6,4% [-9,0, -3,8] p=1,00 q=1,00 | -2,3% [-10,9, +6,3] p=0,70 q=0,70 | -7,5% [-9,8, -5,2] p=1,00 q=1,00 | -8,4% [-13,3, -3,6] p=1,00 q=1,00 |
| HAR+ortak (ağırlıksız) | – | – | – | – |
| HAR+ortak (kriz ağırlıklı, W=5) | -0,1% [-3,1, +3,0] p=0,52 q=0,85 | +8,1% [-4,7, +20,8] p=0,11 q=0,17 | -2,3% [-3,4, -1,2] p=1,00 q=1,00 | -2,2% [-4,6, +0,2] p=0,96 q=1,00 |
| HAR (ağırlıksız) | – | – | – | – |
| HAR (kriz ağırlıklı, W=5) | +0,6% [-2,9, +4,1] p=0,37 q=0,85 | +9,9% [-3,2, +23,0] p=0,07 q=0,17 | -2,4% [-3,5, -1,3] p=1,00 q=1,00 | -1,8% [-4,1, +0,4] p=0,94 q=1,00 |
| PatchTST (ağırlıksız) | – | – | – | – |
| PatchTST (kriz ağırlıklı, W=2) | -1,5% [-3,5, +0,6] p=0,91 q=1,00 | +5,4% [-1,2, +12,0] p=0,06 q=0,17 | -3,3% [-5,0, -1,5] p=1,00 q=1,00 | -2,1% [-6,8, +2,7] p=0,80 q=1,00 |
| iTransformer (ağırlıksız) | – | – | – | – |
| iTransformer (kriz ağırlıklı, W=2) | -0,1% [-3,6, +3,4] p=0,53 q=0,85 | +8,3% [-6,0, +22,7] p=0,13 q=0,17 | -2,4% [-4,1, -0,8] p=1,00 q=1,00 | -3,8% [-8,2, +0,7] p=0,95 q=1,00 |


**QLIKE, ortalama hata (düşük iyi)**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+DY (ağırlıksız) | 0,435 | 0,7661 | 0,3738 | 0,371 |
| HAR+DY (kriz ağırlıklı, W=5) | 0,419 | 0,6239 | 0,3811 | 0,3795 |
| HAR+Lasso (ağırlıksız) | 0,4509 | 0,8324 | 0,3804 | 0,3816 |
| HAR+Lasso (kriz ağırlıklı, W=5) | 0,474 | 0,7475 | 0,4234 | 0,4296 |
| HAR+ortak+DY (ağırlıksız) | 0,4349 | 0,7492 | 0,3768 | 0,3728 |
| HAR+ortak+DY (kriz ağırlıklı, W=5) | 0,4238 | 0,6229 | 0,387 | 0,3824 |
| HAR+ortak+Lasso (ağırlıksız) | 0,4322 | 0,7388 | 0,3755 | 0,3725 |
| HAR+ortak+Lasso (kriz ağırlıklı, W=3) | 0,4575 | 0,7365 | 0,406 | 0,4088 |
| HAR+ortak (ağırlıksız) | 0,4323 | 0,7392 | 0,3756 | 0,3718 |
| HAR+ortak (kriz ağırlıklı, W=5) | 0,4213 | 0,6164 | 0,3852 | 0,381 |
| HAR (ağırlıksız) | 0,4815 | 1,0436 | 0,3777 | 0,3703 |
| HAR (kriz ağırlıklı, W=5) | 0,4584 | 0,8331 | 0,3892 | 0,3794 |
| PatchTST (ağırlıksız) | 0,4179 | 0,6787 | 0,3697 | 0,3703 |
| PatchTST (kriz ağırlıklı, W=2) | 0,4189 | 0,6052 | 0,3845 | 0,3804 |
| iTransformer (ağırlıksız) | 0,4264 | 0,7168 | 0,3727 | 0,3732 |
| iTransformer (kriz ağırlıklı, W=2) | 0,4112 | 0,5837 | 0,3793 | 0,3884 |


**QLIKE: iyileşme, ağırlıksız HAR'a göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+DY (ağırlıksız) | +9,7% [-4,8, +24,1] p=0,10 q=0,20 | +26,6% [-14,2, +67,4] p=0,10 q=0,15 | +1,0% [-0,2, +2,2] p=0,05 q=0,38 | -0,2% [-2,7, +2,4] p=0,56 q=1,00 |
| HAR+DY (kriz ağırlıklı, W=5) | +13,0% [-9,3, +35,3] p=0,13 q=0,20 | +40,2% [-22,5, +103,0] p=0,11 q=0,15 | -0,9% [-2,8, +1,0] p=0,82 q=1,00 | -2,5% [-6,9, +1,9] p=0,86 q=1,00 |
| HAR+Lasso (ağırlıksız) | +6,4% [-6,0, +18,8] p=0,16 q=0,20 | +20,2% [-14,8, +55,3] p=0,13 q=0,15 | -0,7% [-2,2, +0,8] p=0,82 q=1,00 | -3,1% [-6,9, +0,8] p=0,94 q=1,00 |
| HAR+Lasso (kriz ağırlıklı, W=5) | +1,6% [-18,5, +21,7] p=0,44 q=0,44 | +28,4% [-28,3, +85,0] p=0,17 q=0,17 | -12,1% [-15,8, -8,4] p=1,00 q=1,00 | -16,0% [-23,4, -8,6] p=1,00 q=1,00 |
| HAR+ortak+DY (ağırlıksız) | +9,7% [-6,4, +25,8] p=0,12 q=0,20 | +28,2% [-17,3, +73,7] p=0,11 q=0,15 | +0,2% [-1,5, +1,9] p=0,40 q=1,00 | -0,7% [-4,0, +2,6] p=0,66 q=1,00 |
| HAR+ortak+DY (kriz ağırlıklı, W=5) | +12,0% [-11,1, +35,0] p=0,15 q=0,20 | +40,3% [-24,7, +105,3] p=0,11 q=0,15 | -2,5% [-4,9, -0,1] p=0,98 q=1,00 | -3,3% [-8,5, +1,9] p=0,89 q=1,00 |
| HAR+ortak+Lasso (ağırlıksız) | +10,2% [-6,2, +26,7] p=0,11 q=0,20 | +29,2% [-17,3, +75,7] p=0,11 q=0,15 | +0,6% [-1,1, +2,2] p=0,25 q=0,75 | -0,6% [-4,0, +2,7] p=0,64 q=1,00 |
| HAR+ortak+Lasso (kriz ağırlıklı, W=3) | +5,0% [-15,2, +25,2] p=0,31 q=0,34 | +29,4% [-27,8, +86,7] p=0,16 q=0,17 | -7,5% [-10,8, -4,2] p=1,00 q=1,00 | -10,4% [-17,2, -3,6] p=1,00 q=1,00 |
| HAR+ortak (ağırlıksız) | +10,2% [-6,2, +26,6] p=0,11 q=0,20 | +29,2% [-17,1, +75,5] p=0,11 q=0,15 | +0,6% [-1,1, +2,2] p=0,25 q=0,75 | -0,4% [-3,6, +2,8] p=0,60 q=1,00 |
| HAR+ortak (kriz ağırlıklı, W=5) | +12,5% [-10,8, +35,8] p=0,15 q=0,20 | +40,9% [-24,7, +106,6] p=0,11 q=0,15 | -2,0% [-4,4, +0,4] p=0,95 q=1,00 | -2,9% [-8,1, +2,3] p=0,86 q=1,00 |
| HAR (ağırlıksız) | – | – | – | – |
| HAR (kriz ağırlıklı, W=5) | +4,8% [-6,3, +16,0] p=0,20 q=0,23 | +20,2% [-11,1, +51,4] p=0,11 q=0,15 | -3,0% [-4,0, -2,1] p=1,00 q=1,00 | -2,5% [-4,6, -0,3] p=0,99 q=1,00 |
| PatchTST (ağırlıksız) | +13,2% [-6,9, +33,3] p=0,10 q=0,20 | +35,0% [-21,9, +91,9] p=0,12 q=0,15 | +2,1% [+0,0, +4,2] p=0,02 q=0,36 | -0,0% [-3,7, +3,7] p=0,50 q=1,00 |
| PatchTST (kriz ağırlıklı, W=2) | +13,0% [-10,3, +36,3] p=0,14 q=0,20 | +42,0% [-23,5, +107,5] p=0,11 q=0,15 | -1,8% [-4,4, +0,8] p=0,92 q=1,00 | -2,7% [-8,7, +3,3] p=0,81 q=1,00 |
| iTransformer (ağırlıksız) | +11,4% [-6,0, +28,9] p=0,10 q=0,20 | +31,3% [-18,0, +80,6] p=0,11 q=0,15 | +1,3% [-0,6, +3,2] p=0,09 q=0,46 | -0,8% [-4,9, +3,3] p=0,65 q=1,00 |
| iTransformer (kriz ağırlıklı, W=2) | +14,6% [-10,4, +39,6] p=0,13 q=0,20 | +44,1% [-26,5, +114,6] p=0,11 q=0,15 | -0,4% [-3,0, +2,2] p=0,63 q=1,00 | -4,9% [-12,1, +2,3] p=0,91 q=1,00 |


**QLIKE: iyileşme, ağırlıksız HAR+ortak'a göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+DY (ağırlıksız) | -0,6% [-2,9, +1,7] p=0,70 q=1,00 | -3,6% [-11,7, +4,4] p=0,81 q=0,98 | +0,5% [-0,4, +1,3] p=0,15 q=0,77 | +0,2% [-1,3, +1,7] p=0,39 q=1,00 |
| HAR+DY (kriz ağırlıklı, W=5) | +3,1% [-3,6, +9,8] p=0,18 q=0,65 | +15,6% [-8,1, +39,3] p=0,10 q=0,31 | -1,5% [-2,6, -0,4] p=1,00 q=1,00 | -2,1% [-4,5, +0,4] p=0,95 q=1,00 |
| HAR+Lasso (ağırlıksız) | -4,3% [-9,0, +0,4] p=0,96 q=1,00 | -12,6% [-28,8, +3,5] p=0,93 q=0,98 | -1,3% [-2,8, +0,2] p=0,95 q=1,00 | -2,6% [-5,4, +0,1] p=0,97 q=1,00 |
| HAR+Lasso (kriz ağırlıklı, W=5) | -9,6% [-14,8, -4,5] p=1,00 q=1,00 | -1,1% [-17,2, +15,0] p=0,55 q=0,83 | -12,7% [-16,4, -9,1] p=1,00 q=1,00 | -15,6% [-21,9, -9,3] p=1,00 q=1,00 |
| HAR+ortak+DY (ağırlıksız) | -0,6% [-1,1, -0,2] p=1,00 q=1,00 | -1,4% [-2,6, -0,1] p=0,98 q=0,98 | -0,3% [-0,7, +0,0] p=0,97 q=1,00 | -0,3% [-0,7, +0,1] p=0,93 q=1,00 |
| HAR+ortak+DY (kriz ağırlıklı, W=5) | +2,0% [-5,5, +9,4] p=0,30 q=0,65 | +15,7% [-10,9, +42,4] p=0,13 q=0,31 | -3,0% [-4,0, -2,1] p=1,00 q=1,00 | -2,9% [-5,3, -0,4] p=0,99 q=1,00 |
| HAR+ortak+Lasso (ağırlıksız) | +0,0% [-0,1, +0,2] p=0,39 q=0,73 | +0,1% [-0,4, +0,5] p=0,40 q=0,75 | +0,0% [-0,1, +0,2] p=0,44 q=1,00 | -0,2% [-0,6, +0,2] p=0,84 q=1,00 |
| HAR+ortak+Lasso (kriz ağırlıklı, W=3) | -5,8% [-10,7, -0,9] p=0,99 q=1,00 | +0,4% [-15,9, +16,6] p=0,48 q=0,80 | -8,1% [-11,1, -5,1] p=1,00 q=1,00 | -10,0% [-15,2, -4,7] p=1,00 q=1,00 |
| HAR+ortak (ağırlıksız) | – | – | – | – |
| HAR+ortak (kriz ağırlıklı, W=5) | +2,5% [-5,2, +10,3] p=0,26 q=0,65 | +16,6% [-10,9, +44,1] p=0,12 q=0,31 | -2,6% [-3,5, -1,6] p=1,00 q=1,00 | -2,5% [-4,9, -0,1] p=0,98 q=1,00 |
| HAR (ağırlıksız) | -11,4% [-29,7, +6,9] p=0,89 q=1,00 | -41,2% [-106,5, +24,2] p=0,89 q=0,98 | -0,6% [-2,2, +1,1] p=0,75 q=1,00 | +0,4% [-2,8, +3,6] p=0,40 q=1,00 |
| HAR (kriz ağırlıklı, W=5) | -6,0% [-12,1, -0,0] p=0,97 q=1,00 | -12,7% [-34,2, +8,8] p=0,87 q=0,98 | -3,6% [-5,2, -2,1] p=1,00 q=1,00 | -2,0% [-4,9, +0,9] p=0,91 q=1,00 |
| PatchTST (ağırlıksız) | +3,3% [-0,9, +7,6] p=0,06 q=0,47 | +8,2% [-7,0, +23,3] p=0,15 q=0,32 | +1,6% [+0,5, +2,6] p=0,00 q=0,04 | +0,4% [-1,8, +2,6] p=0,37 q=1,00 |
| PatchTST (kriz ağırlıklı, W=2) | +3,1% [-4,7, +10,9] p=0,22 q=0,65 | +18,1% [-9,4, +45,7] p=0,10 q=0,31 | -2,4% [-4,1, -0,6] p=1,00 q=1,00 | -2,3% [-6,9, +2,3] p=0,83 q=1,00 |
| iTransformer (ağırlıksız) | +1,4% [-0,0, +2,7] p=0,03 q=0,38 | +3,0% [-1,4, +7,5] p=0,09 q=0,31 | +0,8% [-0,1, +1,6] p=0,04 q=0,29 | -0,4% [-2,2, +1,4] p=0,67 q=1,00 |
| iTransformer (kriz ağırlıklı, W=2) | +4,9% [-4,9, +14,7] p=0,16 q=0,65 | +21,0% [-13,7, +55,7] p=0,12 q=0,31 | -1,0% [-2,9, +1,0] p=0,84 q=1,00 | -4,5% [-10,0, +1,0] p=0,94 q=1,00 |


**QLIKE: iyileşme, kendi ağırlıksız haline göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+DY (ağırlıksız) | – | – | – | – |
| HAR+DY (kriz ağırlıklı, W=5) | +3,7% [-5,0, +12,4] p=0,20 q=0,42 | +18,6% [-11,5, +48,6] p=0,12 q=0,17 | -1,9% [-2,9, -1,0] p=1,00 q=1,00 | -2,3% [-4,5, -0,1] p=0,98 q=1,00 |
| HAR+Lasso (ağırlıksız) | – | – | – | – |
| HAR+Lasso (kriz ağırlıklı, W=5) | -5,1% [-13,5, +3,3] p=0,88 q=0,99 | +10,2% [-17,1, +37,5] p=0,23 q=0,27 | -11,3% [-13,9, -8,7] p=1,00 q=1,00 | -12,6% [-17,0, -8,1] p=1,00 q=1,00 |
| HAR+ortak+DY (ağırlıksız) | – | – | – | – |
| HAR+ortak+DY (kriz ağırlıklı, W=5) | +2,6% [-5,2, +10,3] p=0,26 q=0,42 | +16,9% [-10,6, +44,3] p=0,12 q=0,17 | -2,7% [-3,7, -1,7] p=1,00 q=1,00 | -2,6% [-4,9, -0,2] p=0,98 q=1,00 |
| HAR+ortak+Lasso (ağırlıksız) | – | – | – | – |
| HAR+ortak+Lasso (kriz ağırlıklı, W=3) | -5,9% [-10,7, -1,1] p=0,99 q=0,99 | +0,3% [-15,6, +16,3] p=0,48 q=0,48 | -8,1% [-11,0, -5,2] p=1,00 q=1,00 | -9,7% [-14,7, -4,7] p=1,00 q=1,00 |
| HAR+ortak (ağırlıksız) | – | – | – | – |
| HAR+ortak (kriz ağırlıklı, W=5) | +2,5% [-5,2, +10,3] p=0,26 q=0,42 | +16,6% [-10,9, +44,1] p=0,12 q=0,17 | -2,6% [-3,5, -1,6] p=1,00 q=1,00 | -2,5% [-4,9, -0,1] p=0,98 q=1,00 |
| HAR (ağırlıksız) | – | – | – | – |
| HAR (kriz ağırlıklı, W=5) | +4,8% [-6,3, +16,0] p=0,20 q=0,42 | +20,2% [-11,1, +51,4] p=0,11 q=0,17 | -3,0% [-4,0, -2,1] p=1,00 q=1,00 | -2,5% [-4,6, -0,3] p=0,99 q=1,00 |
| PatchTST (ağırlıksız) | – | – | – | – |
| PatchTST (kriz ağırlıklı, W=2) | -0,3% [-4,5, +4,0] p=0,55 q=0,73 | +10,8% [-3,8, +25,4] p=0,08 q=0,17 | -4,0% [-5,8, -2,2] p=1,00 q=1,00 | -2,7% [-7,4, +1,9] p=0,87 q=1,00 |
| iTransformer (ağırlıksız) | – | – | – | – |
| iTransformer (kriz ağırlıklı, W=2) | +3,6% [-5,1, +12,2] p=0,21 q=0,42 | +18,6% [-12,7, +49,9] p=0,12 q=0,17 | -1,8% [-3,3, -0,3] p=0,99 q=1,00 | -4,1% [-8,5, +0,4] p=0,96 q=1,00 |


### ana · girdi=ham · haftalik (h=1) · HAR gecikmesi 1/4/52 (2 haftalıkta eşdeğer dönem sayıları) · ayrım 2012


**MSE, ortalama hata (düşük iyi)**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+DY (ağırlıksız) | 0,8414 | 1,1626 | 0,782 | 0,8106 |
| HAR+DY (kriz ağırlıklı, W=3) | 0,8396 | 1,097 | 0,7921 | 0,8206 |
| HAR+Lasso (ağırlıksız) | 0,8604 | 1,2311 | 0,7919 | 0,825 |
| HAR+Lasso (kriz ağırlıklı, W=3) | 0,8583 | 1,1416 | 0,8059 | 0,8393 |
| HAR+ortak+DY (ağırlıksız) | 0,8443 | 1,1596 | 0,786 | 0,8097 |
| HAR+ortak+DY (kriz ağırlıklı, W=2) | 0,8434 | 1,1203 | 0,7922 | 0,8154 |
| HAR+ortak+Lasso (ağırlıksız) | 0,8438 | 1,167 | 0,784 | 0,8142 |
| HAR+ortak+Lasso (kriz ağırlıklı, W=3) | 0,8442 | 1,1066 | 0,7957 | 0,8237 |
| HAR+ortak (ağırlıksız) | 0,8438 | 1,167 | 0,784 | 0,8142 |
| HAR+ortak (kriz ağırlıklı, W=3) | 0,8442 | 1,1066 | 0,7957 | 0,8237 |
| HAR (ağırlıksız) | 0,8808 | 1,3401 | 0,7959 | 0,824 |
| HAR (kriz ağırlıklı, W=2) | 0,8773 | 1,2791 | 0,8031 | 0,8307 |
| PatchTST (ağırlıksız) | 0,836 | 1,1567 | 0,7768 | 0,8087 |
| PatchTST (kriz ağırlıklı, W=2) | 0,8331 | 1,1173 | 0,7806 | 0,8036 |
| iTransformer (ağırlıksız) | 0,8393 | 1,1551 | 0,781 | 0,8095 |
| iTransformer (kriz ağırlıklı, W=2) | 0,8384 | 1,1146 | 0,7874 | 0,807 |


**MSE: iyileşme, ağırlıksız HAR'a göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+DY (ağırlıksız) | +4,5% [+0,5, +8,5] p=0,01 q=0,08 | +13,2% [-2,3, +28,7] p=0,05 q=0,08 | +1,7% [+0,7, +2,8] p=0,00 q=0,01 | +1,6% [-0,9, +4,2] p=0,11 q=0,46 |
| HAR+DY (kriz ağırlıklı, W=3) | +4,7% [-1,1, +10,4] p=0,06 q=0,08 | +18,1% [-3,9, +40,2] p=0,06 q=0,08 | +0,5% [-1,1, +2,1] p=0,28 q=0,42 | +0,4% [-3,1, +3,9] p=0,41 q=0,61 |
| HAR+Lasso (ağırlıksız) | +2,3% [-0,4, +5,0] p=0,05 q=0,08 | +8,1% [-2,2, +18,5] p=0,06 q=0,08 | +0,5% [-0,2, +1,2] p=0,09 q=0,17 | -0,1% [-1,5, +1,3] p=0,57 q=0,65 |
| HAR+Lasso (kriz ağırlıklı, W=3) | +2,6% [-2,2, +7,4] p=0,15 q=0,16 | +14,8% [-3,3, +32,9] p=0,06 q=0,08 | -1,3% [-2,8, +0,3] p=0,95 q=1,00 | -1,9% [-4,9, +1,2] p=0,88 q=0,93 |
| HAR+ortak+DY (ağırlıksız) | +4,1% [-0,6, +8,9] p=0,04 q=0,08 | +13,5% [-4,8, +31,7] p=0,08 q=0,08 | +1,2% [-0,4, +2,9] p=0,07 q=0,15 | +1,7% [-2,0, +5,4] p=0,18 q=0,46 |
| HAR+ortak+DY (kriz ağırlıklı, W=2) | +4,2% [-1,4, +9,9] p=0,07 q=0,10 | +16,4% [-5,5, +38,3] p=0,07 q=0,08 | +0,5% [-1,4, +2,4] p=0,32 q=0,43 | +1,0% [-2,7, +4,8] p=0,29 q=0,49 |
| HAR+ortak+Lasso (ağırlıksız) | +4,2% [-0,3, +8,8] p=0,04 q=0,08 | +12,9% [-4,7, +30,5] p=0,08 q=0,08 | +1,5% [-0,0, +3,0] p=0,03 q=0,07 | +1,2% [-2,2, +4,6] p=0,25 q=0,46 |
| HAR+ortak+Lasso (kriz ağırlıklı, W=3) | +4,2% [-2,0, +10,3] p=0,09 q=0,11 | +17,4% [-6,1, +40,9] p=0,08 q=0,08 | +0,0% [-2,0, +2,0] p=0,49 q=0,57 | +0,0% [-3,7, +3,8] p=0,49 q=0,62 |
| HAR+ortak (ağırlıksız) | +4,2% [-0,3, +8,8] p=0,04 q=0,08 | +12,9% [-4,7, +30,5] p=0,08 q=0,08 | +1,5% [-0,0, +3,0] p=0,03 q=0,07 | +1,2% [-2,2, +4,6] p=0,25 q=0,46 |
| HAR+ortak (kriz ağırlıklı, W=3) | +4,2% [-2,0, +10,3] p=0,09 q=0,11 | +17,4% [-6,1, +40,9] p=0,08 q=0,08 | +0,0% [-2,0, +2,0] p=0,49 q=0,57 | +0,0% [-3,7, +3,8] p=0,49 q=0,62 |
| HAR (ağırlıksız) | – | – | – | – |
| HAR (kriz ağırlıklı, W=2) | +0,4% [-1,0, +1,8] p=0,29 q=0,29 | +4,6% [-0,3, +9,4] p=0,03 q=0,08 | -0,9% [-1,5, -0,3] p=1,00 q=1,00 | -0,8% [-1,9, +0,2] p=0,93 q=0,93 |
| PatchTST (ağırlıksız) | +5,1% [+0,5, +9,7] p=0,02 q=0,08 | +13,7% [-3,8, +31,2] p=0,07 q=0,08 | +2,4% [+0,6, +4,2] p=0,00 q=0,03 | +1,8% [-2,0, +5,7] p=0,17 q=0,46 |
| PatchTST (kriz ağırlıklı, W=2) | +5,4% [-0,2, +11,0] p=0,03 q=0,08 | +16,6% [-4,9, +38,2] p=0,07 q=0,08 | +1,9% [+0,1, +3,8] p=0,02 q=0,07 | +2,5% [-1,0, +5,9] p=0,08 q=0,46 |
| iTransformer (ağırlıksız) | +4,7% [+0,3, +9,1] p=0,02 q=0,08 | +13,8% [-2,6, +30,2] p=0,05 q=0,08 | +1,9% [+0,1, +3,6] p=0,02 q=0,07 | +1,8% [-1,3, +4,9] p=0,14 q=0,46 |
| iTransformer (kriz ağırlıklı, W=2) | +4,8% [-0,6, +10,2] p=0,04 q=0,08 | +16,8% [-3,7, +37,4] p=0,06 q=0,08 | +1,1% [-1,0, +3,1] p=0,15 q=0,25 | +2,1% [-1,1, +5,3] p=0,11 q=0,46 |


**MSE: iyileşme, ağırlıksız HAR+ortak'a göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+DY (ağırlıksız) | +0,3% [-0,8, +1,3] p=0,30 q=0,69 | +0,4% [-2,9, +3,6] p=0,41 q=0,52 | +0,3% [-0,7, +1,2] p=0,30 q=1,00 | +0,4% [-1,6, +2,5] p=0,34 q=0,79 |
| HAR+DY (kriz ağırlıklı, W=3) | +0,5% [-1,2, +2,2] p=0,29 q=0,69 | +6,0% [-0,0, +12,0] p=0,03 q=0,13 | -1,0% [-2,2, +0,1] p=0,96 q=1,00 | -0,8% [-3,9, +2,3] p=0,69 q=0,93 |
| HAR+Lasso (ağırlıksız) | -2,0% [-4,1, +0,1] p=0,97 q=0,99 | -5,5% [-13,9, +3,0] p=0,90 q=0,92 | -1,0% [-2,2, +0,2] p=0,95 q=1,00 | -1,3% [-4,1, +1,5] p=0,82 q=0,93 |
| HAR+Lasso (kriz ağırlıklı, W=3) | -1,7% [-3,1, -0,3] p=0,99 q=0,99 | +2,2% [-0,7, +5,1] p=0,07 q=0,13 | -2,8% [-4,3, -1,3] p=1,00 q=1,00 | -3,1% [-7,3, +1,2] p=0,92 q=0,93 |
| HAR+ortak+DY (ağırlıksız) | -0,1% [-0,4, +0,3] p=0,65 q=0,91 | +0,6% [-0,2, +1,5] p=0,07 q=0,13 | -0,3% [-0,6, +0,1] p=0,93 q=1,00 | +0,6% [-0,1, +1,3] p=0,06 q=0,55 |
| HAR+ortak+DY (kriz ağırlıklı, W=2) | +0,0% [-1,3, +1,3] p=0,47 q=0,82 | +4,0% [-1,1, +9,1] p=0,07 q=0,13 | -1,0% [-1,7, -0,4] p=1,00 q=1,00 | -0,1% [-1,3, +1,0] p=0,59 q=0,93 |
| HAR+ortak+Lasso (ağırlıksız) | +0,0% [+nan, +nan] | +0,0% [+nan, +nan] | +0,0% [+nan, +nan] | +0,0% [+nan, +nan] |
| HAR+ortak+Lasso (kriz ağırlıklı, W=3) | -0,1% [-1,8, +1,7] p=0,52 q=0,82 | +5,2% [-1,9, +12,2] p=0,08 q=0,13 | -1,5% [-2,3, -0,7] p=1,00 q=1,00 | -1,2% [-2,7, +0,4] p=0,93 q=0,93 |
| HAR+ortak (ağırlıksız) | – | – | – | – |
| HAR+ortak (kriz ağırlıklı, W=3) | -0,1% [-1,8, +1,7] p=0,52 q=0,82 | +5,2% [-1,9, +12,2] p=0,08 q=0,13 | -1,5% [-2,3, -0,7] p=1,00 q=1,00 | -1,2% [-2,7, +0,4] p=0,93 q=0,93 |
| HAR (ağırlıksız) | -4,4% [-9,1, +0,4] p=0,96 q=0,99 | -14,8% [-35,1, +5,4] p=0,92 q=0,92 | -1,5% [-3,1, +0,0] p=0,97 q=1,00 | -1,2% [-4,6, +2,2] p=0,75 q=0,93 |
| HAR (kriz ağırlıklı, W=2) | -4,0% [-7,5, -0,5] p=0,99 q=0,99 | -9,6% [-24,5, +5,3] p=0,89 q=0,92 | -2,4% [-3,9, -0,9] p=1,00 q=1,00 | -2,0% [-5,8, +1,7] p=0,85 q=0,93 |
| PatchTST (ağırlıksız) | +0,9% [-0,1, +2,0] p=0,04 q=0,30 | +0,9% [-2,4, +4,2] p=0,30 q=0,42 | +0,9% [-0,0, +1,9] p=0,03 q=0,42 | +0,7% [-1,5, +2,9] p=0,28 q=0,77 |
| PatchTST (kriz ağırlıklı, W=2) | +1,3% [-0,1, +2,7] p=0,04 q=0,30 | +4,3% [-0,9, +9,4] p=0,06 q=0,13 | +0,4% [-0,5, +1,4] p=0,18 q=0,84 | +1,3% [-0,5, +3,1] p=0,08 q=0,55 |
| iTransformer (ağırlıksız) | +0,5% [-0,3, +1,3] p=0,10 q=0,48 | +1,0% [-1,7, +3,7] p=0,23 q=0,36 | +0,4% [-0,4, +1,1] p=0,15 q=0,84 | +0,6% [-1,0, +2,1] p=0,23 q=0,77 |
| iTransformer (kriz ağırlıklı, W=2) | +0,6% [-0,7, +1,9] p=0,17 q=0,59 | +4,5% [+0,2, +8,7] p=0,02 q=0,13 | -0,4% [-1,4, +0,5] p=0,81 q=1,00 | +0,9% [-0,6, +2,4] p=0,13 q=0,60 |


**MSE: iyileşme, kendi ağırlıksız haline göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+DY (ağırlıksız) | – | – | – | – |
| HAR+DY (kriz ağırlıklı, W=3) | +0,2% [-1,7, +2,1] p=0,41 q=0,52 | +5,6% [-2,0, +13,3] p=0,08 q=0,09 | -1,3% [-2,1, -0,5] p=1,00 q=1,00 | -1,2% [-2,8, +0,3] p=0,93 q=0,94 |
| HAR+Lasso (ağırlıksız) | – | – | – | – |
| HAR+Lasso (kriz ağırlıklı, W=3) | +0,2% [-2,0, +2,5] p=0,42 q=0,52 | +7,3% [-1,3, +15,8] p=0,05 q=0,09 | -1,8% [-2,7, -0,8] p=1,00 q=1,00 | -1,7% [-3,9, +0,4] p=0,94 q=0,94 |
| HAR+ortak+DY (ağırlıksız) | – | – | – | – |
| HAR+ortak+DY (kriz ağırlıklı, W=2) | +0,1% [-1,0, +1,2] p=0,42 q=0,52 | +3,4% [-1,0, +7,8] p=0,07 q=0,09 | -0,8% [-1,3, -0,3] p=1,00 q=1,00 | -0,7% [-1,7, +0,3] p=0,91 q=0,94 |
| HAR+ortak+Lasso (ağırlıksız) | – | – | – | – |
| HAR+ortak+Lasso (kriz ağırlıklı, W=3) | -0,1% [-1,8, +1,7] p=0,52 q=0,52 | +5,2% [-1,9, +12,2] p=0,08 q=0,09 | -1,5% [-2,3, -0,7] p=1,00 q=1,00 | -1,2% [-2,7, +0,4] p=0,93 q=0,94 |
| HAR+ortak (ağırlıksız) | – | – | – | – |
| HAR+ortak (kriz ağırlıklı, W=3) | -0,1% [-1,8, +1,7] p=0,52 q=0,52 | +5,2% [-1,9, +12,2] p=0,08 q=0,09 | -1,5% [-2,3, -0,7] p=1,00 q=1,00 | -1,2% [-2,7, +0,4] p=0,93 q=0,94 |
| HAR (ağırlıksız) | – | – | – | – |
| HAR (kriz ağırlıklı, W=2) | +0,4% [-1,0, +1,8] p=0,29 q=0,52 | +4,6% [-0,3, +9,4] p=0,03 q=0,09 | -0,9% [-1,5, -0,3] p=1,00 q=1,00 | -0,8% [-1,9, +0,2] p=0,93 q=0,94 |
| PatchTST (ağırlıksız) | – | – | – | – |
| PatchTST (kriz ağırlıklı, W=2) | +0,3% [-0,8, +1,5] p=0,29 q=0,52 | +3,4% [-1,6, +8,4] p=0,09 q=0,09 | -0,5% [-0,9, -0,1] p=0,99 q=1,00 | +0,6% [-0,2, +1,5] p=0,07 q=0,58 |
| iTransformer (ağırlıksız) | – | – | – | – |
| iTransformer (kriz ağırlıklı, W=2) | +0,1% [-1,1, +1,3] p=0,43 q=0,52 | +3,5% [-1,5, +8,5] p=0,09 q=0,09 | -0,8% [-1,3, -0,3] p=1,00 q=1,00 | +0,3% [-0,6, +1,2] p=0,26 q=0,94 |


**QLIKE, ortalama hata (düşük iyi)**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+DY (ağırlıksız) | 0,4257 | 0,7145 | 0,3723 | 0,3726 |
| HAR+DY (kriz ağırlıklı, W=3) | 0,4179 | 0,635 | 0,3778 | 0,3785 |
| HAR+Lasso (ağırlıksız) | 0,4414 | 0,7897 | 0,3771 | 0,38 |
| HAR+Lasso (kriz ağırlıklı, W=3) | 0,4319 | 0,6853 | 0,3851 | 0,3884 |
| HAR+ortak+DY (ağırlıksız) | 0,4259 | 0,7025 | 0,3748 | 0,3752 |
| HAR+ortak+DY (kriz ağırlıklı, W=2) | 0,4216 | 0,6568 | 0,3781 | 0,3784 |
| HAR+ortak+Lasso (ağırlıksız) | 0,4264 | 0,7122 | 0,3736 | 0,3765 |
| HAR+ortak+Lasso (kriz ağırlıklı, W=3) | 0,4206 | 0,6407 | 0,3799 | 0,3818 |
| HAR+ortak (ağırlıksız) | 0,4264 | 0,7122 | 0,3736 | 0,3765 |
| HAR+ortak (kriz ağırlıklı, W=3) | 0,4206 | 0,6407 | 0,3799 | 0,3818 |
| HAR (ağırlıksız) | 0,4659 | 0,9332 | 0,3796 | 0,3783 |
| HAR (kriz ağırlıklı, W=2) | 0,4578 | 0,8561 | 0,3842 | 0,3824 |
| PatchTST (ağırlıksız) | 0,4232 | 0,7189 | 0,3685 | 0,3742 |
| PatchTST (kriz ağırlıklı, W=2) | 0,4169 | 0,6673 | 0,3706 | 0,3711 |
| iTransformer (ağırlıksız) | 0,4252 | 0,7139 | 0,3718 | 0,3751 |
| iTransformer (kriz ağırlıklı, W=2) | 0,4201 | 0,6626 | 0,3753 | 0,374 |


**QLIKE: iyileşme, ağırlıksız HAR'a göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+DY (ağırlıksız) | +8,6% [-2,6, +19,8] p=0,07 q=0,14 | +23,4% [-10,6, +57,4] p=0,09 q=0,12 | +1,9% [+0,7, +3,2] p=0,00 q=0,02 | +1,5% [-1,3, +4,3] p=0,15 q=0,77 |
| HAR+DY (kriz ağırlıklı, W=3) | +10,3% [-5,3, +25,9] p=0,10 q=0,14 | +32,0% [-15,3, +79,2] p=0,09 q=0,12 | +0,5% [-1,1, +2,0] p=0,27 q=0,41 | -0,1% [-3,5, +3,4] p=0,51 q=0,77 |
| HAR+Lasso (ağırlıksız) | +5,2% [-2,5, +13,0] p=0,09 q=0,14 | +15,4% [-8,1, +38,8] p=0,10 q=0,12 | +0,7% [-0,1, +1,4] p=0,05 q=0,10 | -0,5% [-2,2, +1,2] p=0,70 q=0,81 |
| HAR+Lasso (kriz ağırlıklı, W=3) | +7,3% [-5,9, +20,4] p=0,14 q=0,15 | +26,6% [-13,3, +66,4] p=0,10 q=0,12 | -1,5% [-2,7, -0,3] p=0,99 q=1,00 | -2,7% [-5,3, -0,0] p=0,97 q=0,99 |
| HAR+ortak+DY (ağırlıksız) | +8,6% [-4,2, +21,4] p=0,09 q=0,14 | +24,7% [-14,3, +63,7] p=0,11 q=0,12 | +1,2% [-0,6, +3,0] p=0,09 q=0,16 | +0,8% [-3,5, +5,2] p=0,36 q=0,77 |
| HAR+ortak+DY (kriz ağırlıklı, W=2) | +9,5% [-5,7, +24,7] p=0,11 q=0,14 | +29,6% [-16,7, +75,9] p=0,11 q=0,12 | +0,4% [-1,5, +2,3] p=0,35 q=0,48 | -0,0% [-4,5, +4,4] p=0,51 q=0,77 |
| HAR+ortak+Lasso (ağırlıksız) | +8,5% [-3,9, +20,8] p=0,09 q=0,14 | +23,7% [-13,9, +61,3] p=0,11 q=0,12 | +1,6% [-0,2, +3,3] p=0,04 q=0,10 | +0,5% [-3,6, +4,5] p=0,41 q=0,77 |
| HAR+ortak+Lasso (kriz ağırlıklı, W=3) | +9,7% [-6,5, +25,9] p=0,12 q=0,14 | +31,3% [-18,0, +80,7] p=0,11 q=0,12 | -0,1% [-2,1, +1,9] p=0,53 q=0,62 | -0,9% [-5,4, +3,5] p=0,66 q=0,81 |
| HAR+ortak (ağırlıksız) | +8,5% [-3,9, +20,8] p=0,09 q=0,14 | +23,7% [-13,9, +61,3] p=0,11 q=0,12 | +1,6% [-0,2, +3,3] p=0,04 q=0,10 | +0,5% [-3,6, +4,5] p=0,41 q=0,77 |
| HAR+ortak (kriz ağırlıklı, W=3) | +9,7% [-6,5, +25,9] p=0,12 q=0,14 | +31,3% [-18,0, +80,7] p=0,11 q=0,12 | -0,1% [-2,1, +1,9] p=0,53 q=0,62 | -0,9% [-5,4, +3,5] p=0,66 q=0,81 |
| HAR (ağırlıksız) | – | – | – | – |
| HAR (kriz ağırlıklı, W=2) | +1,7% [-2,2, +5,6] p=0,19 q=0,19 | +8,3% [-3,4, +19,9] p=0,09 q=0,12 | -1,2% [-1,7, -0,7] p=1,00 q=1,00 | -1,1% [-2,0, -0,2] p=0,99 q=0,99 |
| PatchTST (ağırlıksız) | +9,2% [-3,2, +21,5] p=0,07 q=0,14 | +23,0% [-14,6, +60,5] p=0,12 q=0,12 | +2,9% [+0,7, +5,1] p=0,00 q=0,03 | +1,1% [-3,7, +5,8] p=0,33 q=0,77 |
| PatchTST (kriz ağırlıklı, W=2) | +10,5% [-4,5, +25,5] p=0,09 q=0,14 | +28,5% [-17,2, +74,2] p=0,11 q=0,12 | +2,3% [+0,1, +4,6] p=0,02 q=0,08 | +1,9% [-2,5, +6,3] p=0,20 q=0,77 |
| iTransformer (ağırlıksız) | +8,7% [-3,2, +20,6] p=0,08 q=0,14 | +23,5% [-12,6, +59,6] p=0,10 q=0,12 | +2,0% [+0,1, +3,9] p=0,02 q=0,08 | +0,8% [-2,9, +4,6] p=0,33 q=0,77 |
| iTransformer (kriz ağırlıklı, W=2) | +9,8% [-4,8, +24,4] p=0,09 q=0,14 | +29,0% [-15,3, +73,3] p=0,10 q=0,12 | +1,1% [-1,0, +3,3] p=0,15 q=0,26 | +1,1% [-2,8, +5,1] p=0,29 q=0,77 |


**QLIKE: iyileşme, ağırlıksız HAR+ortak'a göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+DY (ağırlıksız) | +0,2% [-1,5, +1,8] p=0,41 q=0,58 | -0,3% [-5,9, +5,2] p=0,55 q=0,76 | +0,4% [-0,6, +1,4] p=0,24 q=0,85 | +1,0% [-1,1, +3,2] p=0,17 q=0,61 |
| HAR+DY (kriz ağırlıklı, W=3) | +2,0% [-1,9, +5,9] p=0,16 q=0,53 | +10,8% [-2,6, +24,3] p=0,06 q=0,21 | -1,1% [-2,3, +0,1] p=0,97 q=1,00 | -0,5% [-3,3, +2,2] p=0,65 q=0,97 |
| HAR+Lasso (ağırlıksız) | -3,5% [-8,6, +1,6] p=0,91 q=0,94 | -10,9% [-29,5, +7,8] p=0,87 q=0,89 | -0,9% [-2,3, +0,4] p=0,91 q=1,00 | -0,9% [-3,9, +2,0] p=0,74 q=0,97 |
| HAR+Lasso (kriz ağırlıklı, W=3) | -1,3% [-3,1, +0,5] p=0,92 q=0,94 | +3,8% [-0,8, +8,4] p=0,06 q=0,21 | -3,1% [-4,6, -1,5] p=1,00 q=1,00 | -3,2% [-7,2, +0,8] p=0,94 q=0,97 |
| HAR+ortak+DY (ağırlıksız) | +0,1% [-0,5, +0,7] p=0,35 q=0,54 | +1,4% [-0,5, +3,3] p=0,08 q=0,21 | -0,3% [-0,6, -0,0] p=0,97 q=1,00 | +0,4% [-0,3, +1,0] p=0,13 q=0,61 |
| HAR+ortak+DY (kriz ağırlıklı, W=2) | +1,1% [-2,1, +4,4] p=0,24 q=0,53 | +7,8% [-3,8, +19,3] p=0,10 q=0,21 | -1,2% [-1,7, -0,7] p=1,00 q=1,00 | -0,5% [-1,5, +0,5] p=0,83 q=0,97 |
| HAR+ortak+Lasso (ağırlıksız) | +0,0% [+nan, +nan] | +0,0% [+nan, +nan] | +0,0% [+nan, +nan] | +0,0% [+nan, +nan] |
| HAR+ortak+Lasso (kriz ağırlıklı, W=3) | +1,4% [-2,9, +5,7] p=0,27 q=0,53 | +10,0% [-5,6, +25,6] p=0,11 q=0,21 | -1,7% [-2,3, -1,0] p=1,00 q=1,00 | -1,4% [-2,9, +0,0] p=0,97 q=0,97 |
| HAR+ortak (ağırlıksız) | – | – | – | – |
| HAR+ortak (kriz ağırlıklı, W=3) | +1,4% [-2,9, +5,7] p=0,27 q=0,53 | +10,0% [-5,6, +25,6] p=0,11 q=0,21 | -1,7% [-2,3, -1,0] p=1,00 q=1,00 | -1,4% [-2,9, +0,0] p=0,97 q=0,97 |
| HAR (ağırlıksız) | -9,3% [-22,7, +4,2] p=0,91 q=0,94 | -31,0% [-80,3, +18,3] p=0,89 q=0,89 | -1,6% [-3,3, +0,2] p=0,96 q=1,00 | -0,5% [-4,6, +3,6] p=0,59 q=0,97 |
| HAR (kriz ağırlıklı, W=2) | -7,4% [-16,7, +2,0] p=0,94 q=0,94 | -20,2% [-54,3, +13,9] p=0,88 q=0,89 | -2,8% [-4,7, -1,0] p=1,00 q=1,00 | -1,6% [-6,0, +2,8] p=0,76 q=0,97 |
| PatchTST (ağırlıksız) | +0,8% [-1,0, +2,5] p=0,20 q=0,53 | -1,0% [-6,9, +5,0] p=0,62 q=0,79 | +1,4% [+0,4, +2,4] p=0,00 q=0,05 | +0,6% [-1,9, +3,1] p=0,32 q=0,75 |
| PatchTST (kriz ağırlıklı, W=2) | +2,2% [-0,9, +5,4] p=0,08 q=0,53 | +6,3% [-5,0, +17,6] p=0,14 q=0,24 | +0,8% [-0,2, +1,8] p=0,05 q=0,37 | +1,4% [-0,4, +3,3] p=0,07 q=0,61 |
| iTransformer (ağırlıksız) | +0,3% [-0,9, +1,5] p=0,32 q=0,54 | -0,2% [-4,5, +4,0] p=0,54 q=0,76 | +0,5% [-0,3, +1,2] p=0,11 q=0,51 | +0,4% [-1,0, +1,8] p=0,30 q=0,75 |
| iTransformer (kriz ağırlıklı, W=2) | +1,5% [-1,2, +4,2] p=0,14 q=0,53 | +7,0% [-2,5, +16,4] p=0,08 q=0,21 | -0,4% [-1,4, +0,5] p=0,82 q=1,00 | +0,7% [-0,7, +2,0] p=0,17 q=0,61 |


**QLIKE: iyileşme, kendi ağırlıksız haline göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+DY (ağırlıksız) | – | – | – | – |
| HAR+DY (kriz ağırlıklı, W=3) | +1,8% [-3,0, +6,7] p=0,23 q=0,27 | +11,1% [-6,2, +28,5] p=0,11 q=0,11 | -1,5% [-2,2, -0,8] p=1,00 q=1,00 | -1,6% [-3,0, -0,2] p=0,98 q=0,99 |
| HAR+Lasso (ağırlıksız) | – | – | – | – |
| HAR+Lasso (kriz ağırlıklı, W=3) | +2,1% [-3,7, +7,9] p=0,23 q=0,27 | +13,2% [-6,2, +32,7] p=0,09 q=0,11 | -2,1% [-2,9, -1,3] p=1,00 q=1,00 | -2,2% [-4,1, -0,3] p=0,99 q=0,99 |
| HAR+ortak+DY (ağırlıksız) | – | – | – | – |
| HAR+ortak+DY (kriz ağırlıklı, W=2) | +1,0% [-1,7, +3,7] p=0,23 q=0,27 | +6,5% [-3,3, +16,3] p=0,10 q=0,11 | -0,9% [-1,3, -0,4] p=1,00 q=1,00 | -0,9% [-1,8, +0,1] p=0,96 q=0,99 |
| HAR+ortak+Lasso (ağırlıksız) | – | – | – | – |
| HAR+ortak+Lasso (kriz ağırlıklı, W=3) | +1,4% [-2,9, +5,7] p=0,27 q=0,27 | +10,0% [-5,6, +25,6] p=0,11 q=0,11 | -1,7% [-2,3, -1,0] p=1,00 q=1,00 | -1,4% [-2,9, +0,0] p=0,97 q=0,99 |
| HAR+ortak (ağırlıksız) | – | – | – | – |
| HAR+ortak (kriz ağırlıklı, W=3) | +1,4% [-2,9, +5,7] p=0,27 q=0,27 | +10,0% [-5,6, +25,6] p=0,11 q=0,11 | -1,7% [-2,3, -1,0] p=1,00 q=1,00 | -1,4% [-2,9, +0,0] p=0,97 q=0,99 |
| HAR (ağırlıksız) | – | – | – | – |
| HAR (kriz ağırlıklı, W=2) | +1,7% [-2,2, +5,6] p=0,19 q=0,27 | +8,3% [-3,4, +19,9] p=0,09 q=0,11 | -1,2% [-1,7, -0,7] p=1,00 q=1,00 | -1,1% [-2,0, -0,2] p=0,99 q=0,99 |
| PatchTST (ağırlıksız) | – | – | – | – |
| PatchTST (kriz ağırlıklı, W=2) | +1,5% [-1,6, +4,6] p=0,17 q=0,27 | +7,2% [-3,9, +18,2] p=0,10 q=0,11 | -0,6% [-1,0, -0,2] p=1,00 q=1,00 | +0,8% [-0,2, +1,9] p=0,06 q=0,52 |
| iTransformer (ağırlıksız) | – | – | – | – |
| iTransformer (kriz ağırlıklı, W=2) | +1,2% [-1,9, +4,2] p=0,22 q=0,27 | +7,2% [-3,8, +18,2] p=0,10 q=0,11 | -0,9% [-1,4, -0,5] p=1,00 q=1,00 | +0,3% [-0,6, +1,1] p=0,25 q=0,99 |


### ana · girdi=ham · haftalik (h=1) · HAR gecikmesi 1/4/52 (2 haftalıkta eşdeğer dönem sayıları) · ayrım 2015


**MSE, ortalama hata (düşük iyi)**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+DY (ağırlıksız) | 0,8413 | 1,1624 | 0,782 | 0,8106 |
| HAR+DY (kriz ağırlıklı, W=5) | 0,8425 | 1,0755 | 0,7995 | 0,8286 |
| HAR+Lasso (ağırlıksız) | 0,8604 | 1,2306 | 0,792 | 0,8251 |
| HAR+Lasso (kriz ağırlıklı, W=5) | 0,8827 | 1,1327 | 0,8365 | 0,8724 |
| HAR+ortak+DY (ağırlıksız) | 0,8443 | 1,1603 | 0,786 | 0,8102 |
| HAR+ortak+DY (kriz ağırlıklı, W=5) | 0,8505 | 1,0855 | 0,8071 | 0,8312 |
| HAR+ortak+Lasso (ağırlıksız) | 0,8438 | 1,167 | 0,784 | 0,8142 |
| HAR+ortak+Lasso (kriz ağırlıklı, W=3) | 0,8986 | 1,1995 | 0,843 | 0,8753 |
| HAR+ortak (ağırlıksız) | 0,8438 | 1,167 | 0,784 | 0,8142 |
| HAR+ortak (kriz ağırlıklı, W=5) | 0,8485 | 1,0881 | 0,8042 | 0,8319 |
| HAR (ağırlıksız) | 0,8808 | 1,3401 | 0,7959 | 0,824 |
| HAR (kriz ağırlıklı, W=5) | 0,8811 | 1,2119 | 0,82 | 0,8464 |
| PatchTST (ağırlıksız) | 0,8397 | 1,181 | 0,7766 | 0,8116 |
| PatchTST (kriz ağırlıklı, W=2) | 0,8425 | 1,0982 | 0,7953 | 0,811 |
| iTransformer (ağırlıksız) | 0,8384 | 1,1383 | 0,783 | 0,8191 |
| iTransformer (kriz ağırlıklı, W=5) | 0,845 | 1,0774 | 0,8021 | 0,8327 |


**MSE: iyileşme, ağırlıksız HAR'a göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+DY (ağırlıksız) | +4,5% [+0,5, +8,5] p=0,01 q=0,10 | +13,3% [-2,2, +28,8] p=0,05 q=0,10 | +1,8% [+0,7, +2,8] p=0,00 q=0,01 | +1,6% [-0,9, +4,2] p=0,11 q=0,66 |
| HAR+DY (kriz ağırlıklı, W=5) | +4,3% [-2,1, +10,8] p=0,09 q=0,16 | +19,7% [-4,9, +44,4] p=0,06 q=0,10 | -0,4% [-2,4, +1,5] p=0,68 q=1,00 | -0,6% [-4,7, +3,6] p=0,60 q=0,88 |
| HAR+Lasso (ağırlıksız) | +2,3% [-0,4, +5,0] p=0,05 q=0,10 | +8,2% [-2,2, +18,5] p=0,06 q=0,10 | +0,5% [-0,3, +1,2] p=0,10 q=0,21 | -0,1% [-1,5, +1,3] p=0,57 q=0,88 |
| HAR+Lasso (kriz ağırlıklı, W=5) | -0,2% [-6,2, +5,8] p=0,53 q=0,57 | +15,5% [-7,0, +38,0] p=0,09 q=0,10 | -5,1% [-7,4, -2,8] p=1,00 q=1,00 | -5,9% [-10,9, -0,8] p=0,99 q=0,99 |
| HAR+ortak+DY (ağırlıksız) | +4,1% [-0,6, +8,9] p=0,04 q=0,10 | +13,4% [-4,8, +31,7] p=0,08 q=0,10 | +1,2% [-0,4, +2,9] p=0,07 q=0,17 | +1,7% [-2,1, +5,4] p=0,19 q=0,66 |
| HAR+ortak+DY (kriz ağırlıklı, W=5) | +3,4% [-3,4, +10,3] p=0,16 q=0,20 | +19,0% [-7,1, +45,1] p=0,08 q=0,10 | -1,4% [-3,8, +1,0] p=0,88 q=1,00 | -0,9% [-5,2, +3,4] p=0,65 q=0,88 |
| HAR+ortak+Lasso (ağırlıksız) | +4,2% [-0,3, +8,8] p=0,04 q=0,10 | +12,9% [-4,7, +30,5] p=0,08 q=0,10 | +1,5% [-0,0, +3,0] p=0,03 q=0,10 | +1,2% [-2,2, +4,6] p=0,25 q=0,66 |
| HAR+ortak+Lasso (kriz ağırlıklı, W=3) | -2,0% [-7,8, +3,7] p=0,75 q=0,75 | +10,5% [-11,4, +32,3] p=0,18 q=0,18 | -5,9% [-8,3, -3,5] p=1,00 q=1,00 | -6,2% [-11,6, -0,9] p=0,99 q=0,99 |
| HAR+ortak (ağırlıksız) | +4,2% [-0,3, +8,8] p=0,04 q=0,10 | +12,9% [-4,7, +30,5] p=0,08 q=0,10 | +1,5% [-0,0, +3,0] p=0,03 q=0,10 | +1,2% [-2,2, +4,6] p=0,25 q=0,66 |
| HAR+ortak (kriz ağırlıklı, W=5) | +3,7% [-3,1, +10,4] p=0,14 q=0,20 | +18,8% [-7,0, +44,6] p=0,08 q=0,10 | -1,0% [-3,3, +1,2] p=0,81 q=1,00 | -1,0% [-5,1, +3,2] p=0,67 q=0,88 |
| HAR (ağırlıksız) | – | – | – | – |
| HAR (kriz ağırlıklı, W=5) | -0,0% [-3,1, +3,1] p=0,51 q=0,57 | +9,6% [-1,4, +20,5] p=0,05 q=0,10 | -3,0% [-4,4, -1,6] p=1,00 q=1,00 | -2,7% [-5,3, -0,1] p=0,98 q=0,99 |
| PatchTST (ağırlıksız) | +4,7% [+0,4, +8,9] p=0,02 q=0,10 | +11,9% [-4,1, +27,9] p=0,08 q=0,10 | +2,4% [+0,6, +4,3] p=0,01 q=0,04 | +1,5% [-3,1, +6,1] p=0,26 q=0,66 |
| PatchTST (kriz ağırlıklı, W=2) | +4,3% [-1,7, +10,4] p=0,08 q=0,15 | +18,0% [-5,0, +41,1] p=0,06 q=0,10 | +0,1% [-2,1, +2,2] p=0,47 q=0,88 | +1,6% [-1,1, +4,3] p=0,13 q=0,66 |
| iTransformer (ağırlıksız) | +4,8% [+0,1, +9,6] p=0,02 q=0,10 | +15,1% [-2,9, +33,1] p=0,05 q=0,10 | +1,6% [-0,1, +3,4] p=0,04 q=0,11 | +0,6% [-2,5, +3,7] p=0,36 q=0,76 |
| iTransformer (kriz ağırlıklı, W=5) | +4,1% [-3,1, +11,2] p=0,13 q=0,20 | +19,6% [-7,8, +47,0] p=0,08 q=0,10 | -0,8% [-3,3, +1,8] p=0,73 q=1,00 | -1,1% [-5,0, +2,8] p=0,70 q=0,88 |


**MSE: iyileşme, ağırlıksız HAR+ortak'a göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+DY (ağırlıksız) | +0,3% [-0,8, +1,3] p=0,29 q=1,00 | +0,4% [-2,8, +3,6] p=0,41 q=0,63 | +0,3% [-0,7, +1,2] p=0,30 q=1,00 | +0,4% [-1,7, +2,6] p=0,34 q=1,00 |
| HAR+DY (kriz ağırlıklı, W=5) | +0,1% [-2,3, +2,6] p=0,45 q=1,00 | +7,8% [-1,1, +16,8] p=0,05 q=0,21 | -2,0% [-3,3, -0,6] p=1,00 q=1,00 | -1,8% [-5,5, +2,0] p=0,82 q=1,00 |
| HAR+Lasso (ağırlıksız) | -2,0% [-4,1, +0,1] p=0,97 q=1,00 | -5,5% [-13,9, +3,0] p=0,90 q=0,92 | -1,0% [-2,2, +0,2] p=0,95 q=1,00 | -1,3% [-4,1, +1,5] p=0,82 q=1,00 |
| HAR+Lasso (kriz ağırlıklı, W=5) | -4,6% [-7,0, -2,2] p=1,00 q=1,00 | +2,9% [-3,5, +9,4] p=0,19 q=0,33 | -6,7% [-9,0, -4,4] p=1,00 q=1,00 | -7,1% [-12,9, -1,3] p=0,99 q=1,00 |
| HAR+ortak+DY (ağırlıksız) | -0,1% [-0,4, +0,3] p=0,66 q=1,00 | +0,6% [-0,3, +1,4] p=0,09 q=0,21 | -0,2% [-0,6, +0,1] p=0,92 q=1,00 | +0,5% [-0,2, +1,2] p=0,09 q=1,00 |
| HAR+ortak+DY (kriz ağırlıklı, W=5) | -0,8% [-3,4, +1,8] p=0,73 q=1,00 | +7,0% [-3,1, +17,1] p=0,09 q=0,21 | -2,9% [-4,2, -1,7] p=1,00 q=1,00 | -2,1% [-4,6, +0,4] p=0,95 q=1,00 |
| HAR+ortak+Lasso (ağırlıksız) | +0,0% [+nan, +nan] | +0,0% [+nan, +nan] | +0,0% [+nan, +nan] | +0,0% [+nan, +nan] |
| HAR+ortak+Lasso (kriz ağırlıklı, W=3) | -6,5% [-8,8, -4,2] p=1,00 q=1,00 | -2,8% [-8,6, +3,0] p=0,82 q=0,92 | -7,5% [-9,9, -5,2] p=1,00 q=1,00 | -7,5% [-12,5, -2,5] p=1,00 q=1,00 |
| HAR+ortak (ağırlıksız) | – | – | – | – |
| HAR+ortak (kriz ağırlıklı, W=5) | -0,6% [-3,0, +1,9] p=0,67 q=1,00 | +6,8% [-3,0, +16,5] p=0,09 q=0,21 | -2,6% [-3,7, -1,4] p=1,00 q=1,00 | -2,2% [-4,5, +0,2] p=0,96 q=1,00 |
| HAR (ağırlıksız) | -4,4% [-9,1, +0,4] p=0,96 q=1,00 | -14,8% [-35,1, +5,4] p=0,92 q=0,92 | -1,5% [-3,1, +0,0] p=0,97 q=1,00 | -1,2% [-4,6, +2,2] p=0,75 q=1,00 |
| HAR (kriz ağırlıklı, W=5) | -4,4% [-6,7, -2,1] p=1,00 q=1,00 | -3,8% [-12,4, +4,7] p=0,81 q=0,92 | -4,6% [-6,4, -2,8] p=1,00 q=1,00 | -4,0% [-8,6, +0,7] p=0,95 q=1,00 |
| PatchTST (ağırlıksız) | +0,5% [-0,9, +1,9] p=0,25 q=1,00 | -1,2% [-5,8, +3,4] p=0,70 q=0,92 | +0,9% [-0,3, +2,2] p=0,07 q=0,97 | +0,3% [-2,8, +3,4] p=0,42 q=1,00 |
| PatchTST (kriz ağırlıklı, W=2) | +0,1% [-1,8, +2,1] p=0,44 q=1,00 | +5,9% [-0,9, +12,7] p=0,05 q=0,21 | -1,4% [-2,7, -0,1] p=0,99 q=1,00 | +0,4% [-2,1, +2,9] p=0,38 q=1,00 |
| iTransformer (ağırlıksız) | +0,6% [-0,3, +1,6] p=0,10 q=1,00 | +2,5% [-0,4, +5,3] p=0,05 q=0,21 | +0,1% [-0,8, +1,1] p=0,39 q=1,00 | -0,6% [-2,9, +1,7] p=0,69 q=1,00 |
| iTransformer (kriz ağırlıklı, W=5) | -0,1% [-3,1, +2,8] p=0,54 q=1,00 | +7,7% [-4,1, +19,5] p=0,10 q=0,21 | -2,3% [-3,8, -0,8] p=1,00 q=1,00 | -2,3% [-4,9, +0,4] p=0,95 q=1,00 |


**MSE: iyileşme, kendi ağırlıksız haline göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+DY (ağırlıksız) | – | – | – | – |
| HAR+DY (kriz ağırlıklı, W=5) | -0,1% [-2,8, +2,5] p=0,54 q=0,97 | +7,5% [-3,3, +18,2] p=0,09 q=0,15 | -2,2% [-3,4, -1,1] p=1,00 q=1,00 | -2,2% [-4,6, +0,1] p=0,97 q=1,00 |
| HAR+Lasso (ağırlıksız) | – | – | – | – |
| HAR+Lasso (kriz ağırlıklı, W=5) | -2,6% [-6,1, +0,9] p=0,93 q=1,00 | +8,0% [-5,3, +21,2] p=0,12 q=0,16 | -5,6% [-7,4, -3,9] p=1,00 q=1,00 | -5,7% [-9,8, -1,6] p=1,00 q=1,00 |
| HAR+ortak+DY (ağırlıksız) | – | – | – | – |
| HAR+ortak+DY (kriz ağırlıklı, W=5) | -0,7% [-3,1, +1,6] p=0,73 q=0,97 | +6,4% [-2,9, +15,8] p=0,09 q=0,15 | -2,7% [-3,9, -1,5] p=1,00 q=1,00 | -2,6% [-5,1, -0,1] p=0,98 q=1,00 |
| HAR+ortak+Lasso (ağırlıksız) | – | – | – | – |
| HAR+ortak+Lasso (kriz ağırlıklı, W=3) | -6,5% [-8,8, -4,2] p=1,00 q=1,00 | -2,8% [-8,6, +3,0] p=0,82 q=0,82 | -7,5% [-9,9, -5,2] p=1,00 q=1,00 | -7,5% [-12,5, -2,5] p=1,00 q=1,00 |
| HAR+ortak (ağırlıksız) | – | – | – | – |
| HAR+ortak (kriz ağırlıklı, W=5) | -0,6% [-3,0, +1,9] p=0,67 q=0,97 | +6,8% [-3,0, +16,5] p=0,09 q=0,15 | -2,6% [-3,7, -1,4] p=1,00 q=1,00 | -2,2% [-4,5, +0,2] p=0,96 q=1,00 |
| HAR (ağırlıksız) | – | – | – | – |
| HAR (kriz ağırlıklı, W=5) | -0,0% [-3,1, +3,1] p=0,51 q=0,97 | +9,6% [-1,4, +20,5] p=0,05 q=0,15 | -3,0% [-4,4, -1,6] p=1,00 q=1,00 | -2,7% [-5,3, -0,1] p=0,98 q=1,00 |
| PatchTST (ağırlıksız) | – | – | – | – |
| PatchTST (kriz ağırlıklı, W=2) | -0,3% [-3,0, +2,3] p=0,60 q=0,97 | +7,0% [-2,2, +16,3] p=0,07 q=0,15 | -2,4% [-4,3, -0,5] p=0,99 q=1,00 | +0,1% [-4,7, +4,9] p=0,49 q=1,00 |
| iTransformer (ağırlıksız) | – | – | – | – |
| iTransformer (kriz ağırlıklı, W=5) | -0,8% [-3,5, +1,9] p=0,72 q=0,97 | +5,4% [-6,0, +16,7] p=0,18 q=0,21 | -2,4% [-3,7, -1,2] p=1,00 q=1,00 | -1,7% [-3,2, -0,2] p=0,98 q=1,00 |


**QLIKE, ortalama hata (düşük iyi)**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+DY (ağırlıksız) | 0,4256 | 0,7144 | 0,3723 | 0,3726 |
| HAR+DY (kriz ağırlıklı, W=5) | 0,4168 | 0,6079 | 0,3815 | 0,3829 |
| HAR+Lasso (ağırlıksız) | 0,4414 | 0,7892 | 0,3771 | 0,3801 |
| HAR+Lasso (kriz ağırlıklı, W=5) | 0,4411 | 0,6678 | 0,3992 | 0,4061 |
| HAR+ortak+DY (ağırlıksız) | 0,426 | 0,703 | 0,3749 | 0,3755 |
| HAR+ortak+DY (kriz ağırlıklı, W=5) | 0,4211 | 0,6136 | 0,3856 | 0,3869 |
| HAR+ortak+Lasso (ağırlıksız) | 0,4264 | 0,7122 | 0,3736 | 0,3765 |
| HAR+ortak+Lasso (kriz ağırlıklı, W=3) | 0,4544 | 0,7312 | 0,4032 | 0,4096 |
| HAR+ortak (ağırlıksız) | 0,4264 | 0,7122 | 0,3736 | 0,3765 |
| HAR+ortak (kriz ağırlıklı, W=5) | 0,4205 | 0,6173 | 0,3841 | 0,3861 |
| HAR (ağırlıksız) | 0,4659 | 0,9332 | 0,3796 | 0,3783 |
| HAR (kriz ağırlıklı, W=5) | 0,4523 | 0,7689 | 0,3938 | 0,3913 |
| PatchTST (ağırlıksız) | 0,4271 | 0,7479 | 0,3678 | 0,3749 |
| PatchTST (kriz ağırlıklı, W=2) | 0,4204 | 0,6417 | 0,3796 | 0,3763 |
| iTransformer (ağırlıksız) | 0,4204 | 0,6836 | 0,3718 | 0,3783 |
| iTransformer (kriz ağırlıklı, W=5) | 0,4142 | 0,5931 | 0,3812 | 0,3859 |


**QLIKE: iyileşme, ağırlıksız HAR'a göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+DY (ağırlıksız) | +8,6% [-2,6, +19,8] p=0,07 q=0,18 | +23,4% [-10,6, +57,5] p=0,09 q=0,14 | +1,9% [+0,7, +3,2] p=0,00 q=0,02 | +1,5% [-1,3, +4,3] p=0,15 q=1,00 |
| HAR+DY (kriz ağırlıklı, W=5) | +10,5% [-6,6, +27,7] p=0,12 q=0,18 | +34,9% [-17,3, +87,0] p=0,10 q=0,14 | -0,5% [-2,3, +1,2] p=0,71 q=1,00 | -1,2% [-5,1, +2,6] p=0,73 q=1,00 |
| HAR+Lasso (ağırlıksız) | +5,3% [-2,5, +13,0] p=0,09 q=0,18 | +15,4% [-8,1, +38,9] p=0,10 q=0,14 | +0,6% [-0,1, +1,4] p=0,05 q=0,13 | -0,5% [-2,2, +1,2] p=0,71 q=1,00 |
| HAR+Lasso (kriz ağırlıklı, W=5) | +5,3% [-10,2, +20,9] p=0,25 q=0,27 | +28,4% [-18,7, +75,6] p=0,12 q=0,14 | -5,2% [-7,2, -3,1] p=1,00 q=1,00 | -7,4% [-11,8, -2,9] p=1,00 q=1,00 |
| HAR+ortak+DY (ağırlıksız) | +8,6% [-4,2, +21,3] p=0,10 q=0,18 | +24,7% [-14,3, +63,7] p=0,11 q=0,14 | +1,2% [-0,6, +3,0] p=0,09 q=0,19 | +0,7% [-3,7, +5,1] p=0,37 q=1,00 |
| HAR+ortak+DY (kriz ağırlıklı, W=5) | +9,6% [-8,2, +27,4] p=0,14 q=0,18 | +34,2% [-19,7, +88,2] p=0,11 q=0,14 | -1,6% [-3,8, +0,6] p=0,92 q=1,00 | -2,3% [-7,2, +2,7] p=0,82 q=1,00 |
| HAR+ortak+Lasso (ağırlıksız) | +8,5% [-3,9, +20,8] p=0,09 q=0,18 | +23,7% [-13,9, +61,3] p=0,11 q=0,14 | +1,6% [-0,2, +3,3] p=0,04 q=0,12 | +0,5% [-3,6, +4,5] p=0,41 q=1,00 |
| HAR+ortak+Lasso (kriz ağırlıklı, W=3) | +2,5% [-12,0, +17,0] p=0,37 q=0,37 | +21,6% [-22,6, +65,9] p=0,17 q=0,17 | -6,2% [-9,3, -3,2] p=1,00 q=1,00 | -8,3% [-14,8, -1,7] p=0,99 q=1,00 |
| HAR+ortak (ağırlıksız) | +8,5% [-3,9, +20,8] p=0,09 q=0,18 | +23,7% [-13,9, +61,3] p=0,11 q=0,14 | +1,6% [-0,2, +3,3] p=0,04 q=0,12 | +0,5% [-3,6, +4,5] p=0,41 q=1,00 |
| HAR+ortak (kriz ağırlıklı, W=5) | +9,7% [-7,9, +27,4] p=0,14 q=0,18 | +33,8% [-19,8, +87,5] p=0,11 q=0,14 | -1,2% [-3,4, +1,0] p=0,86 q=1,00 | -2,1% [-6,9, +2,8] p=0,80 q=1,00 |
| HAR (ağırlıksız) | – | – | – | – |
| HAR (kriz ağırlıklı, W=5) | +2,9% [-5,7, +11,5] p=0,25 q=0,27 | +17,6% [-8,2, +43,4] p=0,09 q=0,14 | -3,7% [-4,9, -2,5] p=1,00 q=1,00 | -3,4% [-5,7, -1,2] p=1,00 q=1,00 |
| PatchTST (ağırlıksız) | +8,3% [-2,8, +19,5] p=0,07 q=0,18 | +19,9% [-14,2, +53,9] p=0,13 q=0,14 | +3,1% [+0,7, +5,5] p=0,01 q=0,04 | +0,9% [-4,7, +6,5] p=0,38 q=1,00 |
| PatchTST (kriz ağırlıklı, W=2) | +9,8% [-6,4, +25,9] p=0,12 q=0,18 | +31,2% [-17,8, +80,2] p=0,11 q=0,14 | +0,0% [-2,1, +2,1] p=0,50 q=0,94 | +0,5% [-2,5, +3,5] p=0,37 q=1,00 |
| iTransformer (ağırlıksız) | +9,8% [-3,6, +23,2] p=0,08 q=0,18 | +26,7% [-13,9, +67,4] p=0,10 q=0,14 | +2,1% [+0,1, +4,0] p=0,02 q=0,11 | -0,0% [-4,3, +4,3] p=0,50 q=1,00 |
| iTransformer (kriz ağırlıklı, W=5) | +11,1% [-7,8, +29,9] p=0,12 q=0,18 | +36,4% [-20,9, +93,7] p=0,11 q=0,14 | -0,4% [-2,9, +2,1] p=0,63 q=1,00 | -2,0% [-7,6, +3,6] p=0,76 q=1,00 |


**QLIKE: iyileşme, ağırlıksız HAR+ortak'a göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+DY (ağırlıksız) | +0,2% [-1,5, +1,8] p=0,41 q=0,72 | -0,3% [-5,9, +5,3] p=0,54 q=0,84 | +0,4% [-0,6, +1,4] p=0,24 q=1,00 | +1,0% [-1,1, +3,2] p=0,18 q=1,00 |
| HAR+DY (kriz ağırlıklı, W=5) | +2,3% [-3,4, +7,9] p=0,22 q=0,72 | +14,6% [-5,2, +34,4] p=0,08 q=0,22 | -2,1% [-3,5, -0,7] p=1,00 q=1,00 | -1,7% [-4,9, +1,5] p=0,85 q=1,00 |
| HAR+Lasso (ağırlıksız) | -3,5% [-8,6, +1,6] p=0,91 q=1,00 | -10,8% [-29,4, +7,7] p=0,87 q=0,89 | -0,9% [-2,3, +0,4] p=0,91 q=1,00 | -1,0% [-3,9, +2,0] p=0,74 q=1,00 |
| HAR+Lasso (kriz ağırlıklı, W=5) | -3,4% [-7,4, +0,5] p=0,96 q=1,00 | +6,2% [-6,8, +19,2] p=0,18 q=0,31 | -6,8% [-9,0, -4,7] p=1,00 q=1,00 | -7,9% [-12,7, -3,0] p=1,00 q=1,00 |
| HAR+ortak+DY (ağırlıksız) | +0,1% [-0,5, +0,7] p=0,38 q=0,72 | +1,3% [-0,6, +3,2] p=0,10 q=0,22 | -0,3% [-0,7, -0,0] p=0,98 q=1,00 | +0,3% [-0,4, +0,9] p=0,23 q=1,00 |
| HAR+ortak+DY (kriz ağırlıklı, W=5) | +1,2% [-4,8, +7,3] p=0,34 q=0,72 | +13,8% [-8,0, +35,6] p=0,11 q=0,22 | -3,2% [-4,2, -2,1] p=1,00 q=1,00 | -2,8% [-5,0, -0,5] p=0,99 q=1,00 |
| HAR+ortak+Lasso (ağırlıksız) | +0,0% [+nan, +nan] | +0,0% [+nan, +nan] | +0,0% [+nan, +nan] | +0,0% [+nan, +nan] |
| HAR+ortak+Lasso (kriz ağırlıklı, W=3) | -6,6% [-10,0, -3,1] p=1,00 q=1,00 | -2,7% [-13,1, +7,7] p=0,69 q=0,89 | -7,9% [-10,8, -5,1] p=1,00 q=1,00 | -8,8% [-13,7, -3,8] p=1,00 q=1,00 |
| HAR+ortak (ağırlıksız) | – | – | – | – |
| HAR+ortak (kriz ağırlıklı, W=5) | +1,4% [-4,5, +7,3] p=0,32 q=0,72 | +13,3% [-8,0, +34,6] p=0,11 q=0,22 | -2,8% [-3,8, -1,8] p=1,00 q=1,00 | -2,5% [-4,7, -0,4] p=0,99 q=1,00 |
| HAR (ağırlıksız) | -9,3% [-22,7, +4,2] p=0,91 q=1,00 | -31,0% [-80,3, +18,3] p=0,89 q=0,89 | -1,6% [-3,3, +0,2] p=0,96 q=1,00 | -0,5% [-4,6, +3,6] p=0,59 q=1,00 |
| HAR (kriz ağırlıklı, W=5) | -6,1% [-10,6, -1,5] p=1,00 q=1,00 | -8,0% [-24,2, +8,2] p=0,83 q=0,89 | -5,4% [-7,5, -3,3] p=1,00 q=1,00 | -3,9% [-9,0, +1,1] p=0,93 q=1,00 |
| PatchTST (ağırlıksız) | -0,1% [-2,9, +2,6] p=0,54 q=0,84 | -5,0% [-14,4, +4,4] p=0,85 q=0,89 | +1,6% [+0,3, +2,9] p=0,01 q=0,12 | +0,4% [-3,0, +3,9] p=0,40 q=1,00 |
| PatchTST (kriz ağırlıklı, W=2) | +1,4% [-2,9, +5,7] p=0,26 q=0,72 | +9,9% [-5,4, +25,2] p=0,10 q=0,22 | -1,6% [-2,9, -0,3] p=0,99 q=1,00 | +0,0% [-2,5, +2,6] p=0,49 q=1,00 |
| iTransformer (ağırlıksız) | +1,4% [-0,4, +3,3] p=0,07 q=0,72 | +4,0% [-2,3, +10,3] p=0,11 q=0,22 | +0,5% [-0,4, +1,4] p=0,15 q=1,00 | -0,5% [-2,5, +1,5] p=0,68 q=1,00 |
| iTransformer (kriz ağırlıklı, W=5) | +2,9% [-4,4, +10,2] p=0,22 q=0,72 | +16,7% [-9,6, +43,0] p=0,11 q=0,22 | -2,0% [-3,4, -0,7] p=1,00 q=1,00 | -2,5% [-5,3, +0,3] p=0,96 q=1,00 |


**QLIKE: iyileşme, kendi ağırlıksız haline göre**

| Model | bütün test | kriz haftaları | normal haftalar | eşit uzunlukta normal |
|---|---|---|---|---|
| HAR+DY (ağırlıksız) | – | – | – | – |
| HAR+DY (kriz ağırlıklı, W=5) | +2,1% [-4,5, +8,7] p=0,27 q=0,46 | +14,9% [-8,9, +38,7] p=0,11 q=0,16 | -2,5% [-3,5, -1,4] p=1,00 q=1,00 | -2,8% [-4,9, -0,6] p=0,99 q=1,00 |
| HAR+Lasso (ağırlıksız) | – | – | – | – |
| HAR+Lasso (kriz ağırlıklı, W=5) | +0,1% [-8,2, +8,4] p=0,49 q=0,56 | +15,4% [-12,7, +43,5] p=0,14 q=0,16 | -5,9% [-7,4, -4,3] p=1,00 q=1,00 | -6,8% [-10,4, -3,3] p=1,00 q=1,00 |
| HAR+ortak+DY (ağırlıksız) | – | – | – | – |
| HAR+ortak+DY (kriz ağırlıklı, W=5) | +1,2% [-4,4, +6,7] p=0,34 q=0,46 | +12,7% [-7,5, +32,9] p=0,11 q=0,16 | -2,9% [-3,9, -1,8] p=1,00 q=1,00 | -3,0% [-5,3, -0,7] p=0,99 q=1,00 |
| HAR+ortak+Lasso (ağırlıksız) | – | – | – | – |
| HAR+ortak+Lasso (kriz ağırlıklı, W=3) | -6,6% [-10,0, -3,1] p=1,00 q=1,00 | -2,7% [-13,1, +7,7] p=0,69 q=0,69 | -7,9% [-10,8, -5,1] p=1,00 q=1,00 | -8,8% [-13,7, -3,8] p=1,00 q=1,00 |
| HAR+ortak (ağırlıksız) | – | – | – | – |
| HAR+ortak (kriz ağırlıklı, W=5) | +1,4% [-4,5, +7,3] p=0,32 q=0,46 | +13,3% [-8,0, +34,6] p=0,11 q=0,16 | -2,8% [-3,8, -1,8] p=1,00 q=1,00 | -2,5% [-4,7, -0,4] p=0,99 q=1,00 |
| HAR (ağırlıksız) | – | – | – | – |
| HAR (kriz ağırlıklı, W=5) | +2,9% [-5,7, +11,5] p=0,25 q=0,46 | +17,6% [-8,2, +43,4] p=0,09 q=0,16 | -3,7% [-4,9, -2,5] p=1,00 q=1,00 | -3,4% [-5,7, -1,2] p=1,00 q=1,00 |
| PatchTST (ağırlıksız) | – | – | – | – |
| PatchTST (kriz ağırlıklı, W=2) | +1,6% [-4,6, +7,7] p=0,31 q=0,46 | +14,2% [-6,4, +34,8] p=0,09 q=0,16 | -3,2% [-5,2, -1,2] p=1,00 q=1,00 | -0,4% [-5,6, +4,8] p=0,56 q=1,00 |
| iTransformer (ağırlıksız) | – | – | – | – |
| iTransformer (kriz ağırlıklı, W=5) | +1,5% [-4,7, +7,7] p=0,32 q=0,46 | +13,2% [-9,9, +36,4] p=0,13 q=0,16 | -2,5% [-3,5, -1,5] p=1,00 q=1,00 | -2,0% [-4,1, +0,0] p=0,97 q=1,00 |


### Burcu Hoca tablosu: piyasa etkisini ele alma yolları (iTransformer, haftalık, HAR 1/4/13, ayrım 2012)


