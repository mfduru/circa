# Sanat tarihinin hata payı

*Müzelerde sanat eserlerinin tarih etiketlerinde yılın önüne konan “ca.” bir tahmin işaretidir. Bu yazı hem sanat tarihi profesörleri hem de tutkunları için büyük derecede kolaylık sağlar. İki büyük müzenin açık verisi ise bu tahminleri incelemek için oldukça güzel bir zemin hazırlıyor. Detaylı analiz yapıldığında bu tahminlerin hangi yıllarda yığıldığı oldukça net bir şekilde görülüyor.*

New York’taki Metropolitan Sanat Müzesi yani Met bütün koleksiyon kayıtlarını herkesin indirebileceği tek bir dosya olarak yayımlamakta. Dosyanın 30 Kasım 2026 sürümünde tam olarak 503.480 adet kayıt var. Bunların 389 tanesinin tarih satırında “ca. 1700” yazıyor. Sadece bir tane “ca. 1701” yazan kayıt var.

O eser ise bir çizim, adı da [Prince A’zam Shah Enters Ahmedabad](https://www.metmuseum.org/art/collection/search/76035). Met bu çizimi Chitarman II (Kalyan Das) adlı Hint ressamına ait görmekte. [Prince A’zam Shah Enters Ahmedabad](https://www.metmuseum.org/art/collection/search/76035), kağıt üzerine boya ve altınla yapılmış, yaklaşık 36 × 62 santimlik bir eser. Eserde yüzlerce figür var. Eserde Prens A’zam Şah oğlu Wala Jah ile şehre girerken, kalabalığın bir kısmı da kendilerine atılan paraları kapmaya çalışırken resmedilmiş. Met bu eseri 2022’de Howard Hodgkin koleksiyonundan satın alarak bünyesine kattı. Çizimin tahmini tarihi de resmedilen andan geliyor aslında. A’zam Şah 1701’de Gujarat valisi oldu, Ahmedabad da bu eyaletin merkeziydi ([Vikipedi](https://en.wikipedia.org/wiki/Gujarat_Subah)).

Cleveland Sanat Müzesi’nin açık verisinde de durum farklı değil. 68.832 kaydın 237’sinde “c. 1700” yazıyor ama “c. 1701” yazan yine tek bir eser var, o da Carlo Maratti’nin [Portrait of Francesca Gommi Maratti](https://clevelandart.org/art/2018.1) adlı tablosu. Tuval üzerine yağlıboya olan bu eser yaklaşık 99 × 75 santim. Müzenin notuna göre ressamın ilk eşi 1700’de öldü. Bu da Maratti’nin uzun yıllardır birlikte olduğu Francesca Gommi ile evlenmesinin yolunu açtı. Francesca 1670’lerden beri Maratti’ye modellik yapıyordu ve ressamın tek çocuğu Faustina’nın annesiydi. Portre büyük olasılıkla evlilikten kısa süre sonra yapıldı. Tablonun içinde bir resim daha var. O da Venüs’ün, oğlu Cupid’in aşk oklarını dövdüğü bir çizim. Müze bu resmi aşkın her şeyi yeneceğine dair bir gönderme olarak yorumluyor.

İki müzedeki tek “1701” de birinin hayatındaki bir olaya bağlı. Biri bir valinin şehre girişi ve öbürü de bir ressamın evliliği. Tahmini bir tarihi tek bir yıla indiren şey de işte böyle bir dayanak. Dayanak olmayınca da tarih kolayca yuvarlak bir sayıya yerleşiyor. Bu yazı ise o yuvarlak sayıları sayıp analiz ediyor. Neden mi? Neden olmasın. Sonucu baştan söylemek gerekirse de eseri yapanın adı kayıtlı değilse ya da eser çok eskiyse tahmini tarihi genelde sıfırla bitiyor.

## Nüfus sayımından örnekleme

Nüfus sayımlarında yaşını tam olarak bilmeyen biri genelde 40, 45 ya da 50 gibi yuvarlak bir sayı söyler. Bu yüzden de sayım tablolarında sonu 0 ve 5 ile biten yaşlar daha kabarık görünür. Nüfus bilimciler bu duruma yaş yığılması adını vermekte.

Bu yığılmanın yaygın ölçülerinden biri ise Whipple endeksi. Hesap aslında çok kısa. Sonu 0 ya da 5 ile biten yaşların payı beşte bire bölünüyor ve 100 ile çarpılıyor.

```latex
\text{Whipple endeksi} = \frac{P_{25} + P_{30} + P_{35} + \dots + P_{60}}{\frac{1}{5}\left(P_{23} + P_{24} + P_{25} + \dots + P_{62}\right)} \times 100
```

Formüldeki her P o yaşı söyleyen kişi sayısını gösteriyor. Mesela P₂₅ ise 25 yaşında olduğunu söyleyen kişilerin sayısı. Üst kısımda sonu 0 ya da 5 ile biten yaşlar, alt kısımda da 23 ile 62 arasındaki bütün yaşlar var. Bu aralıkta her son rakam tam olarak dört kez geçiyor. Bu yüzden yuvarlama olmadığında üstteki toplam aşağı yukarı alttaki toplamın beşte biri kadar oluyor.

Kimse yuvarlamıyorsa endeks 100 çıkıyor. Herkes sonu 0 ya da 5 olan bir yaş söylüyorsa 500. Birleşmiş Milletler bu değerleri beş sınıfa ayırıyor. 105’in altı “yüksek doğrulukta veri”, 175 ve üstü ise “çok kaba veri” sayılıyor ([BM Demografi Yıllığı](https://unstats.un.org/unsd/demographic/products/dyb/DYBcensus/V1_Notes1c.pdf)).

İktisat tarihçileri ise aynı yığılmayı geçmiş toplumların sayı becerisini ölçmek için kullanmakta ([A’Hearn, Baten ve Crayen, 2009](https://doi.org/10.1017/S0022050709001120)). Bu yazıda da aynı ölçü sanat eserlerinin yapıldığı yıllara uygulanıyor.

Yuvarlak sayıların bu çekimi aslında hayatın başka alanlarında da karşımıza çıkmakta. Yaklaşık 9,8 milyon maraton sonucunu inceleyen bir çalışmaya göre bitiş süreleri 4 saat gibi yuvarlak sürelerin hemen altında toplanıyor ([Allen ve diğerleri, 2017](https://doi.org/10.1287/mnsc.2015.2417)). Koşucular bu sınırın altında kalabilmek için yarışlarını ona göre planlıyor ve bitişe yaklaşırken de temposunu ayarlıyor. Müze etiketinde ise eserin kendisi olduğu gibi kalıyor, yuvarlama sadece yazılan yılda oluyor.

Müze etiketleri bu test için oldukça elverişli, çünkü iki tür tarih yan yana duruyor. Birinde sadece yıl yazıyor, mesela “1853”. Öbüründe ise yılın önünde “ca.” var. “ca.” Latince circa kelimesinin kısaltması ve “yaklaşık” anlamına geliyor. Getty’nin katalog rehberi CDWA kesin yıl bilinmiyorsa yılın önüne “ca.” konmasını istemekte. Aynı rehber kesin tarih bilinmediğinde tarihin uygun düştükçe en yakın on yıla ya da yüzyıla göre verilmesini de öneriyor ([Getty](https://www.getty.edu/publications/categories-description-works-art/categories/object-architecture-group/4/)). Yani yuvarlamak aslında kuralların bir parçası.

Test de oldukça basit. Sonu 0 ya da 5 ile biten yıllara kısaca yuvarlak yıl diyelim. Yalın yıl da önünde “ca.” olmadan tek başına yazılan yıl, mesela “1853”. Eğer tahmini yıllar yuvarlanmıyorsa son rakamlarının da yalın yıllardaki gibi eşit dağılması gerekir. Yani her rakamın payı yüzde 10 civarında kalmalı.

## Sıfırın çekimi

Şimdi sayılara bakalım. Met’te yalın yılların yüzde 10,3’ü 0 ile bitiyor, bu da beklenen yüzde 10’a oldukça yakın. “ca.” ile yazılan yıllarda ise bu pay yüzde 38,2’ye çıkıyor. Tahmini yılların yüzde 17’si de 5 ile bitmekte. Geri kalan sekiz rakamın her biri yüzde 4 ile 8 arasında kalıyor. Cleveland’da ise bu durum daha da net. Orada tahmini yılların yüzde 44,7’si 0 ile, yüzde 15,8’i de 5 ile bitiyor.

::: chart digits
Met Open Access CSV, 30 Kasım 2026 sürümü · 20.765 tahmini ve 49.577 yalın birim, alım partisi başına bir birim · yuvarlak_yillar.py ile hesaplandı
:::

::: table digits
**Tablo 1. Yılların son rakamı, yüzde**
|  | Met, yalın yıl | Met, “ca.” | Cleveland, yalın yıl | Cleveland, “c.” |
| Sonu 0 | 10,3 | 38,2 | 9,7 | 44,7 |
| Sonu 5 | 9,7 | 17,0 | 8,9 | 15,8 |
| Diğer sekiz rakam, ortalama | 10,0 | 5,6 | 10,2 | 4,9 |
| Whipple endeksi | 100 | 276 | 93 | 303 |
| Birim sayısı | 49.577 | 20.765 | 18.681 | 4.470 |
Met ve Cleveland açık verisi, her alım partisi bir birim olarak sayıldı. Eşit bir dağılımda her rakamın payı yüzde 10 olurdu.
:::

Whipple endeksi ise bu farkı tek bir sayıya indiriyor. Met’te yalın yıllar için endeks 100, yani herhangi bir yığılma görülmüyor. Tahmini yıllarda ise bu endeks 276’ya çıkıyor. Cleveland’da aynı iki sayı 93 ve 303. Böylece iki müzenin tahmini tarihleri de BM ölçeğinde “çok kaba veri” sınıfına giriyor. Basit bir varsayımla endeksten bir oran da çıkarılabiliyor. Buna göre tahmini tarihlerin aşağı yukarı yarısı beşin katına yuvarlanmış. Bu pay Met’te yüzde 44, Cleveland’da ise yüzde 51. (Hesabın tüm detaylarını Yöntem bölümünde bulabilirsiniz.)

Bunu test etmenin güzel bir yolu da var aslında. Met’te bazı tarihlerin önünde “dated” yazıyor, bu da yılın tahmin edilmediği, doğrudan eserin üzerinden okunduğu anlamına geliyor. Bu tür 751 birimde Whipple endeksi 108 çıkıyor, yani yuvarlama hiç olmasaydı beklenen 100’e oldukça yakın. Birim de burada aynı bağış ya da alımla gelip aynı yılı taşıyan kayıtların bir kez sayılmış hali. Güven aralığı ise sonucun rastlantı yüzünden ne kadar oynayabileceğini gösteriyor. Bu aralık 100’ü de kapsadığı için aradaki küçük fark rastlantıdan gelebilir. Kısacası yıl eserin üzerinde yazılıysa belirgin bir yığılma görülmüyor.

Komşu yıllara bakınca fark iyice somutlaşıyor. Met’te “ca. 1600” yazan 524 kayıt varken “ca. 1601” yazan sadece 4 tane kayıt var. “ca. 1800” ile “ca. 1801” arasındaki oran da 716’ya 20. 1800 yılında 1801’dekinin otuz altı katı eser yapılmış olması pek mümkün değil. Yani bu tepeleri yuvarlanan tahminler oluşturuyor. Cleveland’da da “c. 1700” 237 kayıtta geçerken “c. 1699” hiç geçmiyor, “c. 1701” ise sadece bir kayıtta var.

::: table neighbours
**Tablo 2. Met’te altı yuvarlak yıl ve komşuları, kayıt sayısı**
| “ca.” ile yazılan yıl | Bir önceki yıl | O yıl | Bir sonraki yıl |
| 1600 | 5 | 524 | 4 |
| 1700 | 2 | 389 | 1 |
| 1750 | 28 | 632 | 14 |
| 1800 | 17 | 716 | 20 |
| 1850 | 42 | 724 | 23 |
| 1900 | 69 | 1.627 | 192 |
Met açık verisi, 30 Kasım 2026 sürümü. Sadece tarih satırında tam olarak bu ifade yazan kayıtlar sayıldı.
:::

## Bir kitap, 658 kayıt

Ama tepelerin hepsi yuvarlamadan gelmiyor. Bazen tek bir koleksiyon da kendi tepesini yaratabiliyor. Met’te en kalabalık tahmini yıl 2.110 kayıtla 1888. Bu kayıtların 1.800 tanesi tek bir bağıştan, Jefferson R. Burdick’in kart koleksiyonundan geliyor. Bu kartlardan biri de Allen & Ginter firmasının Virginia Brights sigaraları için bastığı [Emma Abbott kartı](https://www.metmuseum.org/art/collection/search/411299). Kart “Actors and Actresses” serisinden ve 7 × 3,5 santimlik küçük bir fotoğraf. Listenin geri kalanı ise beklendiği gibi. En kalabalık on tahmini yılın dokuzu 0 ya da 5 ile bitiyor. Bu dokuz yıl en kalabalıktan başlayarak 1900, 1850, 1800, 1910, 1930, 1925, 1890, 1920 ve 1870.

Cleveland’da ise başka bir şey göze çarpıyor. Orada da en kalabalık on tahmini yılın dokuzu 0 ya da 5 ile bitiyor. Ama ilk dört yılın her biri büyük ölçüde tek bir el yazmasından geliyor, çünkü müze bu kitapları sayfa sayfa kaydetmiş.

- **c. 1560** yazan 659 kaydın 654 tanesi [Tûtînâme](https://clevelandart.org/art/1962.279)’den geliyor. Babür İmparatoru Ekber için resimlenmiş bu nüshada bir papağanın 52 gece boyunca anlattığı masallar var.
- **c. 1405** yazan 658 kaydın hepsi Navarra Kralı Asil Charles’ın [saatler kitabından](https://clevelandart.org/art/1964.40) geliyor. Müze kralın bu dua kitabını 1404 ve 1405 yıllarındaki bir Paris yolculuğunda edinmiş olabileceğini yazıyor. Kitabın ana kaydında c. 1404, sayfalarında ise c. 1405 yazıyor.
- **c. 1500** yazan 632 kaydın 561 tanesi Kraliçe Isabella’nın [saatler kitabından](https://clevelandart.org/art/1963.256) geliyor. Bu kitap Kolomb’un yolculuğunu destekleyen İspanya kraliçesi için yapılmış.
- **c. 1375** yazan 330 kaydın 329 tanesi de Paris’te yapılmış bir ayin kitabı olan [Gotha Missali](https://clevelandart.org/art/1962.287)’nden geliyor.

Asil Charles’ın kitabında sonu 5 ile biten yıl bir yolculukla örtüşüyor. Yani sonu 0 ya da 5 ile biten her yıl kaba bir tahmin olmayabiliyor. Ama tek bir kitabın sayfaları sonucu tek başına kaydırabiliyor. Bu yüzden hesapta aynı alım partisinden gelen ve aynı yılı taşıyan kayıtlar tek bir birim olarak sayıldı. Bu düzeltme Cleveland’da 0 ile biten payı yüzde 50,8’den 44,7’ye indirirken Met’te neredeyse hiç değiştirmiyor (yüzde 38,3 yerine 38,2).

Bu düzeltmenin yalın yıllarda da işe yaradığı görülüyor. Met’te kayıtlar tek tek sayıldığında yalın yılların yüzde 13,3’ü 0 ile bitiyor. Her parti bir kez sayıldığında ise bu pay yüzde 10,3’e, yani beklenen düzeye iniyor.

## Milattan öncesi ise büyüyor

Milattan önceki tarihlerde yuvarlamanın adımı da büyüyor. Met’te milattan önceye ait 1.388 tahmini yılın yüzde 81’i 10’un, yüzde 28’i de 100’ün katı. Yunan ve Roma eserlerinde (554 birim) bu paylar yüzde 95 ve yüzde 23. Mısır eserlerinde ise 56 birimin 28 tanesi, yani tam olarak yarısı 100’ün katı. Cleveland’da da milattan önceye ait 120 tahmini yılın yüzde 96’sı 10’un, yüzde 57,5’i de 100’ün katı. Yuvarlama olmasaydı bu paylar yüzde 10 ve yüzde 1 civarında olurdu.

## Adı olmayanın yılı

Yuvarlama her eserde aynı ölçüde görülmüyor. En belirgin fark eseri yapanın bilinip bilinmemesinde ortaya çıkıyor. Met’te yapanın adı kayıtlı eserlerde tahmini yılların yüzde 31’i 0 ile bitiyor. Ad kayıtlı değilse bu pay yüzde 58’e çıkıyor. Cleveland’da ise fark daha da büyük, yüzde 34’e karşı yüzde 80.

Burada akla hemen bir itiraz gelebilir. İsimsiz eserler genelde daha eski, eski eserlerin tarihi de zaten daha belirsiz. Ama veri bu itirazı da karşılıyor, çünkü fark 15. yüzyıldan 20. yüzyıla kadar her yüzyılda ve iki müzede de sürmekte.

::: table centuries
**Tablo 3. Tahmini yıllardan 0 ile bitenlerin payı, yüzde**
| Yüzyıl | Met, adı kayıtlı | Met, isimsiz | Cleveland, adı kayıtlı | Cleveland, isimsiz |
| 15. | 42,7 | 77,7 | 52,5 | 78,2 |
| 16. | 30,2 | 78,0 | 35,2 | 80,7 |
| 17. | 35,0 | 81,6 | 37,8 | 85,2 |
| 18. | 33,2 | 65,3 | 42,7 | 82,5 |
| 19. | 34,3 | 50,0 | 32,2 | 80,1 |
| 20. | 25,8 | 41,1 | 29,4 | 71,2 |
Met ve Cleveland açık verisi. Sadece “ca.” ile yazılan yıllar sayıldı, her alım partisi bir birim.
:::

Tablodan bir şey daha çıkıyor. Met’te isimsiz eserlerde 0 ile biten yılların payı yakın yüzyıllara doğru belirgin bir şekilde düşüyor. Bu pay 17. yüzyılda yüzde 82 iken 20. yüzyılda yüzde 41’e iniyor. Adı kayıtlı eserlerde ise pay her yüzyılda yüzde 26 ile 43 arasında kalıyor. Cleveland’da da isimsiz eserlerin payı her yüzyılda yüzde 70’in üstünde.

Eserleri bölümlere ayırınca da sonuç pek değişmiyor. İki grupta da en az 50 birimi olan bölümlere bakıldığında isimsiz eserlerin tarihleri Met’te 10 bölümün 9 tanesinde, Cleveland’da 3 bölümün üçünde de daha yuvarlak. Tek istisna Met’in Desen ve Baskı bölümü.

Bölümler arasındaki fark da bayağı büyük. Met’in Orta Çağ eserlerinin bir kısmını sergileyen The Cloisters’ta tahmini yılların yüzde 85’i 0 ile bitiyor. Buradaki endeks 490, yani yılların yüzde 98’i 0 ya da 5 ile bitmekte. Orta Çağ Sanatı bölümünde 0 ile bitme payı yüzde 82, İslam Sanatı’nda yüzde 79, Silah ve Zırh’ta yüzde 72. Öbür uçta ise Desen ve Baskı (yüzde 27), Modern ve Çağdaş Sanat (yüzde 27), Kostüm Enstitüsü (yüzde 28) ve Fotoğraf (yüzde 31) bölümleri var. Cleveland’da en yuvarlak bölüm yüzde 88 ile Hint ve Güneydoğu Asya Sanatı, en az yuvarlak olan da yüzde 21 ile Baskı bölümü.

Adı bilinen eserlerde de yuvarlama var aslında, sadece daha az. Bir ismin etrafında ne kadar çok bilgi birikirse tarih de o kadar daralıyor gibi görünüyor. Vermeer de bunun güzel bir örneği. Ressam resimlerinin sadece üç tanesine tarih yazmış ([Essential Vermeer](https://www.essentialvermeer.com/references/dates.html)). Geri kalanların tarihi ise araştırmacıların tahminlerine dayanıyor. Buna rağmen Met’teki beş Vermeer resmi dar aralıklarla tarihlenmekte. [Young Woman with a Water Pitcher](https://www.metmuseum.org/art/collection/search/437881) “ca. 1662” olarak kayıtlı, diğer dördünün tarihi de iki ya da üç yılı kapsıyor.

## Öne çıkan eserler de yuvarlak

Ün ise bu kesinliği getirmiyor. Met bazı eserleri “öne çıkan eser” olarak işaretliyor ve müzenin API belgesi bunları popüler ve önemli eserler olarak tanımlıyor ([Met API](https://metmuseum.github.io/)). Bu eserlerin tahmini yılları daha da yuvarlak çıkıyor. 271 birimin yüzde 54,6’sı 0 ile bitiyor, koleksiyonun geri kalanında ise bu pay yüzde 38,1. Whipple endeksi de 351’e karşı 275. Bu fark isimsiz eserlerden kaynaklanıyor gibi de durmuyor, çünkü isimsiz eser payı öne çıkanlarda yüzde 30, geri kalanında yüzde 27. Yalnız bu karşılaştırmada eserlerin yaşı ve bölümü hesaba katılmadı. O yüzden bu sonucu biraz daha temkinli okumak lazım.

## Etiketin arkasındaki aralık

Etiket tek bir yıl gösteriyor ama müzenin veri tabanı arka planda bir aralık tutmakta. Met her kayıt için makinenin okuyabileceği bir başlangıç ve bir bitiş yılı saklıyor ([Met API](https://metmuseum.github.io/)). “ca.” ile tek bir yıl yazan kayıtların yüzde 51’inde bu aralık yazılan yılın beş yıl öncesinden beş yıl sonrasına uzanıyor. En sık görülen aralık genişliği de 10 yıl (24.890 kayıt). Mesela Vermeer’in “ca. 1662” tarihli resmi veri tabanında 1657 → 1667 olarak duruyor. Getty rehberi de son birkaç yüzyılın “ca.” tarihleri için aramalarda on yıllık bir aralık öneriyor ([Getty](https://www.getty.edu/publications/categories-description-works-art/categories/object-architecture-group/4/)).

Ama aralıklar her zaman bu kadar düzenli değil. Aynı “ca. 1700” etiketinin arkasında birbirinden oldukça farklı aralıklar olabiliyor. Orta Tibet’ten bir thangka veri tabanında 1690 → 1710 arasında, yani yirmi yıllık bir pencerede duruyor. Meksika’dan bir çikolata kavanozu 1697 → 1700 arasında. Fransız bir müzetin aralığı ise 1700 → 1700, yani hiç pay bırakılmamış. Met’te etiketinde “ca.” yazmasına rağmen başlangıç ve bitiş yılı aynı olan tam olarak 4.384 adet kayıt var. Bu kayıtlar veri tabanında yılı kesin olarak biliniyormuş gibi duruyor.

Bazı aralıklar ise çok daha geniş. Ahmedabad çizimi etikette “ca. 1701” olarak görünse de veri tabanında 1676 → 1726, yani elli yıllık bir pencerede duruyor. Bir olaya bağlanan tarih bile veri tabanında geniş bir payla saklanabiliyor. Sanat tarihinin hata payı da tam olarak bu aralıklarda yazılı. Etikette ise bu paydan geriye sadece iki iz kalıyor. Biri “ca.” kısaltması, öbürü de çoğu zaman yuvarlak bir yıl.

## Sıfırı okumak

Yuvarlak yıl aslında belirsizliği açıkça göstermekte. Katalogcu kesin yılı bilmediğinde bunu “ca.” ile söylüyor ve tarihi de çoğu zaman en yakın yuvarlak sayıya bırakıyor. Bu yazıdaki sayılar ise yuvarlak yılların en çok nerede toplandığını gösteriyor. Bunlar eski eserler, Orta Çağ eserleri, silah ve zırhlar, İslam sanatı ve her yüzyılda yapanı bilinmeyen eserler.

Ahmedabad çizimini 1701’e resmedilen an bağlıyor, Maratti portresini de bir evlilik. Met’te “ca. 1700” yazan 389 kaydın arasında Buda Amitabha’yı gösteren 143 × 100 santimlik [bir thangka](https://www.metmuseum.org/art/collection/search/72419) var. Deri, fildişi, ipek, ahşap, gümüş ve demirden yapılmış küçük bir gayda olan [Fransız müzeti](https://www.metmuseum.org/art/collection/search/503578) ve kalay sırlı toprak ile demirden yapılmış [Meksika çikolata kavanozu](https://www.metmuseum.org/art/collection/search/4470) da bu kayıtların arasında. Üçünün de yapanı kayıtlı değil. Thangka ile müzet ise Met’in öne çıkan eserleri arasında bile yer alıyor. Yine de onlar için elde kalan sayı sadece 1700.

Yani bir dahaki sefere bir müzede “ca.” ile başlayan ve sıfırla biten bir tarih görürsen onu bir ölçüm gibi okuyabilirsin. O sıfır çoğu zaman eser hakkında bugüne ulaşan bilginin nerede bittiğini sana gösteriyor.

## Yöntem

**Veri.** [Met Open Access CSV](https://github.com/metmuseum/openaccess), 30 Kasım 2026 sürümü, 503.480 kayıt. [Cleveland Museum of Art Open Access CSV](https://github.com/ClevelandMuseumArt/openaccess), 4 Aralık 2026 sürümü, 68.832 kayıt. İkisi de CC0 lisanslı, yani izin almadan kullanılabiliyor. Tarih için Met’te “Object Date”, Cleveland’da “creation_date” alanı kullanıldı. Met’in başlangıç ve bitiş yılı alanları (“Object Begin Date”, “Object End Date”) müzenin [API belgesinde](https://metmuseum.github.io/) tanımlı. Eserlerin malzemesi, ölçüsü ve müze açıklamaları ise Aralık 2026’da müzelerin kendi kayıtlarından okundu. Bunun için Met’te Collection API, Cleveland’da da Open Access API kullanıldı.

**Seçim.** Sadece tarihi tek bir yıl olarak yazılmış kayıtlar alındı. Yalın yıl (“1853”) kesin, “ca.”, “c.” ya da “circa” ile yazılan yıl (“ca. 1850”) ise tahmini sayıldı. Aralık veren tarihler, yüzyıllar ve diğer biçimler dışarıda kaldı. Pencere 1000 → 1999 yılları, böylece her son rakam aynı sayıda yılda yer alıyor. Milattan önceki tarihler ise ayrıca sayıldı. Bunun için “ca.” ile milattan önce tek bir yıl yazan bütün kayıtlara, bir de Met’in Yunan ve Roma ile Mısır bölümlerine ayrı ayrı bakıldı.

**Sayma birimi.** Bazı eserler parça parça kaydediliyor. Cleveland’da Tûtînâme, iki saatler kitabı ve Gotha Missali sayfa sayfa kayıtlı. Met’te 1888 tarihli 1.800 kart da tek bir bağıştan geliyor. Tek bir parti sonucu bozmasın diye aynı alım partisinden gelen ve aynı yılı taşıyan kayıtlar bir kez sayıldı. Parti burada envanter numarasının ilk iki parçası, yani 1962.279.12 için 1962.279. Böylece Met’te 20.765 tahmini ve 49.577 yalın birim, Cleveland’da da 4.470 tahmini ve 18.681 yalın birim kaldı. Tablo 1, Tablo 3 ve yazıdaki oranlarla endeksler düzeltilmiş sayılardan hesaplandı. Girişteki etiket sayıları, Tablo 2, en kalabalık tahmini yıllar ve bu yılların parti sayıları ise kayıt başına sayıldı. Düzeltmeden önceki yüzde 50,8, 38,3 ve 13,3 ile milattan önceki tarihlerin iki müzedeki toplam payları ve veri tabanındaki aralıklar da kayıt başına.

**Ölçüler.** Son rakam payları ve BM tanımıyla Whipple endeksi kullanıldı. Bu yazıda yaşların yerine yıllar sayıldı. Yani formüldeki her P o yılı taşıyan birim sayısını gösteriyor. Üst kısma sonu 0 ya da 5 ile biten yıllar, alt kısma da 1000 → 1999 penceresindeki bütün yıllar giriyor. Yuvarlanan pay hesaplanırken yuvarlayanların hep beşin katını seçtiği, ötekilerin son rakamının ise eşit dağıldığı varsayıldı. Bu durumda endeksin 100’ü aşan kısmı 400’e bölününce yuvarlanan pay çıkıyor. Met için 276’nın 100’ü aşan kısmı 176, bunun 400’e bölümü de 0,44. Yüzde 95 güven aralıkları Wilson yöntemiyle hesaplandı ([Wilson, 1927](https://doi.org/10.1080/01621459.1927.10502953)). Tahmini yıllar için endeks Met’te 276 (aralık 273 → 279), Cleveland’da 303 (295 → 310). Öne çıkan eserlerde 351 (322 → 376), “dated” yazan 751 birimde de 108 (94 → 123).

**İsim.** Met’te “Artist Display Name”, Cleveland’da ise “creators” alanı boşsa ya da sadece “Unknown”, “Unidentified”, “Anonymous” gibi ifadeler taşıyorsa eser isimsiz sayıldı. Atölye ve üretici adları isimli sayıldı. Bölüm payları en az 100 birimi olan bölümler için verildi. İsimli ve isimsiz eser karşılaştırmasına da bu bölümlerden iki grubun her birinde en az 50 birim bulunanlar alındı.

**Sınırlar.** Yalın yılların bir kısmı da aslında tahmin olabilir, bu da iki grup arasındaki farkı küçültür. Bulgular bir ilişkiyi gösteriyor ama nedensellik bu yazıda sınanmadı. Öne çıkan eser karşılaştırmasında eserlerin yaşı ve bölümü hesaba katılmadı. Eser detayları müzelerin güncel kayıtlarından okunduğu için CSV sürümlerinden biraz farklı olabilir. Müzeler kayıtlarını sık sık güncellediği için sayılar da sürüme göre biraz oynayabilir.

**Yazılım.** Python 3 ve sadece standart kütüphane kullanıldı. Betik ise yuvarlak_yillar.py. Bu betik iki CSV dosyasını yirmi saniyeden kısa sürede işliyor ve yazıdaki oran, endeks ve kayıt sayılarını üretiyor. Bu süreçte yapay zeka asistanı olan Claude'dan yararlanıldı.

## Kaynaklar

**Veri**

- The Metropolitan Museum of Art, [Open Access CSV](https://github.com/metmuseum/openaccess). CC0. Sürüm: 30 Kasım 2026, commit edaffe3.
- The Metropolitan Museum of Art, [Collection API belgesi](https://metmuseum.github.io/).
- The Cleveland Museum of Art, [Open Access](https://github.com/ClevelandMuseumArt/openaccess). CC0. Sürüm: 4 Aralık 2026, commit 06d5081.
- The Cleveland Museum of Art, [Open Access API](https://openaccess-api.clevelandart.org/).

**Eserler**

- [Prince A’zam Shah Enters Ahmedabad](https://www.metmuseum.org/art/collection/search/76035), Chitarman II (Kalyan Das) atfıyla, ca. 1701. Met, 2022.194.
- Carlo Maratti, [Portrait of Francesca Gommi Maratti](https://clevelandart.org/art/2018.1), c. 1701. Cleveland, 2018.1.
- Johannes Vermeer, [Young Woman with a Water Pitcher](https://www.metmuseum.org/art/collection/search/437881), ca. 1662. Met, 89.15.21.
- [Amitabha, the Buddha of the Western Pure Land (Sukhavati)](https://www.metmuseum.org/art/collection/search/72419), thangka, Orta Tibet, ca. 1700. Met, 2004.139.
- [Musette Baroque](https://www.metmuseum.org/art/collection/search/503578), Fransa, ca. 1700. Met.
- [Chocolate Jar](https://www.metmuseum.org/art/collection/search/4470), Meksika, ca. 1700. Met, 11.87.7.
- Allen & Ginter, [Card 415, Emma Abbott](https://www.metmuseum.org/art/collection/search/411299), Actors and Actresses serisi, ca. 1888. Met, Jefferson R. Burdick koleksiyonu.
- [Tûtînâme (Tales of a Parrot)](https://clevelandart.org/art/1962.279), c. 1560. Cleveland, 1962.279.
- [Hours of Charles the Noble, King of Navarre](https://clevelandart.org/art/1964.40), c. 1404. Cleveland, 1964.40.
- [Hours of Queen Isabella the Catholic, Queen of Spain](https://clevelandart.org/art/1963.256), c. 1500. Cleveland, 1963.256.
- [The Gotha Missal](https://clevelandart.org/art/1962.287), c. 1375. Cleveland, 1962.287.

**Yöntem ve bağlam**

- United Nations, [Demographic Yearbook, notes to Table 1c: Whipple’s Index](https://unstats.un.org/unsd/demographic/products/dyb/DYBcensus/V1_Notes1c.pdf).
- A’Hearn, B., Baten, J. ve Crayen, D. (2009). Quantifying Quantitative Literacy: Age Heaping and the History of Human Capital. *The Journal of Economic History*, 69(3), 783 → 808. [doi:10.1017/S0022050709001120](https://doi.org/10.1017/S0022050709001120)
- Allen, E. J., Dechow, P. M., Pope, D. G. ve Wu, G. (2017). Reference-Dependent Preferences: Evidence from Marathon Runners. *Management Science*, 63(6), 1657 → 1672. [doi:10.1287/mnsc.2015.2417](https://doi.org/10.1287/mnsc.2015.2417)
- Wilson, E. B. (1927). Probable Inference, the Law of Succession, and Statistical Inference. *Journal of the American Statistical Association*, 22(158), 209 → 212. [doi:10.1080/01621459.1927.10502953](https://doi.org/10.1080/01621459.1927.10502953)
- Getty Research Institute, [Categories for the Description of Works of Art (CDWA), 4. Creation](https://www.getty.edu/publications/categories-description-works-art/categories/object-architecture-group/4/).
- Essential Vermeer, [Dating Vermeer’s Paintings](https://www.essentialvermeer.com/references/dates.html).
- Vikipedi, [Gujarat Subah](https://en.wikipedia.org/wiki/Gujarat_Subah).

**Yazılım**

- Python 3 standart kütüphanesi. Betik: yuvarlak_yillar.py.
