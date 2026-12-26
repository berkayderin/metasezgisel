# Metasezgisel final hazırlığı: sohbet kaydı

35 mesaj, 26–27 Aralık 2026. Başlıklar sizin mesajlarınız, altındakiler Claude'un cevapları. Çalışma notu: [Final_Soru_Cevap.pdf](Final_Soru_Cevap.pdf)

## 1. @f/ klasörünü oku.

*26 Aralık, 20:03*

`f/` klasörünün tamamını okudum: 5 Python dosyası ve 3 sunum (resim olarak eklenmiş formül ve şemalar dahil). Dosyalarınızı değiştirmedim. `GOBC_PA` ve `Test_Optim`'i geçici bir kopyada çalıştırdım, ABC ve DE kodlarını ise yalnızca okudum.

### İçerik

| Konu | Sunum | Kod |
|---|---|---|
| **Yapay Arı Kolonisi (ABC)** | [5_ABC.pptx](5_ABC.pptx), 27 slayt: işçi, gözcü ve kâşif arı aşamaları, rulet seçimi, F1–F23 test fonksiyonları | [ABC_test.py](Kodlar/ABC_test.py): `beecolpy` ile Six-Hump Camel |
| **Diferansiyel Gelişim (DE)** | [6_DE.pptx](6_DE.pptx), 6 slayt: mutasyon, çaprazlama, seçim | [DE_code 2.py](Kodlar/DE_code%202.py): tek başına çalışan, grafikli sürüm<br>[DE_new.py](Kodlar/DE_new.py): `GOBC_PA` ile aynı parametreleri alan fonksiyon sürümü |
| **Kümeleme Tabanlı Global Optimizasyon (KTGO)** | [7_KTGO.pptx](7_KTGO.pptx), 4 slayt: bulanık c-ortalamalar ve parabol uydurma | [GOBC_PA 2.py](Kodlar/GOBC_PA%202.py): algoritma<br>[Test_Optim.py](Kodlar/Test_Optim.py): 4 fonksiyonla test |

