# Python ile veri madenciliği

**Buğra Yüksel** · Veri Madenciliği

**[18 defteri tarayıcıda aç ↗](https://bugrayuksel26.github.io/python-veri-madenciligi/)** · [22 kiralama](https://bugrayuksel26.github.io/python-veri-madenciligi/#d4) · [90 günlük test](https://bugrayuksel26.github.io/python-veri-madenciligi/#d18)

29 Ekim 2012’de sadece **22 bisiklet kiralaması** kayda geçmiş. 731 günü birlikte değerlendirdiğimde çeyrekler arası aralık (IQR) yöntemi hiçbir günü işaretlemedi. Sadece Ekim 2012’ye bakınca 29 ve 30 Ekim aykırı çıktı. Bu iki günü koruyup tahminlerin ne kadar saptığını son defterde inceledim.

Caner Erden’in *Python ile Veri Madenciliği* kitabının 2. baskısındaki 13 bölümü, 18 Jupyter defterinde çalıştım. Veri temizleme, görselleştirme ve tahmin adımlarında aynı günlük kayıtları takip etmek mümkün.

[![İki yıllık kiralamalar ve ilk veri kontrolü](okuma.png)](https://bugrayuksel26.github.io/python-veri-madenciligi/)

## Defterler

Başlıklara tıklayarak defterleri tarayıcıda açabilir, kodu gizleyip yalnızca grafikleri ve sonuçları inceleyebilirsin. Dosya indirmen veya Python kurman gerekmez. Son sütunda her defterin Jupyter dosyası var. Çevrimdışı okumak için `defterler.html` yeterli.

| No | Defter | Konu | Kitapta sayfa | Kaynak |
|---|---|---|---|---|
| 01 | [Bir satır neyi sayıyor?](https://bugrayuksel26.github.io/python-veri-madenciligi/#d1) | İlk kontrol | 1–26 | [Kod](defterler/01-ilk-kontrol.ipynb) |
| 02a | [Süreyi ücrete çevirme](https://bugrayuksel26.github.io/python-veri-madenciligi/#d2) | Ücret hesabı | 27–44 | [Kod](defterler/02a-ucret.ipynb) |
| 02b | [İstasyona geri dönen bisikletler](https://bugrayuksel26.github.io/python-veri-madenciligi/#d3) | İade kayıtları | 44–57 | [Kod](defterler/02b-kayit.ipynb) |
| 03a | [22 kiralama bir kayıt hatası mı?](https://bugrayuksel26.github.io/python-veri-madenciligi/#d4) | Aykırı günler | 59–69, 82–103 | [Kod](defterler/03a-dagilim.ipynb) |
| 03b | [Aynı oran, farklı yoğunluk](https://bugrayuksel26.github.io/python-veri-madenciligi/#d5) | Benzerlik | 69–81, 98–103 | [Kod](defterler/03b-benzerlik.ipynb) |
| 04 | [Haftaları aynı hizaya getirmek](https://bugrayuksel26.github.io/python-veri-madenciligi/#d6) | NumPy dizileri | 105–122 | [Kod](defterler/04-diziler.ipynb) |
| 05a | [İş gününde kim bisiklete biniyor?](https://bugrayuksel26.github.io/python-veri-madenciligi/#d7) | Grup ortalamaları | 123–140 | [Kod](defterler/05a-tablolar.ipynb) |
| 05b | [Birleştirme sırasında kaybolan günler](https://bugrayuksel26.github.io/python-veri-madenciligi/#d8) | CSV ve Excel | 132–144 | [Kod](defterler/05b-aktarim.ipynb) |
| 06 | [İki yılın kiralama takvimi](https://bugrayuksel26.github.io/python-veri-madenciligi/#d9) | Görselleştirme | 145–188 | [Kod](defterler/06-grafikler.ipynb) |
| 07 | [Eğitim ile test arasındaki sınır](https://bugrayuksel26.github.io/python-veri-madenciligi/#d10) | Model seçimi | 189–218 | [Kod](defterler/07-model-kontrolu.ipynb) |
| 08a | [Bir birim reklamın karşılığı](https://bugrayuksel26.github.io/python-veri-madenciligi/#d11) | En küçük kareler | 219–233 | [Kod](defterler/08a-dogru.ipynb) |
| 08b | [Sıcaklık tek başına yeter mi?](https://bugrayuksel26.github.io/python-veri-madenciligi/#d12) | Çoklu regresyon | 233–248 | [Kod](defterler/08b-coklu-regresyon.ipynb) |
| 09 | [Yoğun bir günü tanımak](https://bugrayuksel26.github.io/python-veri-madenciligi/#d13) | Lojistik regresyon | 249–259 | [Kod](defterler/09-lojistik.ipynb) |
| 10 | [Golf kararını hangi soru ayırıyor?](https://bugrayuksel26.github.io/python-veri-madenciligi/#d14) | Karar ağacı | 261–292 | [Kod](defterler/10-agac.ipynb) |
| 11 | [Küme sayısını etiketsiz seçmek](https://bugrayuksel26.github.io/python-veri-madenciligi/#d15) | K-Means | 293–302 | [Kod](defterler/11-kumeler.ipynb) |
| 12 | [Çay ve süt alanlar kahve de alıyor mu?](https://bugrayuksel26.github.io/python-veri-madenciligi/#d16) | Sepet analizi | 303–310 | [Kod](defterler/12-sepet.ipynb) |
| 13a | [Yoğun gün uyarısı hangi modele bırakılır?](https://bugrayuksel26.github.io/python-veri-madenciligi/#d17) | Yoğun gün uyarısı | 311–316 | [Kod](defterler/13a-yogun-gun.ipynb) |
| 13b | [Yarın kaç bisiklet kiralanır?](https://bugrayuksel26.github.io/python-veri-madenciligi/#d18) | Yarının talebi | 316–322 | [Kod](defterler/13b-yarin.ipynb) |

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
