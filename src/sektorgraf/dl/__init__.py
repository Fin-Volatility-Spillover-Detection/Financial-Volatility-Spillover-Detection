"""LSTM tabanlı sektörler arası etki modelleri (Salih).

Hedef: r[i, t+1] (haftalık FF3 artığı). Girdi: son L dönemin 49 sektör artığı.
Asıl çıktı: 49×49 etki matrisi (satır i = etkilenen, sütun j = etkileyen).
"""