### Koddaki sorunlar
1. **`Test_Optim.py` bu haliyle açılmaz.** `GOBC_PA` modülünü arıyor, ama dosyanın adı `GOBC_PA 2.py`. Adını `GOBC_PA.py` yapmak yeterli.
2. **"Rastrigin" testi aslında Six-Hump Camel.** Hedef -2 verilmiş, gerçek minimum ise -1.0316. Bu yüzden hata 0.968'de kalıyor ve 1000 iterasyonun hepsi dönüyor.
3. **`GOBC_PA` kümelemeyi ters veriyle yapıyor** ([satır 93](Kodlar/GOBC_PA%202.py#L93)). `skfuzzy` veriyi devrik (özellik × örnek) bekliyor. Bu yüzden küme merkezi yerine 0–1 arası üyelik dereceleri kullanılıyor.
4. **`GOBC_PA` tam sayılı çözümlere avantaj sağlıyor** ([satır 165](Kodlar/GOBC_PA%202.py#L165)). Her turda en iyi noktanın yuvarlanmış hali popülasyona ekleniyor.
   - Optimumu tam sayı olan üç test 1–2 turda bitti.
   - Rastrigin'in optimumunu 2.37'ye kaydırınca 5 denemenin 2'si 200 turda tam sonuca ulaşamadı. Bunda 3. maddenin de payı olabilir.
5. **DE kodlarında `j_rand` koşulu yok.** Slayttaki "en az bir gen yeni kromozomdan gelsin" kuralı uygulanmamış.

### Slaytlardaki hatalar
- **ABC, slayt 13:** alt sınır aşılınca `x_ij` yazıyor, `x_j^min` olmalı.
- **ABC, slayt 21 ve 24:** Goldstein-Price formülü ikisinde de hatalı, `Test_Optim.py`'deki doğru.
- **ABC, slayt 22:** Griewank'ta 1/400 yazıyor, 1/4000 olmalı.
- **ABC, slayt 24:** Branin'de kare yerine küp yazılmış, slayt 21'deki doğru.
- **DE, slayt 4:** yeni kromozomun uygunluğu 3.28 yazıyor, genlerin toplamı 3.46. Ayrıca bu örnek maksimizasyon yapıyor, slayt 6'daki formül ve kodlar ise minimizasyon.

Kodları çalıştırmak için `numpy`, `matplotlib`, `scikit-fuzzy` ve `beecolpy` gerekiyor. Terminaldeki varsayılan `python3`'te hiçbiri kurulu değil.

Bu klasörle ne yapmak istiyorsunuz: sınav için konu özeti mi, kodların düzeltilmesi mi, yoksa üç algoritmanın karşılaştırılması mı? Karşılaştırma yapacaksanız önce 3. ve 4. maddeleri düzeltmek gerekir, yoksa `GOBC_PA` sonuçları yanıltıcı olur.

---

## 2. sınava hazırlamayacağım sınav için neleri bilmem gerekiyor her şeyi anlat bana derslere…

*26 Aralık, 21:17*

> sınava hazırlamayacağım sınav için neleri bilmem gerekiyor her şeyi anlat bana derslere gidemiyorum o şekilde anlatmalısın

Sınava hazırlanacağınızı varsayarak derse hiç girmemişsiniz gibi anlatıyorum. Elimde yalnızca **5, 6 ve 7 numaralı konular** var. 1–4 numaralı sunumlar klasörde yok ve sınavda çıkabilir, onları bulun.

### 1. Temel fikir
**Optimizasyon**, bir fonksiyonu en küçük (veya en büyük) yapan x değerini bulmaktır.
- **Amaç fonksiyonu f(x):** iyileştirmek istediğimiz değer.
- **Global optimum:** tüm uzaydaki en iyi nokta.
- **Yerel optimum:** yalnızca çevresine göre en iyi nokta. Algoritmalar buraya takılabilir.
- **Metasezgisel:** kesin en iyiyi garanti etmeyen, ama makul sürede iyi çözüm bulan yöntem.
- **Keşif ve sömürü:** keşif yeni bölgelere bakmak, sömürü iyi bir bölgeyi derinleştirmektir. İyi algoritma ikisini dengeler.

Üç algoritmanın da iskeleti aynıdır: rastgele popülasyon oluştur → değerlendir → yeni çözüm üret → iyiyi tut → tekrarla.

Başlangıç formülü ABC ve DE'de ortaktır: **x = alt + rand(0,1) · (üst − alt)**

### 2. Yapay Arı Kolonisi (ABC)
Derviş Karaboğa geliştirdi, **sürü zekâsı** tabanlıdır.

| Doğada | Algoritmada |
|---|---|
| Besin kaynağı | Bir çözüm |
| Nektar kalitesi | Uygunluk (fitness) |
| İşçi arı | Her çözümü sırayla iyileştirir |
| Gözcü arı | Dansı izler, iyi çözümleri olasılıkla seçer |
| Kâşif arı | Tükenen kaynağın yerine rastgele yenisini bulur |

**Varsayım:** besin sayısı = işçi arı sayısı = gözcü arı sayısı.

**Adımlar**
1. Rastgele besin kaynakları üret, sayaçları sıfırla.
2. **İşçi arı:** `v_ij = x_ij + φ_ij (x_ij − x_kj)`. Burada k rastgele başka bir kaynak, j rastgele bir boyut, φ ise [-1,1] arasındadır.
3. Yeni çözüm iyiyse eskisinin yerine geçer ve sayaç sıfırlanır. Değilse sayaç 1 artar.
4. **Gözcü arı:** rulet tekerleğiyle kaynak seçer, aynı formülü uygular.
5. **Kâşif arı:** sayacı limiti aşan kaynak bırakılır, yerine rastgele yenisi üretilir. Amaç yerel optimumdan kurtulmaktır.
6. Maksimum döngüye kadar 2–5'i tekrarla.

**Uygunluk:** f ≥ 0 ise `1/(1+f)`, f < 0 ise `1+|f|`
**Seçilme olasılığı:** `p_i = uygunluk_i / toplam uygunluk`

**Örnek:** f = x₁² + x₂² (minimizasyon)

| Kaynak | f | Yeni çözüm | Yeni f | Sonuç |
|---|---|---|---|---|
| (2, 1) | 5 | φ=-0.5, k=3 → 2−0.5(2−1)=1.5 → (1.5, 1) | 3.25 | Kabul, sayaç 0 |
| (-1, 3) | 10 | φ=0.4, k=1 → 3+0.4(3−1)=3.8 → (-1, 3.8) | 15.44 | Ret, sayaç 1 |
| (1, -1) | 2 | φ=0.2, k=2 → 1+0.2(1+1)=1.4 → (1.4, -1) | 2.96 | Ret, sayaç 1 |

Uygunluklar 0.235, 0.091 ve 0.333, toplam 0.66. Olasılıklar **%36, %14 ve %50** olur. En iyi kaynağın şansı en yüksektir, ama kötü olan da seçilebilir.

### 3. Diferansiyel Gelişim (DE)
Storn ve Price geliştirdi (1995). Genetik algoritmadan (GA) esinlenir, **sürekli** problemler içindir.

**GA'dan farkı:** GA'da birkaç gen mutasyona uğrar. DE'de kromozomun tamamı, üç farklı kromozom kullanılarak değişir ve her birey tek tek işlenir.

| Parametre | Anlamı |
|---|---|
| NP | Popülasyon, **en az 4** (mevcut birey + 3 farklı birey) |
| F | Ölçekleme faktörü, genelde 0–2 |
| CR | Çaprazlama oranı, 0–1 |

**Adımlar**
1. **Mutasyon:** `n = x_r3 + F (x_r1 − x_r2)`
2. **Çaprazlama:** her gen için `rand ≤ CR` veya `j = j_rand` ise mutanttan, değilse eskiden al. `j_rand` en az bir genin mutanttan gelmesini garanti eder.
3. **Seçim:** `f(yeni) ≤ f(eski)` ise yeni birey geçer, değilse eskisi kalır.

**Örnek:** f = x₁² + x₂², F = 0.5, CR = 0.7, hedef (-1, 3), f = 10
- x_r3=(1,2), x_r1=(3,0), x_r2=(1,4)
- Mutant: (1,2) + 0.5·(2,−4) = **(2, 0)**
- rand = (0.9, 0.3): 1. gen eskiden (-1), 2. gen mutanttan (0) → **(-1, 0)**
- f = 1 < 10, **yeni birey kabul**

### 4. Kümeleme Tabanlı Optimizasyon (KTGO / GOBC-PA)
**Fikir:** noktaları kümele, her kümeye parabol uydur, parabolün tepe noktasına atla. Böylece minimuma daha hızlı gidilir.

**Adımlar**
1. Rastgele popülasyon oluştur, hataları hesapla.
2. **Bulanık C-Ortalamalar** ile kümele. "Bulanık", bir noktanın her kümeye belli bir dereceyle ait olmasıdır.
3. Kümeleri sırala, **en iyi 1/3'ünü** seç.
4. Her küme ve her boyut için parabol uydur: `y = ax² + bx + c`
5. **a > 0** ise (slayttaki adıyla iç bükey) tepe noktası minimumdur. Daha iyiyse küme merkezi oraya taşınır. **a < 0** ise merkez değişmez.
6. En iyi bireyler + merkezlerin çevresinden yeni noktalar + rastgele noktalarla yeni popülasyon kur.
7. Sınır dışına çıkanları sınıra çek, hataları hesapla.
8. Hata eşikten küçükse veya tekrar sayısı dolduysa dur, değilse 2'ye dön.

**Tepe noktası:** `x = −b / 2a`
**Örnek:** (1,6), (2,3), (5,6) noktalarından y = x² − 6x + 11 çıkar. a > 0 olduğundan minimum x = 6/2 = **3**.

### 5. Test (benchmark) fonksiyonları

| Tür | Özellik | Neyi ölçer | Örnek |
|---|---|---|---|
| Tek modlu (F1–F7) | Tek optimum | Yakınsama hızı, sömürü | Sphere, Rosenbrock |
| Çok modlu (F8–F13) | Çok sayıda yerel optimum | Yerelden kaçış, keşif | Rastrigin, Ackley, Griewank |
| Sabit boyutlu çok modlu (F14–F23) | Boyutu değiştirilemez | Farklı arama alanları | Six-Hump Camel, Goldstein-Price |

**Minimumlar:** Sphere, Rastrigin, Griewank, Rosenbrock = 0 (Rosenbrock'ta nokta (1,…,1), diğerlerinde 0). Camel = **-1.0316**, Goldstein-Price = **3**.

### 6. Karşılaştırma

| | ABC | DE | KTGO |
|---|---|---|---|
| Türü | Sürü zekâsı | Evrimsel | Kümeleme + eğri uydurma |
| Yeni çözüm | Komşu farkı, tek boyut | Üç bireyin farkı | Parabol tepesi ve çevresi |
| Yerelden kaçış | Kâşif arı | Fark vektörü | Rastgele yeni noktalar |
| Özel parametre | Limit | F, CR | Küme sayısı |

### 7. Kodlardan bilmeniz gerekenler
- **[ABC_test.py](Kodlar/ABC_test.py):** koloni 60 → 30 işçi, 30 gözcü. Sonuç yaklaşık (-0.0898, 0.7127), f = -1.0316.
- **[DE_new.py](Kodlar/DE_new.py):** F = 0.5, CR = 0.7. `mutation`, `crossover`, `check_bounds` (sınıra çekme) ve seçimdeki `if obj_trial < obj_target` satırını tanıyın.
- **[DE_code 2.py](Kodlar/DE_code%202.py):** fonksiyon yalnızca `x[0]`'ı kullanır, bu yüzden ikinci değişken anlamsızdır. Sonuç x ≈ -3, f ≈ -5.06.
- **[GOBC_PA 2.py](Kodlar/GOBC_PA%202.py):** popülasyon 60 → 20 küme → en iyi 7 küme.

### 8. Slaytı ezberlerken dikkat
- ABC slayt 13: alt sınır aşılınca doğrusu `x_j^min`.
- ABC slayt 22: Griewank'ta doğrusu 1/4000.
- DE slayt 4: uygunluk 3.28 değil 3.46. O örnek **maksimizasyon** yapıyor, minimizasyonda yeni birey reddedilirdi.

### Kendinizi deneyin
Bunlar benim tahminim, hocanın soruları değil:
1. ABC'de limit parametresi ne işe yarar?
2. DE'de NP neden en az 4'tür?
3. `j_rand` olmasaydı ne olabilirdi?
4. f = 4 ve f = -2 için ABC uygunluğu kaçtır?
5. y = 2x² − 8x + 1 için KTGO merkezi nereye taşır?

Cevaplarınızı yazın, kontrol edip eksik kalan yeri yeniden anlatayım. Sınavın klasik mi, test mi, kod mu olduğunu biliyorsanız onu da yazın, soruları ona göre hazırlarım.

---

## 3. finalde ne sorabilir?

*26 Aralık, 22:41*

Hocanın tarzını ve sınavın biçimini bilmiyorum. Bu yüzden aşağıdakiler, slaytlarda ve kodlarda ağırlık verilen yerlere bakarak yaptığım tahminler. 1–4 numaralı konulardan gelebilecek soruları da kapsamıyor.

### 1. En olası: elle hesaplama
Üç algoritmanın da formülü kısa, bir adımını çözdürmek kolay.

**ABC:** Üç kaynağın f değerleri 1, 3 ve 4. Seçilme olasılıkları nedir?
- Uygunluk: 1/2 = 0.5, 1/4 = 0.25, 1/5 = 0.2 (toplam 0.95)
- Olasılık: **%52.6, %26.3, %21.1**

**ABC:** x_ij = 4, x_kj = 2, φ = 0.5 ise yeni çözüm nedir?
- 4 + 0.5·(4−2) = **5**

**DE:** x_r1=(4,1), x_r2=(2,3), x_r3=(1,2), F=0.8, CR=0.5, hedef (3,1), rand=(0.6, 0.2), j_rand=2, f = x₁²+x₂². Yeni nesle kim geçer?
- Mutant: (1,2) + 0.8·(2,−2) = (2.6, 0.4)
- Çaprazlama: 0.6 > 0.5 → eski gen 3. 0.2 ≤ 0.5 → mutant gen 0.4. Deneme: (3, 0.4)
- Seçim: 9.16 < 10 → **deneme bireyi geçer**

**KTGO:** Aşağıdaki parabollerde küme merkezi nereye gider?
- y = 3x² − 12x + 5: a > 0, x = 12/6 = **2** (daha iyiyse merkez buraya taşınır)
- y = −x² + 4x + 1: a < 0, tepe maksimumdur, **merkez değişmez**

### 2. Çok olası: "adımlarını yazınız / açıklayınız"

| Soru | Kısa cevap |
|---|---|
| ABC'nin adımları? | Başlangıç → işçi → gözcü → kâşif → tekrar |
| İşçi ve gözcü arının farkı? | İşçi her kaynağı sırayla işler, gözcü uygunluğa göre olasılıkla seçer |
| Limit neden var? | Gelişmeyen çözümü bırakıp yerel optimumdan kaçmak için |
| DE'nin GA'dan farkı? | Bireyler tek tek işlenir, kromozomun tamamı üç farklı bireyle mutasyona uğrar |
| NP neden en az 4? | Mevcut birey + ondan farklı 3 birey gerekir |
| KTGO'da parabol neden uydurulur? | Tepe noktası minimumu tahmin eder, arama hızlanır |
| Tek ve çok modlu fonksiyon neyi ölçer? | Tek modlu yakınsama hızını, çok modlu yerelden kaçışı |
| Üç algoritmayı karşılaştırın | Önceki mesajdaki 6. bölümün tablosu |

### 3. Olası: kod soruları

**Boşluk doldurma (DE):**
```python
def mutation(x, F):
    return x[0] + F * (x[1] - x[2])

trial = [mutated[i] if p[i] < cr else target[i] for i in range(dims)]

if obj_trial < obj_target:
    pop[j] = trial
```

**"Şunu değiştirirsek ne olur?"**
- **F = 0:** mutant, x_r3'ün kopyası olur ve yeni gen değeri üretilmez.
- **CR = 0:** koddaki deneme bireyi eskisinin aynısı olur, gelişme durur. `j_rand` bunu önler.
- **CR = 1:** bütün genler mutanttan gelir.
- **Maksimizasyon istenirse:** fonksiyon -1 ile çarpılır. `DE_code 2.py` bunu yapıyor.
- **ABC'yi 5 boyutta çalıştırmak:** `range` listesine 5 aralık yazılır.

**"Bu fonksiyonu kodlayın":** Rastrigin
```python
def rastrigin(x):
    return sum(xi**2 - 10*np.cos(2*np.pi*xi) + 10 for xi in x)
```

**"Hata nerede?":** `Test_Optim.py` neden 0.968 hata veriyor? Fonksiyon Six-Hump Camel, hedef ise -2 verilmiş. Doğru hedef **-1.0316**.

### Vaktiniz azsa bu sırayla çalışın
1. ABC: adımlar, uygunluk ve olasılık hesabı (27 slaytla en geniş konu)
2. DE: mutasyon, çaprazlama ve seçim örneğini kâğıtta kendiniz çözün
3. KTGO: 9 adım ve `x = −b/2a`
4. Test fonksiyonlarının türleri ve minimumları
5. DE kodundaki üç parça

Tahmini en çok iyileştirecek şey **vize soruları veya geçmiş yılların finali**. Sınıftan birinden bulursanız klasöre atın, benzer sorulardan cevap anahtarlı bir deneme sınavı hazırlayayım.

---

## 4. bu slayttaki konuları youtube videosundan öğrenebilir miyim?

*26 Aralık, 22:43*

**ABC ve DE'yi evet, KTGO'yu hayır.** KTGO için video bulamadım, çünkü 2016'da yayımlanmış özel bir yöntem. Onu slayttan ve benim anlatımımdan çalışmanız gerekecek.

Videoları izlemedim, başlık ve açıklamalarına göre seçtim. İlk birkaç dakikada anlatımı beğenmezseniz diğerine geçin.

| Konu | Video | Dil |
|---|---|---|
| **ABC** | [Yapay Zeka - ABC Yapay Arı Kolonisi Algoritması](https://www.youtube.com/watch?v=ZDs5CThYllE) | Türkçe |
| **ABC, sayısal örnek** | [ABC Step-by-Step with Numerical Example](https://www.youtube.com/watch?v=SVXmJdLsN0M) | İngilizce |
| **DE, sayısal örnek** | [Differential Evolution Explained (Step-by-Step)](https://www.youtube.com/watch?v=Dx1zLWDZXsI) | İngilizce |
| **DE, yedek** | [Working Example of DE](https://www.youtube.com/watch?v=xQT5YjxgiZE) | İngilizce |
| **KTGO'nun kümeleme adımı** | [Fuzzy C Means Solved Example](https://www.youtube.com/watch?v=X7co6-U4BJY) | İngilizce |

DE için Türkçe video çıkmadı. YouTube'da "diferansiyel evrim algoritması" diye bir de siz arayın. İngilizce videolarda, varsa, otomatik çeviri altyazısını açabilirsiniz.

**İngilizce terimler**
- **ABC:** employed bee = işçi arı, onlooker bee = gözcü arı, scout bee = kâşif arı, food source = besin kaynağı
- **DE:** target vector = hedef (mevcut) birey, mutant/donor vector = mutant, trial vector = deneme bireyi

**Videoyla slayt farklıysa sınavda slaytı esas alın.** Örneğin DE mutasyonu çoğu kaynakta `x_r1 + F(x_r2 − x_r3)` diye yazılır, sizin slaytta ise `x_r3 + F(x_r1 − x_r2)`. Mantık aynı, yalnızca numaralar farklı. Daha önce belirttiğim slayt hataları bunun dışında.

**Önerdiğim sıra**
1. ABC'nin Türkçe videosunu izleyin, sonra ABC slaytlarına bakın.
2. DE videosunu izleyin, ardından verdiğim DE örneğini kâğıtta kendiniz çözün.
3. Kümeleme videosuna kısaca bakın. Fikri anlamanız yeterli, çünkü slaytta bulanık kümelemenin formülü yok.
4. KTGO'nun 9 adımını slayttan çalışın.

Video yalnızca konuyu anlamanızı sağlar, puanı elle soru çözmek getirir. Videolardan sonra yazın, size cevapsız sorular vereyim, siz çözün, ben kontrol edeyim.

---

## 5. yani neleri işlemişler?

*26 Aralık, 22:52*

Derste işlenenleri soruyorsanız, klasördeki dosyalara göre üç algoritma ve bir yan konu var:

1. **Yapay Arı Kolonisi (ABC), 5. sunum:** arıların besin arama davranışı, işçi, gözcü ve kâşif arı aşamaları, uygunluk ve rulet tekerleği hesabı, limit. Kodda hazır `beecolpy` kütüphanesiyle Six-Hump Camel fonksiyonunun minimumu bulunuyor.
2. **Test fonksiyonları, yine 5. sunumda:** tek modlu, çok modlu ve sabit boyutlu fonksiyonlar (F1–F23), formülleri ve grafikleri.
3. **Diferansiyel Gelişim (DE), 6. sunum:** genetik algoritmadan farkı, mutasyon, çaprazlama, seçim ve sayısal bir örnek. Kodda algoritma sıfırdan yazılmış.
4. **Kümeleme Tabanlı Optimizasyon (KTGO), 7. sunum:** bulanık kümeleme, parabol uydurma ve 9 adımlık algoritma. Kodda algoritmanın kendisi ve 4 fonksiyonla testi var.

**Eksik olan:** Sunumlar 5'ten başlıyor, yani büyük ihtimalle 1–4 numaralı konular da işlenmiş. Birinin **Genetik Algoritma** olduğunu tahmin ediyorum, çünkü DE slaytı onu biliyormuşsunuz gibi anlatıyor. Diğerlerini dosyalardan çıkaramıyorum. Hocanın sınıfta sözlü anlattıkları veya "burası çıkar" dediği yerler de bu dosyalarda görünmüyor.

Sınıftan birine şunu sorabilirsiniz:

> Selam, metasezgisel dersinin 1–4 numaralı slaytları sende var mı? Final hangi konulardan, bir de klasik mi, test mi, kod mu soracak?

Slaytları bulursanız klasöre ekleyin, onları da aynı şekilde sıfırdan anlatayım. Videolarda neler işlendiğini soruyorsanız, onları izlemedim. Yalnızca başlık ve açıklamalarını gördüm.

---

## 6. sunumu ve py kodlarını eşleştirir misin?

*26 Aralık, 22:52*

Sunum numaraları ve dosya adları şöyle eşleşiyor:

| Sunum | Kod |
|---|---|
| [5_ABC.pptx](5_ABC.pptx) | [ABC_test.py](Kodlar/ABC_test.py) |
| [6_DE.pptx](6_DE.pptx) | [DE_new.py](Kodlar/DE_new.py) ve [DE_code 2.py](Kodlar/DE_code%202.py) |
| [7_KTGO.pptx](7_KTGO.pptx) | [GOBC_PA 2.py](Kodlar/GOBC_PA%202.py) (algoritma) ve [Test_Optim.py](Kodlar/Test_Optim.py) (onu test eden dosya) |

### ABC → `ABC_test.py`

| Slayt | Kodda |
|---|---|
| 11–16: işçi, gözcü, kâşif arı ve formüller | Dosyada görünmez, hepsi `beecolpy` kütüphanesinin içinde. [Satır 21–22](Kodlar/ABC_test.py#L21-L22) yalnızca çağırır |
| 16: kâşif arı | [Satır 30](Kodlar/ABC_test.py#L30), `scout`: kaç kez kâşif arı çıktığı |
| 19: F1 Sphere | [Satır 4–8](Kodlar/ABC_test.py#L4-L8) |
| 21: F16 Six-Hump Camel | [Satır 12–13](Kodlar/ABC_test.py#L12-L13) |

### DE → `DE_new.py`
`DE_code 2.py` aynı algoritmadır, ek olarak grafik çizer.

| Slayt | Kodda |
|---|---|
| 5: NP, D, CR, F, G | `pop_size`, `len(bounds)`, `cr`, `F`, `iter` |
| 5: başlangıç (formül 1) | [Satır 51](Kodlar/DE_new.py#L51) |
| 5: üç farklı birey seçimi | [Satır 65–66](Kodlar/DE_new.py#L65-L66) |
| 5: mutasyon (formül 2) | [Satır 30–31](Kodlar/DE_new.py#L30-L31) |
| 6: çaprazlama (formül 3) | [Satır 41–46](Kodlar/DE_new.py#L41-L46), `j_rand` **yok** |
| 6: uygunluk | [Satır 74–76](Kodlar/DE_new.py#L74-L76) |
| 6: seçim (formül 4) | [Satır 78–82](Kodlar/DE_new.py#L78-L82), slaytta `≤`, kodda `<` |
| Slaytta yok | [Satır 35–37](Kodlar/DE_new.py#L35-L37), sınır dışına çıkanı sınıra çeker |

### KTGO → `GOBC_PA 2.py`

| Slayt 2'deki adım | Kodda |
|---|---|
| 1. Rastgele popülasyon, hata hesabı | [Satır 86–88](Kodlar/GOBC_PA%202.py#L86-L88) |
| 2. Bulanık kümeleme (şekli slayt 3'te) | [Satır 93](Kodlar/GOBC_PA%202.py#L93) |
| 3. Kümeleri sırala, en iyi 1/3'ü seç | [Satır 70](Kodlar/GOBC_PA%202.py#L70) ve [97–112](Kodlar/GOBC_PA%202.py#L97-L112) |
| 4. Parabol uydur (şekli slayt 4'te) | [Satır 122–124](Kodlar/GOBC_PA%202.py#L122-L124) |
| 5. Merkezi tepe noktasına taşı | [Satır 125–133](Kodlar/GOBC_PA%202.py#L125-L133), "daha iyiyse" kontrolü kodda **yok** |
| 6. Yeni popülasyon | [Satır 136–164](Kodlar/GOBC_PA%202.py#L136-L164) |
| 7. Sınırlarda tut | [Satır 168–172](Kodlar/GOBC_PA%202.py#L168-L172) |
| 8. Hata hesapla | [Satır 182](Kodlar/GOBC_PA%202.py#L182) |
| 9. Durdurma | [Satır 187–189](Kodlar/GOBC_PA%202.py#L187-L189) |
| Slaytta yok | [Satır 165](Kodlar/GOBC_PA%202.py#L165), en iyi noktanın yuvarlanmış halini ekler |

`Test_Optim.py`'deki fonksiyonların ikisi ABC sunumunun 21. slaytında var: `func` = F16 Camel, `func2` = F18 Goldstein-Price. `func3` ve `func4` slaytlarda yok.

**Nasıl çalışmalısınız:** Slaytı ve kodu yan yana açıp önce **DE**'den başlayın. Her formül kodda birkaç satıra denk geliyor, bu yüzden kod sorusu için en uygun konu o. ABC'de formülleri slayttan öğrenin, çünkü dosyada görünmüyorlar.

---

## 7. @v/ bunuda oku.

*26 Aralık, 22:56*

`v/` klasöründeki üç sunumu da okudum: **1. Optimizasyona Giriş, 2. Sezgisel Yöntemler, 3. Genetik Algoritma**. Genetik algoritmanın önceki konulardan biri olduğu tahminim doğru çıktı. **4 numaralı sunum iki klasörde de yok**, onu mutlaka isteyin. Parçacık Sürü (PSO) olabilir, ama bu yalnızca tahmin.

### 1. Optimizasyona giriş (1 (2).ppt)

**Modelin üç öğesi:** amaç fonksiyonu, karar değişkenleri, kısıtlar.

**Çözüm yolları:** analitik (türevle), algoritma, simülasyon, sezgisel (kesin çözüm bulunamayacak kadar karmaşıksa).

| Ayrım | Fark |
|---|---|
| Kısıtsız / kısıtlı | Değişkenlerde sınırlama var mı |
| Statik / dinamik | Tek dönem mi, çok dönem mi |
| Sürekli / kesikli | Gerçel sayı mı, tam sayı mı |
| Deterministik / stokastik | Hep aynı sonuç mu, rastgelelik var mı |

**Türev kuralları**
- Minimum ve maksimumda f'(x) = 0
- f''(x) > 0 ise **minimum**, f''(x) < 0 ise **maksimum**
- **Newton yöntemi:** `x_yeni = x − f'(x)/f''(x)`
- Örnek: f = x² − 6x + 11, x = 0 → 0 − (−6)/2 = **3**

**Türev kullanan algoritmalar:** 1. dereceden olanlar Gradient Descent, Momentum, Adam. 2. dereceden olanlar Newton, Sekant, BFGS. Adım çok küçükse arama yavaşlar, çok büyükse optimum kaçırılır.

**Bilinecek diğer noktalar**
- f(x)'in minimumu, −f(x)'in maksimumuyla aynı noktadadır.
- Doğrusal programlamada simpleks yöntemini **Dantzig (1947)** buldu.
- İyi algoritma: sağlam (robustness), verimli (efficiency), doğru (accuracy).

### 2. Sezgisel yöntemler (2 (1).ppt)

**Sezgisel:** en iyiyi garanti etmez, makul sürede iyi bir çözüm verir. Deterministik yöntemler yerel optimuma kolay takılır, stokastik olanlar uzayı daha geniş arar.

| Yöntem | Esin kaynağı | Ana fikir |
|---|---|---|
| **Karınca Kolonisi** | Yiyecek arayan karıncalar | Kısa yolda daha çok **feromen** birikir, o yol daha çok seçilir |
| **Tavlama Benzetimi** (Kirkpatrick, 1983) | Metalin ısıtılıp yavaş soğutulması | Sıcakken geniş, soğudukça yerel arama. Kötü çözüme geçme ihtimali hep vardır |
| **Tabu Arama** (Glover, 1986) | Hafıza | Tabu listesi aynı çözüme dönmeyi engeller. Kısa hafıza son çözümleri, uzun hafıza iyi çözümleri tutar |

**Filled fonksiyonu:** bulunan yerel minimumdan **daha alçak bir çukura** geçmeyi sağlar. Yerel minimumu bul → orada filled fonksiyonu kur → daha alçak bölgeye geç → tekrarla. `DE_code 2.py`'deki fonksiyon, 7. slayttaki örnekle aynı tiptedir.

### 3. Genetik algoritma (3_Genetik (1).pptx)
John Holland geliştirdi (1970'ler), Goldberg'in 1989 kitabı klasiktir.

**Terimler:** gen (en küçük bilgi), kromozom (bir çözüm), popülasyon (tüm çözümler), locus (genin yeri), jenerasyon (yeni nesil).

**Adımlar:** popülasyon oluştur → uygunluk hesapla → seç → çaprazla → mutasyon → tekrarla

- **Kodlama:** ikili, permütasyon (gezgin satıcı), değer, ağaç
- **Seçim:** deterministik, rulet, turnuva (rastgele ikiliden iyi olan)
- **Elitizm:** en iyiler hiç değişmeden aktarılır. Fazlası çeşitliliği azaltır.
- **Çaprazlama olasılığı:** 0.7 genelde iyi sonuç verir
- **Mutasyon:** yerel optimuma takılmayı önler, olasılığı 0.001–0.01

**Rulet örneği** (f = 15x − x²):

| Kromozom | x | f | Oran |
|---|---|---|---|
| 1100 | 12 | 36 | %16.5 |
| 0100 | 4 | 44 | %20.2 |
| 0001 | 1 | 14 | %6.4 |
| 1110 | 14 | 14 | %6.4 |
| 0111 | 7 | 56 | %25.7 |
| 1001 | 9 | 54 | %24.8 |

##### Sınavda en çok beklediğim soru (slayt 38–43)
Hoca bunu "İstenenler" diye soru biçiminde vermiş.
Kromozom = abcdef, **f = (a+c+e) − (b+d+f)**

1. **Uygunluk:** x1=435216 → -1, x2=173965 → -11, x3=248012 → 5, x4=908123 → 15. Sıra: **x4, x3, x1, x2**
2. **x4 ile x3, ortadan tek noktalı:** 908|123 ve 248|012 → **908012** ve **248123**
3. **x3 ile x1, 2. ve 4. genden iki noktalı:** 24|80|12 ve 43|52|16 → **245212** ve **438016**
4. **Yeni uygunluklar:** 16, 4, 0, 4. En iyi değer 15'ten **16'ya** çıktı.

##### Gezgin satıcı
Normal çaprazlama şehirleri tekrar ettirir, bu yüzden düzeltme gerekir: tekrar eden şehrin ilk geçtiği yere, gidilmeyen en küçük numaralı şehir yazılır. Örnek: 24170720 → **34156720**. Mutasyonda iki şehrin yeri değiştirilir.

### Slaytlardaki hatalar
- **2. sunum, slayt 4:** filled formülünde üs `+A‖x−x₁*‖²` olmalı. Slayt 8'deki grafik de ancak artı işaretle çıkıyor.
- **3. sunum, slayt 21:** 123459721 geçerli bir permütasyon değil. 1 ve 2 tekrar ediyor, 6 ve 8 yok.
- **3. sunum, slayt 37:** 2. ve 7. gen değişirse sonuç **61534207** olur. Slayttaki 67534210, 2. ve 8. genin değişmiş hali.
- **1. sunum, slayt 29:** doğrusal programlama başlığındaki örnek kareli terimler içerdiği için aslında doğrusal değil.

### Yeni çalışma sırası
1. **Genetik algoritma:** yukarıdaki soruyu bakmadan çözün
2. **ABC:** uygunluk, olasılık ve adımlar
3. **DE:** mutasyon, çaprazlama, seçim
4. **KTGO:** 9 adım ve tepe noktası
5. **Karınca, tavlama, tabu:** tablodaki kadar
6. **Giriş konuları:** tanımlar ve türev kuralları

2. sunumun 18. slaytında 20 algoritmalık bir konu listesi var, ödev veya sunum konularına benziyor. Arkadaşlarınıza 4. sunumla birlikte **bu listenin sınava dahil olup olmadığını** da sorun.

**Şimdi siz deneyin:** f = (a+c+e) − (b+d+f) için A = 620481 ve B = 317250. İkisinin uygunluğunu bulun, ortadan tek noktalı çaprazlayın ve yavruların uygunluğunu hesaplayın. Cevabınızı yazın, kontrol edeyim.

---

## 8. şimdi sana bir taktik vericem. slaytlarda hiçbir şeyi değiştirmemelisin. [bağlantı]

*26 Aralık, 22:58*

> şimdi sana bir taktik vericem. slaytlarda hiçbir şeyi değiştirmemelisin. 
>
> https://notx.berkayderin.com.tr/p/329f115a-6697-4781-9643-33db6f6096e7

Bu not planı baştan değiştiriyor. Bundan sonra slaytlardaki formülleri ve örnekleri **olduğu gibi** kullanacağım. Önceki mesajlarımdaki "slayt hataları" listelerini de sınavda uygulamayın, slaytta ne yazıyorsa onu yazın.

### Yeni çalışma planı

| Sıra | Konu | Neden |
|---|---|---|
| 1 | **PSO** | Vizedeki zor soru: formül + vektörel çizim |
| 2 | **DE** | "Hesaplama sorarım" demiş |
| 3 | **Genetik algoritma** | Vizede gen ve mutasyon sorusu çıkmış |
| 4 | **Sözel + algoritma örneği** | Vizenin ilk sorusu |
| 5 | **GOBC (KTGO)** | Sınava dahil |
| – | ABC | "Sormam" demiş, bırakın |

Vizedeki soruları aynen sorabileceğini de söylemiş. O yüzden önce onları ezbere çözebilir hale gelin.

### 1. PSO
4 numaralı sunum bende olmadığı için bunu **nottaki çözüme göre** anlatıyorum. Slayttaki gösterim farklıysa onu kullanın.

**Fikir:** her parçacık üç şeyin etkisiyle hareket eder: eski hızı (v), kendi en iyi yeri (pbest) ve sürünün en iyi yeri (gbest).
- `v_yeni = v + c1·r1·(pbest − x) + c2·r2·(gbest − x)`
- `x_yeni = x + v_yeni`

**Nottaki soru:** x=(2,2), v=(1,0), pbest=(3,4), gbest=(5,1), c1·r1 = c2·r2 = 0.5

| Çizilecek ok | Hesap | Nereden → nereye |
|---|---|---|
| Eski hız | (1, 0) | (2,2) → (3,2) |
| Bilişsel | 0.5·(1,2) = (0.5, 1) | (3,2) → (3.5,3) |
| Sosyal | 0.5·(3,−1) = (1.5, −0.5) | (3.5,3) → (5,2.5) |
| **v_yeni** | **(3, 0.5)** | **(2,2) → (5,2.5)** |

Okları uç uca ekleyin. Son okun ucu **x_yeni = (5, 2.5)** olur.

**Yorum soruları**
- r1 veya r2 küçükse ilgili ok kısalır, büyükse uzar.
- x = pbest = gbest ise yalnızca eski hız kalır.
- Vmax aşılırsa hız Vmax'a indirilir.

### 2. DE hesaplama (slayt 4–6)
- **Mutasyon:** `n = x_r3 + F·(x_r1 − x_r2)`
- **Çaprazlama:** rand ≤ CR veya j = j_rand ise mutanttan, aksi durumda mevcut kromozomdan
- **Seçim:** `f(x_u) ≤ f(x_i)` ise yeni, diğer durumlarda eski

**Slayt 4 düzeninde örnek:** f = x₁+x₂+x₃, F=0.5, CR=0.7, rand=(0.4, 0.9, 0.2), j_rand=1

| | Hedef | x_r1 | x_r2 | x_r3 | Fark | F·Fark | Toplam | **Yeni** |
|---|---|---|---|---|---|---|---|---|
| x₁ | 0.6 | 0.8 | 0.4 | 0.1 | 0.4 | 0.2 | 0.3 | **0.3** |
| x₂ | 0.5 | 0.3 | 0.5 | 0.7 | −0.2 | −0.1 | 0.6 | **0.5** (0.9 > 0.7, eski) |
| x₃ | 0.9 | 0.4 | 0.2 | 0.3 | 0.2 | 0.1 | 0.4 | **0.4** |
| f | 2.0 | | | | | | | **1.2** |

1.2 ≤ 2.0 olduğundan **yeni kromozom seçilir**. Soruda maksimum mu minimum mu istendiğine mutlaka bakın, slayt 4'teki örnekte büyük olan seçiliyor.

### 3. Genetik algoritma
- **Slayt 38–43:** uygunluk, sıralama, tek ve iki noktalı çaprazlama. Bakmadan çözebilmelisiniz.
- **Slayt 31, mutasyon:** seçilen gen ters çevrilir. 11**1**1 → 11**0**1
- **Slayt 16, rulet:** 169, 16, 121, 64, toplam 370 → %46, %4, %33, %17
- **Slayt 3, terimler:** gen, kromozom, popülasyon, locus, mutasyon, jenerasyon

### 4. Sözel soru (2. sunum)
- **Sezgisel nedir?** En iyi sonucu garanti etmeyen, ama makul sürede çözüm elde eden yöntemdir.
- **Neden gerekir?** Kesin çözüm tanımlı olmayabilir, anlaşılması basittir, öğrenme amaçlı kullanılabilir, formüller gerçek problemin zor yanlarını ihmal eder, verideki hata daha büyük sapmaya yol açabilir.
- **Algoritma örnekleri (slayt 16):**
  - Evrimsel: GA, DE
  - Yörünge tabanlı: Tavlama Benzetimi, Tabu Arama
  - Doğadan esinlenen: PSO, Gri Kurt

### 5. GOBC
Slayt 2'deki 9 adımı sırasıyla yazabilin. Kısaca: popülasyon → bulanık kümeleme → en iyi 1/3 küme → parabol uydur → merkezi minimuma taşı → yeni popülasyon → sınırda tut → hata hesapla → dur veya 2'ye dön.

### Şimdi siz çözün
1. **PSO:** x=(1,3), v=(1,1), pbest=(3,5), gbest=(5,1), c1·r1=0.5, c2·r2=0.25. v_yeni ve x_yeni nedir? Okları kâğıda çizin.
2. **GA:** f = (a+c+e) − (b+d+f), A=620481, B=317250. Uygunlukları bulun, ortadan çaprazlayın, yavruların uygunluğunu hesaplayın.

Cevaplarınızı yazın, kontrol edeyim. **PSO sunumunu (4 numara)** da klasöre ekleyin. En kritik konu o, notta geçen sınır düzeltme formülü de o slaytta.

---

## 9. kral eksik dosyalar varmış tüm dosyaları attım. tekrardan hepsini okur musun klasör…

*26 Aralık, 23:05*

> kral eksik dosyalar varmış tüm dosyaları attım. tekrardan hepsini okur musun klasör kodumu.

Hepsini okudum, **set artık tam**: 7 sunum ve 9 kod var. Dosyalarınızda hiçbir şeyi değiştirmedim.

- **Yeni gelenler:** [4_PSO.pptx](4_PSO.pptx), [GA.py](Kodlar/GA.py), [pso.py](Kodlar/pso.py), [PSO_new.py](Kodlar/PSO_new.py), [pso_cember.py](Kodlar/pso_cember.py)
- **Diğerleri:** içerikleri daha önce okuduklarımla aynı. `1.ppt` ve `2.ppt` farklı kayıtlar, ama slaytları değişmemiş.

### PSO, bu kez slayttan
Eberhart ve Kennedy geliştirdi (1995). Kuş sürüsünden esinlenir, her parçacık bir çözümdür.

**Formüller (slayt 14 ve 19)**
- `v_i+1 = v_i + c1·rand1·(pbest − x) + c2·rand2·(gbest − x)`
- `x(t+1) = x(t) + v(t+1)`
- Slayt 15'ten sonra pbest yerine **y**, gbest yerine **ŷ** yazılıyor.

**Sınır aşılırsa (slayt 19),** α ve r 0–1 arasında:
- Alt sınır: `x = x + α·r·(üst − alt)`
- Üst sınır: `x = x − α·r·(üst − alt)`
- Örnek: aralık [-5,5], x=6, α=0.5, r=0.4 → 6 − 0.5·0.4·10 = **4**

**Vektörel çizim (slayt 20):** x'ten v okunu çiz → ucuna c1r1(y−x) → onun ucuna c2r2(ŷ−x). x'ten son uca giden **kesikli ok** yeni konumu gösterir. Nottaki vize çözümüyle aynı sıra.

**Çözümlü örnek (slayt 23–24):** f = x² + 2x − 3, c1=c2=2, rand1=rand2=2, ilk hız 0

| | Başlangıç | f | Hız | Yeni |
|---|---|---|---|---|
| P1 (gbest) | 3 | 12 | 0 | 3 |
| P2 | 7 | 60 | 4·(3−7) = −16 | −9 |
| P3 | 5 | 32 | 4·(3−5) = −8 | **−3**, f = 0, optimum |

**Sözel bilgiler**
- c1 bilişsel, c2 sosyal katsayıdır. c1 + c2 = 4 iyi sonuç verir (slayt 18).
- Düşük c: uzaklarda dolaşır, yavaştır. Yüksek c: hızlıdır, ama hedefi kaçırabilir.
- vmaks = k · xmaks, k 0.1–1 arasındadır.
- Parçacık sayısı genelde 40–60'tır.
- Komşuluk türleri: coğrafik, sosyal, dairesel. Global ve lokal olmak üzere iki sürümü var.

### Slaytta işlemi tutmayan iki yer
Slaytı değiştirmiyorum, ama kâğıtta çözerken farklı sonuç bulup şaşırmayın:
- **Slayt 26:** 2 + 2·0.25·(1−3) + 2·0.1·(4−3) için slayt **0.2** ve konum **(2.6, 3.2)** diyor. Elle hesap **1.2** ve **(2.6, 4.2)** veriyor.
- **Slayt 24:** f(−9) için slayt **34** diyor, elle **60** çıkıyor. Optimum yine −3.

Slayt 26 vizedeki soruyla aynı tipte. Aynen çıkarsa hangi sonucun beklendiğini **hocaya veya arkadaşlarınıza sorun**. Sayılar farklıysa formülü normal uygulayın.

### Yeni kodların eşleşmesi

| Slayttaki konu | Kodda |
|---|---|
| PSO hız formülü | [pso.py:71](Kodlar/pso.py#L71), slaytta olmayan `w = 0.85` çarpanı var |
| PSO konum güncelleme | [pso.py:75](Kodlar/pso.py#L75) |
| PSO sınır düzeltme | [pso.py:78-82](Kodlar/pso.py#L78-L82), formül yerine değeri sınıra eşitliyor |
| GA turnuva seçimi | [GA.py:40-47](Kodlar/GA.py#L40-L47), 3 birey arasından |
| GA tek noktalı çaprazlama | [GA.py:50-60](Kodlar/GA.py#L50-L60) |
| GA mutasyon (biti çevir) | [GA.py:63-68](Kodlar/GA.py#L63-L68) |

- `PSO_new.py` aynı algoritmanın fonksiyon hali.
- `pso_cember.py` x²+y²=1 çemberi üzerinde noktalar buluyor.

**Çalıştıracaksanız**
- `GA.py` ilk satırın başındaki fazla `l` harfi yüzünden hata veriyor.
- `pso.py`'de pbest kopyalanmadığı için ([satır 57](Kodlar/pso.py#L57)) bilişsel terim hep 0 çıkıyor. `PSO_new.py`'de bu doğru yazılmış.

### Sıradaki soru
Vize tipinde, slayt 26 düzeninde: X=(2,1), pbest=(3,3), gbest=(5,2), v=(1,1), c1=c2=2.
- j=1: r1=0.5, r2=0.1
- j=2: r1=0.25, r2=0.5

Yeni hızı ve konumu bulun, okları çizin. Sonucu yazın, kontrol edeyim. Sonra aynı şekilde DE hesaplamasına geçeriz.

---

## 10. [bağlantı] bunuda tekrar oku.

*26 Aralık, 23:09*

> https://notx.berkayderin.com.tr/p/329f115a-6697-4781-9643-33db6f6096e7 bunuda tekrar oku.

Notu baştan sona tekrar okudum. Tek değişiklik **4_PSO.pptx'in eklenmesi**, hocanın söyledikleri ve vize bilgileri aynı. Sayfada hiçbir şeye dokunmadım.

Artık bütün slaytlar elimde olduğu için nottaki her maddeyi çalışılacak slaytla eşleştirebiliyorum:

| Notta yazan | Çalışılacak yer |
|---|---|
| Vize 3: zor formül + vektörel çizim | **4_PSO:** 14 (formül), 20 (çizim), 23–27 (örnekler) |
| "DE sor hesaplama" | **6_DE:** 4 (tablolu örnek), 5–6 (formüller) |
| Vize 2: genler ve mutasyon | **3_Genetik:** 3 (terimler), 16 (rulet), 18–22 (çaprazlama, mutasyon), 29–31 ve 38–43 (örnekler) |
| Vize 1: sözel + algoritma örneği | **2.ppt:** 12–13 (tanım, neden gerekli), 15–17 (türler ve örnekler) |
| "GOBC de dahil" | **7_KTGO:** 2 (9 adım), 3–4 (şekiller) |
| "Abc den sormam" | **5_ABC:** atlayın |

**1.ppt notta özellikle geçmiyor.** Sözel soru için model, kısıt, yerel ve global minimum tanımlarına bakmanız yeterli olur.

### Vize sorusunun devamı: Vmax ve sınır
Not "Vmax aşılırsa kısalt, sınır aşılırsa slayttaki formülü uygula" diyor. PSO sunumu gelince bunu da tamamlayabiliyoruz. Nottaki soruda v_yeni = (3, 0.5), x_yeni = (5, 2.5) çıkmıştı. Aşağıdaki sınır değerlerini örnek için ben seçtim:

- **Vmax = 2 olsaydı:** 3 > 2 olduğundan hız (2, 0.5) olur, x_yeni = (2,2) + (2, 0.5) = **(4, 2.5)**.
- **Vmax yok, aralık [0, 4.5] olsaydı:** 5 üst sınırı aşar. Slayt 19'a göre α=0.5, r=0.4 ile 5 − 0.5·0.4·(4.5 − 0) = **4.1**, x_yeni = (4.1, 2.5).

### Arkadaşlarınıza sorun
Hoca vize sorularını aynen sorabileceğini söylediği için en değerli bilgi bunlar:
1. Nottaki sayılar (x=(2,2), pbest=(3,4), gbest=(5,1)) vizedekiyle **aynı mı**, yoksa örnek mi? Nottan anlaşılmıyor.
2. Gen ve mutasyon sorusu ile sözel sorunun **tam metni** neydi?

İsterseniz vize düzeninde, cevap anahtarı ayrı bir **deneme sınavı** hazırlayayım: 1 sözel, 1 GA, 1 PSO çizimli, 1 DE hesaplama, 1 GOBC. Hazırlayayım mı?

---

## 11. tamma şimdi bana kısa ve net yazar mısın? nelere çalışmam gerek?

*26 Aralık, 23:11*

**Sırayla bunlara çalışın:**

1. **PSO** (4_PSO: slayt 14, 19, 20, 23–27)
   - Hız ve konum formülünü ezberleyin.
   - Okları çizin: eski hız → pbest oku → gbest oku → sonuç.
   - Vmax ve sınır aşımında ne yapıldığını bilin.

2. **DE** (6_DE: slayt 4–6)
   - Tek soruda üç adımı çözün: mutasyon → çaprazlama → seçim.

3. **Genetik algoritma** (3_Genetik: slayt 3, 16, 18–22, 29–31, 38–43)
   - Gen, kromozom, popülasyon ve mutasyon tanımları
   - Uygunluk ve rulet hesabı
   - Tek ve iki noktalı çaprazlama, mutasyon
   - 38–43'teki soruyu bakmadan çözün.

4. **GOBC** (7_KTGO: slayt 2–4)
   - 9 adımı sırasıyla yazın.
   - Parabol ve küme merkezinin ne işe yaradığını bilin.

5. **Sözel** (2.ppt: slayt 12–17)
   - Sezgisel nedir, neden gerekir?
   - Türleri ve her türe bir algoritma örneği

**Çalışmayın:** ABC, hoca sormayacağını söylemiş.

**Ezberlenecek formüller**
- PSO hız: `v_yeni = v + c1·r1·(pbest − x) + c2·r2·(gbest − x)`
- PSO konum: `x_yeni = x + v_yeni`
- DE mutasyon: `n = x_r3 + F·(x_r1 − x_r2)`
- DE çaprazlama: `rand ≤ CR` veya `j = j_rand` ise mutanttan, değilse eskiden
- DE seçim: `f(yeni) ≤ f(eski)` ise yeni kalır
- Rulet: `uygunluk / toplam uygunluk`

**Vaktiniz çok azsa** ilk üçünü yapın: PSO çizimi, DE hesabı, GA çaprazlama. Hoca sınavın vizedeki gibi olacağını söylemiş, vizede de PSO ve GA çıkmış.

---

## 12. bu 5'ine çalışmam yeterli mi?

*26 Aralık, 23:12*

**Evet, nota göre yeterli.** Hocanın söylediği her şey bu 5 konunun içinde. Yine de garanti veremem, çünkü elimdeki tek kaynak o not.

Riski azaltmak için iki küçük ekleme yapın:

1. **2.ppt, slayt 19–28:** Karınca Kolonisi, Tavlama Benzetimi ve Tabu Arama. Önceki listede bunları atlamıştım. Vizede "algoritma örneği" istendiği için her birini 2–3 cümleyle anlatabilin.
2. **1.ppt, yalnızca tanımlar:** amaç fonksiyonu, karar değişkeni, kısıt, yerel ve global minimum, deterministik ve stokastik farkı.

Notta kod sorusundan söz edilmiyor, o yüzden kodlara vakit ayırmayın.

**Okumak tek başına yetmez.** Şu dördünü slayta bakmadan kâğıtta yapabiliyorsanız hazırsınız:
- Bir PSO sorusunu hesaplayıp oklarını çizmek
- Bir DE sorusunu mutasyondan seçime kadar çözmek
- GA'da slayt 38–43'teki soruyu çözmek
- GOBC'nin 9 adımını yazmak

Takıldığınız olursa yazın, onu baştan anlatayım.

---

## 13. tamam bana pdf'ye bir not çıkartır mısın? tek bir pdf üzerinden soru cevap şekilde beni…

*26 Aralık, 23:14*

> tamam bana pdf'ye bir not çıkartır mısın? tek bir pdf üzerinden soru cevap şekilde beni sınava hazırlamalısın.

PDF hazır: [Final_Soru_Cevap.pdf](Final_Soru_Cevap.pdf). 14 sayfa, 59 soru-cevap ve sonunda 5 soruluk bir deneme sınavı var. Slaytlara dokunmadım, formülleri ve örnekleri olduğu gibi aldım.

| Sayfa | Bölüm | Öncelik |
|---|---|---|
| 1 | Formül kartı ve kontrol listesi | Son tekrar için |
| 2–4 | PSO, vektörel çizimiyle | Çok yüksek |
| 5–6 | Diferansiyel Gelişim (DE), hesaplamalı | Çok yüksek |
| 7–9 | Genetik Algoritma | Yüksek |
| 10 | GOBC, 9 adım | Orta |
| 11–12 | Sözel konular (karınca, tavlama, tabu, tanımlar) | Orta |
| 13–14 | Deneme sınavı ve cevap anahtarı | En son çözün |

**Nasıl çalışmalı?**
1. Cevabı elinizle kapatın, soruyu cevaplayın, sonra kontrol edin.
2. Hesap sorularını kâğıtta çözün. Özellikle 1.8 (PSO çizimi), 2.8–2.10 (DE) ve 3.12 (GA) sorularını bakmadan çözebilene kadar tekrarlayın.
3. Deneme sınavını nota bakmadan çözün.

**Bilmeniz gerekenler:**
- "Ek örnek" yazan sorularla deneme sınavını ben hazırladım, bunlar hocanın soruları değil.
- Üç slayt örneğinde yazan sayı elle hesaplananla tutmuyor: 1.9, 1.10 ve 2.8. Slayttaki değeri aynen bıraktım, altına "Dikkat" notu ekledim. Sonucu gerçekten değiştiren tek örnek 1.9: slaytta (2.6, 3.2), elle (2.6, 4.2) çıkıyor. Bunu sınavdan önce hocaya sorun.
- ABC notta yok, çünkü hoca sormayacağını söylemiş.

Takıldığınız sorunun numarasını yazın (örneğin "2.9"), adım adım anlatayım. Deneme sınavındaki cevaplarınızı gönderirseniz kontrol de ederim.

---

## 14. her şey tamam mıdır?

*26 Aralık, 23:21*

Evet, şimdi tamam. Son kontrolde üç eksik buldum ve [Final_Soru_Cevap.pdf](Final_Soru_Cevap.pdf) dosyasını güncelledim. Hâlâ 14 sayfa ve 59 soru; dosya açıksa kapatıp yeniden açın.

**Eklediklerim:**
- **3.13:** GA sunumunun 37. slaytındaki mutasyon örneği (60534217 → 67534210). En önemli eksik buydu, çünkü vizede gen ve mutasyon sorusu çıkmıştı.
- **1.4:** PSO'da başlangıç konumu ve hızının hangi aralıktan seçildiği (slayt 22).
- **1.1:** PSO'nun kullanım alanları (slayt 4).

**Kontrol sonucu:**
- Slaytlarınız ve kodlarınız değişmedi, klasöre yalnızca bu PDF eklendi.
- PSO, DE, GA ve GOBC sunumlarını slayt slayt PDF'le karşılaştırdım, sorulabilecek başka eksik görmedim.
- 1.ppt ve 2.ppt'yi bu turda yeniden taramadım. Bu ikisinden yalnızca sınavda çıkabilecek tanımları ve algoritmaları aldım, her slayt PDF'te yok.

**"Dikkat" notları:** Slayttaki sayının elle hesapla tutmadığı yerler artık dört: 1.9, 1.10, 2.8 ve yeni eklenen 3.13. Cevaplarda slayttaki değer aynen duruyor, notlar benim eklemem. Kafanızı karıştırırsa söyleyin, kaldırayım. 1.9 ve 3.13'te sonuç da değiştiği için hocaya sorabilirseniz iyi olur.

PDF'in tamam olması tek başına yetmez, hesap sorularını elle çözmeniz gerekiyor. 1.8 ile başlayın, takıldığınız adımı yazın, oradan devam edelim.

---

## 15. cevap anahatrını düzgnücene yazar mısın?

*26 Aralık, 23:23*

Cevap anahtarını baştan yazdım: [Final_Soru_Cevap.pdf](Final_Soru_Cevap.pdf), sayfa 14–16. Dosya açıksa kapatıp yeniden açın. Önceki 13 sayfanın içeriği aynı kaldı, PDF 16 sayfa oldu.

Eskisi "5.1'e bakın" gibi yönlendirmelerden ve kısa sonuçlardan oluşuyordu. Şimdi her cevap sınav kâğıdına yazacağınız gibi: verilenler, formül, ara işlemler ve sonuç.

| Soru | Sonuç |
|---|---|
| 1. Sözel | Tanım, üç sebep ve karınca kolonisi örneği tam metin olarak yazıldı |
| 2. Genetik | A = 7, B = −5. Yavrular 620905 → −10 ve 317481 → 12. Mutasyon 680421 → −5 |
| 3. PSO | v = (2.6, 3), x = (4.6, 4). V<sub>maks</sub> = 2.5 olursa x = (4.5, 3.5) |
| 4. DE | Mutant (1, 0, 1.5), deneme (1, 1, 1.5). 4.25 ≤ 14, deneme seçilir |
| 5. GOBC | 9 adım tam yazıldı. Tepe x = 2, merkez 3'ten 2'ye taşınır |

Hesap sonuçlarını ayrıca kodla kontrol ettim, hepsi tutuyor.

**Sınavda işinize yarayacak iki şey:**
- Önce formülü yazın, sonra sayıları yerine koyun. İşlem hatası yapsanız bile yöntemi bildiğiniz görünür.
- PSO çiziminde r değerleri iki boyutta farklıysa oklar pbest ve gbest'e tam paralel çıkmaz. Bu bir hata değildir, 3. soruda da böyle.

Deneme sınavını önce anahtara bakmadan çözün. Cevaplarınızı buraya yazarsanız tek tek kontrol ederim.

---

## 16. deneme sınavında her sorunun altında soru cevap şeklinde ilerlemelisin.

*26 Aralık, 23:29*

Deneme sınavı artık soru-cevap şeklinde ilerliyor: her şıkkın cevabı hemen altında. Ayrı cevap anahtarını kaldırdım, sayfa çevirmenize gerek yok. Güncel dosya: [Final_Soru_Cevap.pdf](Final_Soru_Cevap.pdf) (açıksa kapatıp yeniden açın).

| Sayfa | Sorular |
|---|---|
| 13 | Soru 1 Sözel (a–c), Soru 2 Genetik algoritma (a–d) |
| 14 | Soru 3 PSO (a–c), çizimiyle |
| 15 | Soru 4 Diferansiyel gelişim (a–c), Soru 5 GOBC (a–b) |

- 1. ve 4. soruları şıklara böldüm. Örneğin DE sorusu artık mutasyon, çaprazlama ve seçim diye üç adımda ilerliyor.
- Soruların sayıları ve sonuçları aynı.
- Hiçbir soru iki sayfaya bölünmüyor, PDF toplam 15 sayfa.
- Konu anlatımı bölümleri (sayfa 2–12) değişmedi.

Cevaplar artık hemen altta göründüğü için çözerken sayfanın altını bir kâğıtla kapatın, şık şık aşağı kaydırın.

---

## 17. sadece final sınavına yönelik hazırladın değil mi?

*26 Aralık, 23:33*

Evet, sadece final için hazırladım. Kapsamı da NotX notunuzda hocanın söylediklerine göre belirledim:

| Notunuzda yazan | PDF'teki karşılığı |
|---|---|
| "DE sor hesaplama" | Bölüm 2, hesaplamalı |
| PSO ve GA, vizede sorulan sorular | Bölüm 1 ve 3 |
| GOBC dahil | Bölüm 4 |
| Vizedeki gibi sözel soru ve algoritma örneği | Bölüm 5 |
| "Abc den sormam" | Koymadım |

PDF'te vize konuları da var. Bunun nedeni, notunuza göre finalin vizeye benzeyecek olması ve hocanın aynı soruları sorabileceğini şakayla söylemesi.

**Emin olamayacağım noktalar:**
- Elimde resmî bir sınav kapsamı yok, yalnızca notunuz ve slaytlar var. Çıkacak soruları garanti edemem.
- Sözel bölüm en belirsiz kısım. Hocanın hangi tanımı soracağı belli olmadığı için 1.ppt ve 2.ppt'den en olası olanları seçtim.
- Python kodlarından soru koymadım. Hoca kod da sorabileceğini söylediyse yazın, ekleyeyim.

Vaktiniz azsa önce PSO ve DE'yi, sonra GA'yı bitirin. GOBC'nin 9 adımını ve sözel konuları en sona bırakabilirsiniz.

---

## 18. sorulardan ve cevapların hesaplamaları doğru mu?

*26 Aralık, 23:42*

Evet, hesaplar doğru. Hesaplı soruların hepsini kodla baştan çözdürdüm, **benim hazırladığım sorularda ve deneme sınavında hata çıkmadı**. Kontrol ettiklerim:

- **PSO:** 1.8, 1.9, 1.10, 1.12, 1.13
- **DE:** 2.8, 2.9, 2.10
- **GA:** 3.7, 3.9, 3.11, 3.12, 3.13
- **GOBC:** 4.5
- **Deneme sınavı:** 2, 3, 4 ve 5. sorular

Elle hesapla tutmayan sayılar yalnızca **slayttan gelen dört örnekte** var. Slaytları değiştirmememi istediğiniz için bunları olduğu gibi bıraktım, PDF'te altlarında "Dikkat" notu var:

| Soru | Slaytta | Elle hesapta | Sonuç değişiyor mu? |
|---|---|---|---|
| 1.9 PSO | x = (2.6, 3.2) | x = (2.6, 4.2) | **Evet** |
| 1.10 PSO | f(−9) = 34 | f(−9) = 60 | Hayır, optimum yine x = −3 |
| 2.8 DE | f = 3.28 | f = 3.46 | Hayır, yine yeni kromozom seçilir |
| 3.13 GA mutasyon | 67534210 | 61534207 | **Evet** |

2.8'de "Dikkat" notunda yazmayan küçük bir ayrıntı daha var: bazı değerler son basamakta 0.01–0.02 oynuyor. Örneğin 0.58 − 0.66 elle −0.08 eder, slaytta −0.07 yazar. Tabloyu slaytla karşılaştırdım, PDF'teki sayılar slayttakiyle aynı. Muhtemelen slaytta yuvarlanmış sayılar kullanılmış, siz çözerken yanlış yaptığınızı düşünmeyin.

**Sınavda ne yapmalı?** Sayılar farklıysa formülü normal uygulayın. Soru slayttaki örneğin aynısıysa işlemleri açıkça yazın, böylece sonuç slayttakinden farklı çıksa da yönteminiz görünür. 1.9 ve 3.13'ü hocaya ya da dersi alan bir arkadaşınıza sorabilirseniz en sağlamı olur.

---

## 19. soruları cevaplarını çözerken hiç bilmeyene göre basitcene hesaplatıyorsun değil mi?

*26 Aralık, 23:44*

Önceki hali tam öyle değildi: bazı sorularda yalnızca tablo ve sonuç vardı. **Şimdi evet**, hesap sorularını hiç bilmeyen birinin takip edebileceği şekilde yeniden yazdım. Dosya aynı: [Final_Soru_Cevap.pdf](Final_Soru_Cevap.pdf) (açıksa kapatıp yeniden açın), artık 18 sayfa.

**Eklediklerim:**
- **Sayfa 2, "Hiç bilmeyenler için":** Dört algoritmanın günlük dilde ne yaptığını anlatıyor. (2, 3), f(3), r, ≤ ve 1101 gibi yazımların nasıl okunduğunu da örnekle gösteriyor.
- **Yeşil "Adım adım" kutuları:** 11 hesap sorusunda her sayının nereden geldiği sırayla yazıyor (1.8, 1.9, 1.10, 2.8, 2.9, 2.10, 3.7, 3.11, 3.12, 3.13 ve denemedeki PSO sorusu).
- **Küçük açıklamalar:** 1.12, 1.13, 3.9, 4.5 ile denemedeki GA ve GOBC sorularına ara işlemleri ekledim.

Örneğin 1.8'deki PSO sorusu artık şöyle ilerliyor:
1. Kendi en iyisiyle farkı bul: (3−2, 4−2) = (1, 2). 0.5 ile çarp: (0.5, 1).
2. Sürünün en iyisiyle farkı bul: (5−2, 1−2) = (3, −1). 0.5 ile çarp: (1.5, −0.5).
3. Eski hız (1, 0) ile birlikte üçünü topla: (3, 0.5). Bu yeni hız.
4. Eski konuma ekle: (2+3, 2+0.5) = (5, 2.5). Bu yeni konum.

Eklediğim ara adımları da kodla kontrol ettim, hata yok. Slaytlardaki formüller ve örnekler aynı kaldı.

**Nereden başlamalı?** Önce 2. sayfayı okuyun, sonra 1.8'i kutuya bakarak bir kez, bakmadan bir kez çözün. Anlamadığınız satır olursa soru numarasıyla yazın, daha da basit anlatayım.

---

## 20. bu hocanını dediğine göre çıkacak diye yıldız at.

*26 Aralık, 23:49*

Yıldızları ekledim: [Final_Soru_Cevap.pdf](Final_Soru_Cevap.pdf) (açıksa kapatıp yeniden açın). Turuncu yıldızlar soru numarasının altında, tam liste de ilk sayfadaki tabloda. Soru ve cevaplar değişmedi.

**★★ Hocanın söylediğiyle doğrudan eşleşenler (önce bunlar)**

| Notunuzdaki söz | Sorular |
|---|---|
| "zor olan formülün sorusuydu ve onun vektörel çözümünü çizin" | 1.3, 1.8 |
| "DE sor hesaplama" | 2.4, 2.8, 2.9, 2.10 |
| "genler ve mutasyon gibi kolay bi soruydu" | 3.2, 3.10 |

**★ Aynı konudan gelebilecekler**

| Notunuzdaki söz | Sorular |
|---|---|
| "Pso ga tekrar çalış" | 1.5, 1.6, 1.7, 1.9, 1.12, 1.13, 3.9, 3.12 |
| "GOBC de dahil" | 4.2 |
| "sözel soru vardı ve algoritma örneği istemişti" | 5.1, 5.4, 5.5 |

**Dikkat etmeniz gerekenler:**
- **Yıldız "kesin çıkacak" demek değil.** Hoca konu ve soru tipi söylemiş, tek tek soru vermemiş. Hangi sorunun hangi söze uyduğunu ben eşleştirdim.
- **1.5, 1.6 ve 1.7 bu yüzden tek yıldızlı.** Notunuzdaki "Hocanın bu çizimle ölçmek istediği şeyler" kısmı, hocanın sözünden çok yapay zekâ cevabına benziyor. Sonunda "İstersen bu örneği… dönüştürebilirim" yazıyor.
- **1.8'deki sayılar** vizedeki gerçek sayılar olmayabilir. Sayıları değil, yöntemi öğrenin.

Vizede çıkan sözel soruyu hatırlıyorsanız ya da bir arkadaşınızdan öğrenebilirseniz yazın. Hoca vize sorularını aynen sorabileceğini söylediği için onu da ★★ olarak eklerim.

---

## 21. slaytı boşver. sen sadece final sınavına uygun.

*27 Aralık, 00:15*

[Final_Soru_Cevap.pdf](Final_Soru_Cevap.pdf) artık yalnızca finale göre: 15 sayfa, 41 soru ve sonunda deneme sınavı (dosya açıksa kapatıp yeniden açın).

**Neler değişti?**
- Slayt numaralarını ve slaytla ilgili notları kaldırdım.
- Sorulma ihtimalini düşük gördüğüm 18 soruyu çıkardım. Örneğin komşuluk türleri, elitizm, kodlama türleri, filled fonksiyonu ve problem sınıflandırması artık yok.
- 1.11'e vektörel çizim ekledim, çünkü vizede hesapla birlikte çizim de istenmişti.
- DE hesap soruları artık en kolayından başlıyor.
- Yıldızlar duruyor, ama soru numaraları değişti. Güncel liste ilk sayfada.

**Slayttan farklı olan sonuçlar:** Bu dört soruda artık doğru hesap yazıyor. Slayta bakarsanız başka sayı görürsünüz, şaşırmayın.

| Soru | PDF'te (doğru hesap) | Slaytta |
|---|---|---|
| 1.11 PSO | x = (2.6, 4.2) | (2.6, 3.2) |
| 1.12 PSO | f(−9) = 60 | 34 |
| 2.7 DE | f = 3.47 | 3.28 |
| 3.8 GA mutasyon | 61534207 | 67534210 |

**Çalışma sırası:**
1. Sayfa 2'yi okuyun.
2. ★★ sorular: 1.3, 1.8, 2.4, 2.6, 2.7, 2.8, 3.2, 3.6.
3. ★ sorular.
4. Deneme sınavı (sayfa 13–15), cevapları kapatarak.

Hangi soruların kalacağına notunuzdaki hoca sözlerine bakarak ben karar verdim. Çıkardığım bir konuyu hoca derste vurguladıysa söyleyin, geri eklerim.

---

## 22. deneme sınavı 1 ve deneme sınav 2 ve deneme sınavı 3 yap ki ben daha iyi pekiştireyim…

*27 Aralık, 00:19*

> deneme sınavı 1 ve deneme sınav 2 ve deneme sınavı 3 yap ki ben daha iyi pekiştireyim finalleri

Üç deneme sınavı da hazır, hepsi aynı PDF'in sonunda: [Final_Soru_Cevap.pdf](Final_Soru_Cevap.pdf) (21 sayfa, açıksa kapatıp yeniden açın). Her birinde vize düzeninde 5 soru var: sözel, genetik, PSO çizimi, DE ve GOBC. Cevaplar her şıkkın hemen altında.

| Deneme | Sayfa | Ne pekiştiriyor? |
|---|---|---|
| **1 (temel)** | 13–15 | Formülleri yerine koyma, tek noktalı çaprazlama, karınca kolonisi |
| **2 (orta)** | 16–18 | Maksimize, eksi yönde hareket, iki noktalı çaprazlama, tavlama |
| **3 (tuzaklı)** | 19–21 | V<sub>maks</sub> ve sınır aşımı, rulet, j<sub>rand</sub> tuzağı, hedefin kazandığı DE sorusu, tabu arama |

Deneme 2 ve 3'teki hesapları ayrıca kodla kontrol ettim, hepsi doğru. Soruları ben hazırladım, hocanın gerçek soruları değiller. 1–12. sayfalardaki konu soruları aynı kaldı.

**Nasıl çözmeli?**
1. Önce ★★ sorulara çalışın, sonra Deneme 1'i çözün.
2. Yanlış yaptığınız sorunun konusuna dönün: PSO için 1.8, DE için 2.6, GA için 3.6 ve 3.7, GOBC için 4.2.
3. Deneme 2'yi ertesi gün, Deneme 3'ü sınavdan bir gün önce çözün. Vaktiniz azsa arka arkaya da olur.
4. Çözerken cevapları bir kâğıtla kapatın ve PSO çizimini mutlaka elle yapın.

Cevaplarınızı "Deneme 1, soru 3: …" diye buraya yazarsanız kontrol eder, hatanın hangi adımda olduğunu gösteririm.

---

## 23. tuzaklı felan değil. ben hocanın soracağı tarz istiyorum. pdf'lerde ne öğretiyorsa sadece…

*27 Aralık, 00:22*

> tuzaklı felan değil. ben hocanın soracağı tarz istiyorum. pdf'lerde ne öğretiyorsa sadece onlardan sorar.

Üç deneme sınavını baştan yazdım. "Tuzaklı/kolay/orta" ayrımı kalktı. Sorular artık hocanın derste çözdüğü örneklerle aynı kalıpta, sadece sayıları farklı. Güncel dosya: [Final_Soru_Cevap.pdf](Final_Soru_Cevap.pdf) (21 sayfa).

| | Deneme 1 (s. 13–15) | Deneme 2 (s. 16–18) | Deneme 3 (s. 19–21) |
|---|---|---|---|
| **Sözel** | Sezgisel algoritma, sebepleri, karınca kolonisi | Deterministik ve stokastik yöntemler, tavlama benzetimi | Optimizasyonun öğeleri, DE ile GA farkı, tabu arama |
| **GA** | 6 genli kromozomlar: sıralama, tek ve iki noktalı çaprazlama | 15x − x²: rulet, çaprazlama, mutasyon | Gezgin satıcı: çaprazlama, standartlaştırma, mutasyon |
| **PSO** | Hız ve konum hesabı, vektörel çizim | Hız, konum ve çizim; P1, P2, P3 ile bir iterasyon | Hız, konum ve çizim; psikolojik uzlaşma |
| **DE** | Mutasyon, çaprazlama, seçim | Aynı adımlar, farklı sayılar | Aynı adımlar, bu kez eski kromozom kalıyor |
| **GOBC** | 9 adım | Özellikleri, kümeleme yöntemi, eğri uydurma | İç ve dış bükey eğri, yeni popülasyon, durma koşulu |

- **Çıkardığım konu:** GOBC'deki parabol tepe noktası hesabını hem konu kısmından hem denemelerden sildim. Derste bu hesap öğretilmiyor, yalnızca eğrinin neden uydurulduğu anlatılıyor.
- **Cevaplar:** Her sorunun cevabı hemen altında. Denemelerdeki hesapların sonuçlarını kodla da kontrol ettim.
- **Unutmayın:** Bu soruları hocanın örneklerine bakarak ben hazırladım, gerçek sınav soruları değiller.

Önce Deneme 1'i cevapları kapatıp kâğıtta çözün. Takıldığınız soruyu bana yazarsanız o konuyu baştan anlatırım.

---

## 24. sınavdaki gibi direkt soruyorsun değil mi?

*27 Aralık, 00:29*

Evet, denemelerdeki sorular doğrudan soruluyor: "Parçacığın yeni hızını ve yeni konumunu hesaplayın", "Çaprazlama: yeni kromozomu oluşturun" gibi. Soruda ipucu yok, çözüm adımları yalnızca cevap kısmında.

Kontrol ederken bu düzene uymayan iki yer buldum ve düzelttim:
- **DE soruları (üç denemede de):** Popülasyon tablosu cevabın içindeydi, cevabı kapatınca sorunun verileri de kapanıyordu. Tablo artık soruda, şıklardan önce.
- **Deneme 3, GA sorusu:** d şıkkı, c şıkkının cevabını yazıyordu. Artık "Standartlaştırılan ilk yavrunun ikinci ve beşinci genlerini değiştirerek mutasyon yapın" diye soruyor.

[Final_Soru_Cevap.pdf](Final_Soru_Cevap.pdf) güncellendi, hâlâ 21 sayfa.

Gerçek sınavla arasında iki fark var:
- **Soru kalıbı:** Vize kâğıdını görmedim. Soruları hocanın dersteki örneklerine ve sizin notunuzdaki vize bilgilerine göre yazdım. Finaldeki soru sayısı ve cümleler farklı olabilir.
- **Cevapların yeri:** İstediğiniz gibi her sorunun hemen altında. Çözerken sayfayı bir kâğıtla kapatıp şık şık aşağı kaydırın.

Vize kâğıdının fotoğrafı sizde veya bir arkadaşınızda varsa atın, denemeleri ona göre düzenlerim. Hoca vizedeki soruları aynen sorabileceğini söylediği için çok işinize yarar.

---

## 25. notx'e göre sorucam dediklerine yıldız attın değil mi? büyük yıldız at. önemli.

*27 Aralık, 00:44*

Evet, yıldızlar NotX'teki notunuza göre. Şimdi büyüttüm: hocanın soracağını söylediği veya vizede sorduğu soru tiplerinde artık büyük bir ★ var.

| NotX'te yazan | Büyük yıldızlı sorular |
|---|---|
| "DE sor hesaplama" | 2.4, 2.6, 2.7, 2.8 |
| "Zor olan formülün sorusu ve vektörel çözümü" (PSO) | 1.3, 1.8 |
| "Genler ve mutasyon gibi kolay bi soru" (GA) | 3.2, 3.6 |
| "GOBC de dahil" | 4.2 (9 adım) |
| "Sözel soru vardı ve algoritma örneği istemişti" | 5.4 |
| "Abc den sormam" | Notta yok |

- **Düzelttiğim eksik:** 4.2 ve 5.4'te küçük yıldız vardı. Notunuzla doğrudan eşleştikleri için ikisini de büyük yıldıza çıkardım.
- **Küçük yıldız:** Hocanın doğrudan söylemediği ama aynı konudan gelebilecek sorular: 1.5, 1.6, 1.7, 1.9, 1.10, 1.11, 3.5, 3.7, 5.1 ve 5.5.
- **Denemeler:** Yıldız koymadım, çünkü oradaki soruların hepsi zaten bu konulardan.

Hoca GOBC için yalnızca "dahil" demiş, ne soracağını söylememiş. 9 adımı en olası soru olarak ben seçtim, vaktiniz kalırsa 4.1, 4.3 ve 4.4'e de bakın.

Önce büyük yıldızlı 10 soruyu bitirin, sonra küçük yıldızlılara geçin. Hesap ve çizim sorularını (1.8, 2.6, 2.7, 2.8) mutlaka kâğıtta çözün.

Güncel dosya: [Final_Soru_Cevap.pdf](Final_Soru_Cevap.pdf)

---

## 26. tamam onuda farklı iişaret yap. soru gelebilir. hocanın gelecek dediği şeklinde yaparsan…

*27 Aralık, 00:47*

> tamam onuda farklı iişaret yap. soru gelebilir. hocanın gelecek dediği şeklinde yaparsan daha iyi olur.

İki grubun işareti artık tamamen farklı ve her sorunun sağında hangi gruptan olduğu yazıyor:

| İşaret | Etiket | Sorular |
|---|---|---|
| Büyük turuncu ★ | **Hoca gelecek dedi** | 1.3, 1.8, 2.4, 2.6, 2.7, 2.8, 3.2, 3.6, 4.2, 5.4 |
| Mavi yuvarlak **?** | **Soru gelebilir** | 1.5, 1.6, 1.7, 1.9, 1.10, 1.11, 3.5, 3.7, 4.1, 4.3, 4.4, 5.1, 5.5 |

- **GOBC:** Önceden işaretsiz olan 4.1, 4.3 ve 4.4'e de "Soru gelebilir" işareti koydum. Böylece GOBC'deki bütün sorular işaretli oldu.
- **İlk sayfa:** İşaretlerin anlamı ve hangi konuda hangi soruların işaretli olduğu tabloda yazıyor.
- **"Hoca gelecek dedi" ne demek:** Hoca bu soruları birebir söylemedi. Notunuzdaki konu ve soru tiplerine uyan soruları ben eşleştirdim, sınavda sayılar ve cümleler farklı olabilir.

Önce ★, sonra **?** işaretlileri çalışın. İkisi bitince Deneme 1'e geçin.

Güncel dosya: [Final_Soru_Cevap.pdf](Final_Soru_Cevap.pdf) (21 sayfa)

---

## 27. son kez bir daha kontrol et. fotokopi çıkartıcam

*27 Aralık, 00:49*

Kontrol bitti, [Final_Soru_Cevap.pdf](Final_Soru_Cevap.pdf) fotokopiye hazır. Bu kontrolden önce çıktı aldıysanız onu kullanmayın, dosya az önce değişti.

**Hesaplar:** PDF'teki işlemleri kodla yeniden hesaplattım, PSO, DE ve GA sorularını da baştan çözdürdüm. Yanlış sonuç çıkmadı.

**Bu kontrolde düzelttiklerim:**
- **2.7 ve 2.8:** Sorunun sayıları yalnızca cevaptaki tabloda duruyordu. Artık sorunun içinde.
- **3.7:** Hangi kromozomların nasıl çaprazlanacağı soruda yazmıyordu, ekledim.
- **Siyah-beyaz baskı:** Yıldızları, tablo çizgilerini ve grafiklerdeki sayıları koyulaştırdım. "Hoca gelecek dedi" artık koyu zeminde beyaz yazı, "Soru gelebilir" ise beyaz zeminde çerçeveli, yani renksiz de ayırt ediliyor.

**Fotokopicide:**
- A4 ve siyah-beyaz yeterli.
- 21 sayfa var, arkalı önlü 11 yaprak eder.
- "Gerçek boyut" ya da %100 seçtirin. Bir yaprağa iki sayfa sığdırmayın, grafiklerdeki yazılar çok küçülür.

Bir hatırlatma: "Hoca gelecek dedi" işaretleri sizin notunuzdaki sözlere dayanıyor, soruların birebir aynısının çıkacağı anlamına gelmiyor.

Sınavda başarılar! Çalışırken takıldığınız sorunun numarasını yazın, baştan anlatayım.

---

## 28. deneme sınavında hangi formülleri kullanıyorsan onlarıda yazmalısın. bu formülü…

*27 Aralık, 00:52*

> deneme sınavında hangi formülleri kullanıyorsan onlarıda yazmalısın. bu formülü kullanıyoruz diye adım adım.

Üç denemedeki her hesap ve çizim şıkkına kullandığımız formülü ekledim. Cevaplar artık şu sırayla ilerliyor:

1. **Kullandığımız formül:** Çerçeveli kutuda formülün kendisi.
2. **Adım adım:** Sayıların formülde nereye konduğu ve işlemin sonucu.
3. **Tablo:** Kalan satırlar aynı yolla çözülmüş halde.

| Konu | Kutuda yazan |
|---|---|
| **GA** | f(x) formülü, oran ve kümülatif formülleri; çaprazlama, rulet, standartlaştırma ve mutasyon kuralları |
| **PSO** | Hız ve konum formülleri; çizimde her okun formülü |
| **DE** | Mutasyon, çaprazlama ve seçim formülleri |

Örneğin Deneme 1'in PSO sorusu artık şöyle çözülüyor:
- **Hız formülüne koy:** v = 1 + 2×0.5×(3−2) + 2×0.1×(5−2)
- **Hesapla:** v = 1 + 1 + 0.6 = **2.6**
- **Konum formülüne koy:** x = 2 + 2.6 = **4.6**

Çaprazlama ve rulet gibi işlemlerin formülü yok, o şıklarda kutunun başlığı "Kullandığımız kural". Sözel sorularda ve GOBC'de hesap olmadığı için kutu koymadım.

Hesapları yeniden kontrol ettim, hata çıkmadı.

**Fotokopi için:** Dosya değişti, önceki çıktıyı kullanmayın. Not artık 26 sayfa, arkalı önlü 13 yaprak eder. Denemeler 13, 18 ve 23. sayfalarda başlıyor.

Güncel dosya: [Final_Soru_Cevap.pdf](Final_Soru_Cevap.pdf)

---

## 29. tamam süpersin. senden istediğim tekrar bi kontrol eder misin?

*27 Aralık, 00:55*

26 sayfanın hepsini tekrar kontrol ettim. Hesaplarda hata çıkmadı ama iki yazım hatası bulup düzelttim:

- **Sayfa 9, soru 3.6 (mutasyon):** Permütasyon örneğinde 7 iki kez geçiyordu, oysa her sayı bir kez geçmeli. Hata ders sunumundaki örnekten gelmiş, önceki kontrollerimde de gözümden kaçmış. Doğrusu: 1 **2** 3 4 5 6 7 **8** 9 → 1 **8** 3 4 5 6 7 **2** 9.
- **Sayfa 2:** Kullanılan işlemler arasında bölme yazmıyordu, rulet sorusunda gerektiği için ekledim.

**Kontrol ettiklerim:**
- **Hesaplar:** İşlemler, formüle konan sayılar ve "doğru/yanlış" karşılaştırmaları tutuyor.
- **Çizimler:** Denemelerdeki ve 1.11'deki okların başlangıç ve bitiş noktaları hesapla aynı.
- **İşaretler:** İlk sayfadaki ★ ve **?** listesi, soruların yanındaki etiketlerle aynı.
- **Baskı:** A4, siyah-beyazda okunuyor, kesilen veya taşan yazı yok.

**Fotokopi:** Güncel dosya [Final_Soru_Cevap.pdf](Final_Soru_Cevap.pdf), 26 sayfa, arkalı önlü 13 yaprak. 26 sayfalık önceki halini bastırdıysanız yalnızca 2. ve 9. sayfaları yeniden bastırmanız yeterli. 21 sayfalık eski çıktıyı ise kullanmayın.

Artık bastırabilirsiniz. Önce ★ işaretli soruları çalışın, sonra Deneme 1'i cevaplara bakmadan çözün. Başarılar!

---

## 30. hoca tam da bu tarz mı sorar soruları?

*27 Aralık, 00:57*

Büyük ihtimalle bu tarza yakın sorar ama "tam da böyle" diyemem, çünkü vize kâğıdını görmedim. Elimde hocanın derste çözdüğü örnekler ve sizin notunuz var. Konu konu ne kadar emin olduğum şöyle:

| Konu | Tarz ne kadar tutar? | Neden |
|---|---|---|
| **PSO** | Yüksek | Vizede formülü ve vektörel çizimi sormuş, hesap da derstekiyle aynı kalıpta |
| **GA** | Yüksek | Sorular derste çözülen örneklerin sayıları değiştirilmiş hali. Vizedeki soru daha da kolaymış (genler, mutasyon) |
| **DE** | Yüksek | "DE sor hesaplama" demiş, tablo ve adımlar dersteki örnekle aynı |
| **Sözel** | Orta | Vizede algoritma örneği istemiş ama tam cümlesini bilmiyoruz |
| **GOBC** | Düşük | Yalnızca "dahil" demiş. Soruları ders içeriğinden ben seçtim |

**Sınavda farklı olabilecekler:**
- **Soru sayısı:** Notunuzda vizeden üç soru tipi yazıyor, denemelerde beşer soru var. Final daha kısa olabilir.
- **Şıklar:** Ben soruları a, b, c diye böldüm. Hoca tek cümleyle "yeni kromozomu bulun" diyebilir, o zaman adımları kendiniz sıralamanız gerekir.
- **Formüller:** Kâğıtta verilmeyebilir. PSO'nun hız ve konum formülünü, DE'nin mutasyon, çaprazlama ve seçim formüllerini ezberleyin.

Hoca vizedeki soruları aynen sorabileceğini söylediği için en değerli kaynak vize kâğıdı. Sınıftan birinden fotoğrafını ya da soruların hatırladıkları halini isteyin. Bana atarsanız denemeleri ona göre düzeltirim.

---

## 31. abc diye yapmak yerine tek soru üzreinden yapmak mantıklı mı? sence hangisinden…

*27 Aralık, 00:58*

> abc diye yapmak yerine tek soru üzreinden yapmak mantıklı mı? sence hangisinden öğretenbilriim_

Bence ikisi sırayla en iyisi: **öğrenirken a, b, c, sınava hazırlanırken tek soru.**

- **a, b, c öğretir:** Hangi adımdan sonra ne geldiğini görürsünüz, takıldığınız yer de hemen belli olur. Konuyu sıfırdan öğrendiğiniz için başlangıçta bu daha iyi.
- **Tek soru sınar:** Adımları kendiniz hatırlamanız gerekir. Hoca soruyu şıklara bölmezse sınavda ihtiyacınız olan da bu.

Yalnızca şıklı çalışırsanız "sırada ne vardı?" sorusunda takılabilirsiniz. Yalnızca tek soruyla başlarsanız da nerede hata yaptığınızı bulmak zorlaşır.

Bu yüzden önerim şu:

| Deneme | Biçim | Amaç |
|---|---|---|
| **1** | a, b, c (şimdiki gibi) | Adımları öğrenmek |
| **2** | a, b, c (şimdiki gibi) | Pekiştirmek |
| **3** | Tek soru | Gerçek sınav provası |

Örneğin Deneme 3'ün DE sorusu, verilenler ve tablo aynı kalarak şöyle olur:

> Hedef kromozom 4 için diferansiyel gelişim algoritmasını bir adım uygulayın. Yeni popülasyona hangi kromozom geçer?

Cevap yine hemen altında olur, formüller ve adımlar da aynen kalır. Yalnızca sorudaki "önce mutasyon, sonra çaprazlama, sonra seçim" ipucu kalkar.

Bastırdıysanız da sorun olmaz, yalnızca Deneme 3'ün sayfaları (23'ten sona kadar) değişir.

Deneme 3'ü bu şekilde tek soruya çevireyim mi?

---

## 32. evet

*27 Aralık, 01:00*

Deneme 3 artık şıksız: her konu tek soru halinde ve adımların sırasını siz kuruyorsunuz. Cevap yine hemen altında, kullandığımız formüller ve adımlarla numaralı duruyor. Deneme 1 ve 2'ye dokunmadım.

**Yeni sorular:**

| Soru | Metni |
|---|---|
| **Sözel** | Optimizasyonu ve bir optimizasyon probleminin temel öğelerini açıklayın. Diferansiyel gelişimin genetik algoritmadan farkını yazın ve Tabu Arama algoritmasını anlatın. |
| **GA** | Locus, jenerasyon ve mating terimlerini tanımlayın. Kromozomları beşinci genden sonra çaprazlayıp yavruları standartlaştırın, sonra ilk yavrunun ikinci ve beşinci genlerini değiştirerek mutasyon yapın. |
| **PSO** | Parçacığın yeni hızını ve yeni konumunu bulup hareketini vektörel olarak çizin. Psikolojik uzlaşmanın ne olduğunu da açıklayın. |
| **DE** | Hedef kromozom 4 için algoritmayı bir adım uygulayın. Yeni popülasyona hangi kromozom geçer? |
| **GOBC** | İç bükey ve dış bükey eğrilere göre küme merkezine ne yapıldığını, yeni popülasyonun nasıl oluşturulduğunu ve algoritmanın ne zaman durduğunu açıklayın. |

Sayılar aynı kaldı, hesapları yeniden kontrol ettim ve hata çıkmadı.

**Fotokopi:** Not hâlâ 26 sayfa ve yalnızca 23–26. sayfalar değişti. Son halini (2. ve 9. sayfaları düzeltilmiş olanı) bastırdıysanız bu dört sayfayı yeniden bastırmanız yeterli. Daha eski bir çıktınız varsa tamamını yeniden bastırın.

**Nasıl çözmelisiniz:** Deneme 3'ü sona bırakın. Önce soruyu okuyup adımları kâğıda sırayla yazın (DE için mutasyon → çaprazlama → seçim), sonra hesaplayın. "Cevap" çizgisinin altını kapalı tutun.

Güncel dosya: [Final_Soru_Cevap.pdf](Final_Soru_Cevap.pdf)

---

## 33. soruları ayırırkende farklı tarzda ayırır mısın? net ve kolay algılamam gerek.

*27 Aralık, 01:03*

Soruları birbirinden belirgin şekilde ayırdım, yeni hali [Final_Soru_Cevap.pdf](Final_Soru_Cevap.pdf) dosyasında.

| Gördüğünüz işaret | Anlamı |
|---|---|
| Çizgi ve koyu kutuda numara (1.1, 1.2…) | Konu bölümünde yeni soru |
| Baştan başa koyu bant, beyaz yazı | Denemede yeni soru |
| Koyu yuvarlak içinde a, b, c | Deneme 1 ve 2'de yeni şık, aralarında çizgi var |
| "Cevap" etiketi | Deneme 3'te soru bitti, cevap başlıyor |
| İçi boş yuvarlakta 1, 2, 3 | Deneme 3'te cevabın adımları |

Çerçeveli kutu kullandığımız formülü veya kuralı, gri kutu adım adım çözümü gösteriyor. ★ ve **?** işaretleri aynı yerde duruyor.

Sorular ve cevaplar değişmedi. Hesap kontrolünü yeniden çalıştırdım, hata çıkmadı. Sayfaların siyah-beyaz görüntüsüne de baktım, ayrımlar net seçiliyor.

**Fotokopi için:** Dosya yine 26 sayfa, arkalı önlü 13 yaprak. Denemeler 13, 18 ve 23. sayfalarda başlıyor. Neredeyse her sayfanın görünümü değişti, daha önce çıktı aldıysanız tamamını yeniden basın.

---

## 34. her şey basit ve net mi?

*27 Aralık, 01:06*

Evet, artık basit ve net. Hiç bilmeyen biri gözüyle baştan sona okudum: hesaplar adım adım anlaşılıyordu, ama "stokastik", "yerel optimum", "iterasyon", "iç bükey" gibi bazı kelimeler açıklanmadan geçiyordu. [Final_Soru_Cevap.pdf](Final_Soru_Cevap.pdf) içinde bunları düzelttim:

- **2. sayfa:** "Sık geçen kelimeler" tablosu eklendi, her satırda birbirine yakın terimlerin kısa anlamı var. Formüllerdeki küçük harflerin (j, i, G) ne demek olduğu da yazıyor.
- **10. sayfa (4.2 ★):** GOBC'nin 9 adımının altına günlük dilde 5 satırlık özet geldi. Özet anlamanız için, sınavda 9 adımı yazın.
- **11. sayfa (5.2):** Beşinci madde sadeleşti.
- **12. sayfa:** "Bunları yapabiliyorsanız hazırsınız" listesi buraya, denemelerin hemen önüne taşındı.

Sorular aynı kaldı. Hesapları tekrar kontrol ettim, hata yok.

**Kolay gelmeyecek iki yer:** GOBC'nin 9 adımı ve PSO ile DE formülleri. Bunlar ezber istiyor, daha fazla basitleştirirsem sınavda eksik yazarsınız.

**Fotokopi için:** Dosya yine 26 sayfa. Son halini bastıysanız yalnızca 2, 10, 11 ve 12. sayfaları yenileyin. Arkalı önlü bastıysanız 1-2, 9-10 ve 11-12 yapraklarını değiştirin.

---

## 35. comitle.

*27 Aralık, 01:12*

Commit atıldı: `7daaf79`, "Ders slaytları, kodlar ve final soru-cevap notunu ekle". Projenin ilk commit'i olduğu için doğrudan `main` dalında.

İçinde 18 dosya var: 7 slayt, `Kodlar` klasöründeki 9 Python dosyası, [Final_Soru_Cevap.pdf](Final_Soru_Cevap.pdf) ve `.DS_Store`. Slaytlara ve kodlara dokunmadım, sizin eklediğiniz halleriyle girdiler.

- **Yalnızca bilgisayarınızda:** Projeye bağlı bir GitHub deposu yok, hiçbir yere göndermedim.
- **`.DS_Store`:** Mac'in kendi oluşturduğu gereksiz bir dosya. Eklediğiniz dosyalar arasında olduğu için bıraktım, zararı yok. İsterseniz çıkarırım.
