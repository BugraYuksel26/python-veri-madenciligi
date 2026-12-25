# Python ile veri madenciliği

**Buğra Yüksel** · Veri Madenciliği

29 Ekim 2012’de sadece **22 bisiklet kiralaması** kayda geçmiş. 731 günü birlikte değerlendirdiğimde çeyrekler arası aralık (IQR) yöntemi hiçbir günü işaretlemedi. Sadece Ekim 2012’ye bakınca 29 ve 30 Ekim aykırı çıktı. Bu iki günü koruyup tahminlerin ne kadar saptığını son defterde inceledim.

Caner Erden’in *Python ile Veri Madenciliği* kitabının 2. baskısındaki 13 bölümü, 18 Jupyter defterinde çalıştım. Veri temizleme, görselleştirme ve tahmin adımlarında aynı günlük kayıtları takip etmek mümkün.

**[Çevrimdışı okuma sayfası](defterler.html)** · [22 kiralama](defterler/03a-dagilim.ipynb) · [90 günlük test](defterler/13b-yarin.ipynb)

![İki yıllık kiralamalar ve ilk veri kontrolü](okuma.png)

## Defterler

GitHub üzerinden bir defterin adına tıklayarak kodu ve kayıtlı çıktıları okuyabilirsin. Tüm çalışmayı tarayıcıda gezmek için `defterler.html` dosyasını bilgisayarına indirip aç. Bu sayfa kayıtlı çıktıları gösterir. Hücreleri değiştirmek için Jupyter kullan.

| No | Defter | Konu | Kitapta sayfa |
|---|---|---|---|
| 01 | [Bir satır neyi sayıyor?](defterler/01-ilk-kontrol.ipynb) | İlk kontrol | 1–26 |
| 02a | [Süreyi ücrete çevirme](defterler/02a-ucret.ipynb) | Ücret hesabı | 27–44 |
| 02b | [İstasyona geri dönen bisikletler](defterler/02b-kayit.ipynb) | İade kayıtları | 44–57 |
| 03a | [22 kiralama bir kayıt hatası mı?](defterler/03a-dagilim.ipynb) | Aykırı günler | 59–69, 82–103 |
| 03b | [Aynı oran, farklı yoğunluk](defterler/03b-benzerlik.ipynb) | Benzerlik | 69–81, 98–103 |
| 04 | [Haftaları aynı hizaya getirmek](defterler/04-diziler.ipynb) | NumPy dizileri | 105–122 |
| 05a | [İş gününde kim bisiklete biniyor?](defterler/05a-tablolar.ipynb) | Grup ortalamaları | 123–140 |
| 05b | [Birleştirme sırasında kaybolan günler](defterler/05b-aktarim.ipynb) | CSV ve Excel | 132–144 |
| 06 | [İki yılın kiralama takvimi](defterler/06-grafikler.ipynb) | Görselleştirme | 145–188 |
| 07 | [Eğitim ile test arasındaki sınır](defterler/07-model-kontrolu.ipynb) | Model seçimi | 189–218 |
| 08a | [Bir birim reklamın karşılığı](defterler/08a-dogru.ipynb) | En küçük kareler | 219–233 |
| 08b | [Sıcaklık tek başına yeter mi?](defterler/08b-coklu-regresyon.ipynb) | Çoklu regresyon | 233–248 |
| 09 | [Yoğun bir günü tanımak](defterler/09-lojistik.ipynb) | Lojistik regresyon | 249–259 |
| 10 | [Golf kararını hangi soru ayırıyor?](defterler/10-agac.ipynb) | Karar ağacı | 261–292 |
| 11 | [Küme sayısını etiketsiz seçmek](defterler/11-kumeler.ipynb) | K-Means | 293–302 |
| 12 | [Çay ve süt alanlar kahve de alıyor mu?](defterler/12-sepet.ipynb) | Sepet analizi | 303–310 |
| 13a | [Yoğun gün uyarısı hangi modele bırakılır?](defterler/13a-yogun-gun.ipynb) | Yoğun gün uyarısı | 311–316 |
| 13b | [Yarın kaç bisiklet kiralanır?](defterler/13b-yarin.ipynb) | Yarının talebi | 316–322 |

## Son 90 günde ne oldu?

Her sabah önceki günlerin kayıtlı ve kayıtsız kiralama sayılarını bildiğimizi varsaydım. Modeli ilk 634 kullanılabilir günle eğittim. Son 90 günde katsayılar sabit kaldı, önceki günlerin gerçekleşen sayıları güncellendi. Kayıtlı ve kayıtsız kiralamalar ayrı tahmin edildi. Hatalar bu iki tahminin toplamına ait.

| Yöntem | Ortalama mutlak hata (MAE) | Hata kareleri ortalamasının karekökü (RMSE) |
|---|---:|---:|
| Geçen haftanın aynı günü | 1.450 | 2.046 |
| Doğrusal regresyon | 856 | 1.258 |
| Tek gizli katmanlı sinir ağı | 845 | 1.273 |

Sinir ağı ortalama mutlak hatayı doğrusal modele göre 11 kiralama azalttı. Büyük hataların daha fazla ağırlık aldığı RMSE’de doğrusal model öne geçti. 29 Ekim’de iki model de 6.000’in üzerinde kiralama bekledi. Bu kadar keskin bir düşüşü sadece takvim ve yakın geçmişle açıklamak zor.

## Çalıştırma

Windows’ta Python 3.12 ile proje klasöründe çalıştırmak için aşağıdaki komutları kullanabilirsin. Kurulumdan sonra defterler dışarıdan veri indirmez.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m unittest -v
.\.venv\Scripts\python.exe calistir.py --bolum 13
```

Tüm defterleri ayrı çekirdeklerle sınamak için `calistir.py` komutunu bölüm numarası olmadan çalıştır. `--kaydet` seçeneği defterlerin içindeki çıktıları günceller. HTML dosyası bu sürümün okuma kopyasıdır.

Hücreleri tek tek düzenlemek için VS Code'da Jupyter eklentisiyle `.venv` ortamını seçebilir veya aşağıdaki komutlarla JupyterLab açabilirsin.

```powershell
.\.venv\Scripts\python.exe -m pip install jupyterlab
.\.venv\Scripts\python.exe -m jupyter lab
```

## Kaynaklar ve uyarlamalar

- Caner Erden, *Python ile Veri Madenciliği*, 2. baskı, Kodlab. Tablodaki numaralar basılı sayfalara aittir. Reklam ve satış çiftleri s. 223, golf gözlemleri s. 264, beş alışveriş s. 304. Kodlar yeniden yazıldı. Sepet bölümünde Apriori’yi Python ile kurdum. Kitabın son bölümündeki sınıflandırma ve zaman serisi yöntemlerini bisiklet kiralamalarına uyarladım.
- H. Fanaee-T (2013), [Bike Sharing](https://doi.org/10.24432/C5W894), UCI Machine Learning Repository, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). [Günlük dosya](veri/day.csv) UCI arşivindeki özgün haliyle yer alıyor. Veriler Capital Bikeshare sistemine ait. Günlük toplam `cnt`, kayıtlı `registered` ve kayıtsız `casual` kiralamaların toplamı. `workingday` resmi tatil veya hafta sonu olmayan günlerde 1. Sıcaklık ve nem normalize edilmiş.
- 7 ve 11. bölümlerde scikit-learn içindeki [Iris](https://doi.org/10.24432/C56C76) kullanıldı. Ücretler, iade satırları ve üç istasyonun profil sayıları örnek olarak oluşturuldu. 5.000 kiralamalık yoğun gün sınırı bu çalışmaya ait bir varsayım.
