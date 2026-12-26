# Üçüncü taraf kod notları

`models.py` içindeki bazı sınıflar aşağıdaki resmi uygulamalardan uyarlanmıştır. Uyarlamalar: tek adımlı tahmin
(ufuk 1, girdi boyutu 1), cihaz sabitleri kaldırıldı, hazır graf girdileri kapatıldı, değerlendirmede rastgelelik
kaldırıldı, kanal sayıları küçültüldü. Ayrıntılar `models.py` içindeki bölüm başlıklarında.

| Model | Kaynak | Lisans | Telif |
|---|---|---|---|
| AGCRN | https://github.com/LeiBAI/AGCRN | MIT | Copyright (c) 2024 LeiBAI |
| Graph WaveNet | https://github.com/nnzhan/Graph-WaveNet | MIT | Copyright (c) 2019 Zonghan Wu |
| MTGNN | https://github.com/nnzhan/MTGNN | MIT | Copyright (c) 2020 Zonghan Wu |
| GTS | https://github.com/chaoshangcs/GTS | Apache License 2.0 (değiştirildi: ufuk 1, parametreler kurulumda, kNN önsel graf cezası kaldırıldı, eval'de argmax) | Chao Shang, Jie Chen, Jinbo Bi |
| NRI | https://github.com/ethanfetaya/NRI | MIT | Copyright (c) 2018 Ethan Fetaya, Thomas Kipf |
| CUTS+ | https://github.com/jarrycyx/UNN (CUTS_Plus) | MIT | Copyright (c) 2023 elancheng |

Kendi kodumuz (yalnızca makalelere dayanır): GNNHAR uyarlaması (Zhang vd. 2025), StemGNN (Cao vd. 2020; resmi
depoda lisans dosyası olmadığı için kod kopyalanmadı, yeniden yazıldı), GAT + GRU ve Temporal GAT
(Veličković vd. 2018), dNRI sadeleştirilmiş sürüm (Graber & Schwing 2020; resmi depo MIT, ama yapı farklı).

MIT lisansı metni: "Permission is hereby granted, free of charge, to any person obtaining a copy of this software
... THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND". Tam metinler kaynak depolarda.
