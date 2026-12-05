# Sanat tarihinin hata payı

Dec 5, 2026

*Müze etiketlerinde yılın önüne konan “ca.” bir tahminin işareti. İki büyük müzenin açık verisi bu tahminleri saymaya izin veriyor. Sayınca tahminlerin hangi yıllarda yığıldığı görülüyor.*

New York'taki Metropolitan Sanat Müzesi (Met), koleksiyon kayıtlarını herkesin indirebileceği bir dosya olarak yayımlıyor. Dosyanın 30 Kasım 2026 sürümünde 503.480 kayıt var. Bunların 389'unun tarih satırında “ca. 1700” yazıyor. “ca. 1701” yazan tek bir kayıt var.

O tek eser bir çizim: [Prince A'zam Shah Enters Ahmedabad](https://www.metmuseum.org/art/collection/search/76035). Met, çizimi Chitarman II (Kalyan Das) adlı Hint ressamına atfediyor. Sahnede yüzlerce figür var. Prens A'zam Şah, oğlu Wala Jah ile şehre giriyor. Kalabalığın bir kısmı kendilerine atılan paraları kapmaya çalışıyor. Müze, bu türde başka bir çizim bilinmediğini yazıyor. Çizim belli bir günü gösteriyor: A'zam Şah 1701'de Gujarat valisi oldu ve Ahmedabad bu eyaletin merkeziydi ([Vikipedi](https://en.wikipedia.org/wiki/Gujarat_Subah)).

Cleveland Sanat Müzesi'nin açık verisinde de aynı tablo var. 68.832 kaydın 237'sinde “c. 1700” yazıyor. “c. 1701” yazan yine tek bir eser var: Carlo Maratti'nin eşini gösteren [Portrait of Francesca Gommi Maratti](https://clevelandart.org/art/2018.1). Müzenin notuna göre ressamın ilk eşi 1700'de öldü. Maratti, uzun yıllardır birlikte olduğu Francesca Gommi ile evlendi. Portre büyük olasılıkla bu evlilikten kısa süre sonra yapıldı.

İki müzenin tek “1701”i de birinin hayatındaki bir olaya bağlı: bir valinin şehre girişi ve bir ressamın evliliği. İki örnekte de tahmini tarihi tek bir yıla bu dayanak indiriyor. Dayanak yoksa tarih kolayca yuvarlak bir sayıya yerleşebiliyor. Bu yazı o yuvarlak sayıları sayıyor. Sonuç kısaca şu: eserin yapanı kayıtlı değilse ya da eser çok eskiyse, tarihi çok daha sık sıfırla bitiyor.

## Nüfus sayımından ödünç bir ölçü

Nüfus sayımlarında yaşını tam bilmeyen kişiler çoğu zaman yuvarlak bir sayı söyler: 40, 45, 50. Bu yüzden sayım tablolarında sonu 0 ve 5 ile biten yaşlar kabarır. Nüfus bilimciler buna yaş yığılması diyor.

Yığılmanın yaygın bir ölçüsü Whipple endeksi. Hesap kısa. Sonu 0 ya da 5 ile biten yaşların payı beşte bire bölünür ve 100 ile çarpılır. Kimse yuvarlamıyorsa endeks 100 çıkar. Herkes sonu 0 ya da 5 olan bir yaş söylüyorsa 500. Birleşmiş Milletler bu değerleri beş sınıfta topluyor. 105'in altı “yüksek doğrulukta veri”, 175 ve üstü “çok kaba veri” sayılıyor ([BM Demografi Yıllığı](https://unstats.un.org/unsd/demographic/products/dyb/DYBcensus/V1_Notes1c.pdf)).

İktisat tarihçileri aynı yığılmayı geçmiş toplumların sayı becerisini ölçmek için kullanıyor ([A'Hearn, Baten ve Crayen, 2009](https://doi.org/10.1017/S0022050709001120)). Bu yazıda ölçü sanat eserlerinin yapıldığı yıllara uygulanıyor.

Müze etiketleri bu test için elverişli, çünkü iki tür tarih yan yana duruyor. Birinde yalnızca yıl yazıyor, “1853” gibi. Ötekinde yılın önünde “ca.” var. Latince circa'nın kısaltması, “yaklaşık” demek. Getty'nin katalog rehberi CDWA, kesin yıl bilinmiyorsa yılın önüne “ca.” konmasını istiyor. Aynı rehber, kesin tarih bilinmediğinde tarihin uygun düştükçe en yakın on yıla ya da yüzyıla göre verilmesini de öneriyor ([Getty](https://www.getty.edu/publications/categories-description-works-art/categories/object-architecture-group/4/)). Yani yuvarlama, kuralların bir parçası.

Test basit. Sonu 0 ya da 5 ile biten yıllara burada yuvarlak yıl deniyor. Tahmini yıllar yuvarlanmıyorsa, son rakamları yalın yıllardaki gibi eşit dağılmalı. Her rakamın payı yüzde 10 civarında kalmalı.

## Sıfırın çekimi

Met'te yalın yılların yüzde 10,3'ü 0 ile bitiyor. Bu, beklenen yüzde 10'a çok yakın. “ca.” ile yazılan yıllarda pay yüzde 38,2. Tahmini yılların yüzde 17'si de 5 ile bitiyor. Diğer sekiz rakamın her biri yüzde 4 ile 8 arasında kalıyor.

&#91;embedded content: Met Open Access CSV, 30 Kasım 2026 sürümü · 20.765 tahmini ve 49.577 yalın birim, alım partisi başına bir birim · yuvarlak\_yillar.py ile hesaplandı\]

Whipple endeksi bu farkı tek sayıya indiriyor. Met'te yalın yıllar için endeks 100, yani yığılma görülmüyor. Tahmini yıllar için 276. Cleveland'da aynı iki sayı 93 ve 303. İki müzenin tahmini tarihleri de BM ölçeğinde “çok kaba veri” sınıfına giriyor. Basit bir varsayımla endeksten bir oran da çıkıyor: tahmini tarihlerin aşağı yukarı yarısı beşin katına yuvarlanmış. Bu pay Met'te yüzde 44, Cleveland'da yüzde 51. Hesabın ayrıntısı Yöntem bölümünde.

Komşu yıllara bakınca fark somutlaşıyor. Met'te “ca. 1600” yazan 524 kayıt var, “ca. 1601” yazan 4. “ca. 1750” 632 kez geçiyor, “ca. 1751” 14 kez. “ca. 1800” ile “ca. 1801” arasındaki oran 716'ya 20. 1800'de, 1801'dekinin otuz altı katı eser yapılmış olması beklenmez. Bu tepeleri yuvarlanan tahminler oluşturuyor.

Met'te en kalabalık tahmini yıl ise 1888. Bu yılı taşıyan 2.110 kaydın 1.800'ü tek bir bağışçıdan geliyor: Jefferson R. Burdick'in [kart koleksiyonundan](https://www.metmuseum.org/art/collection/search/411299). Tek bir koleksiyon böyle kendi tepesini yaratabiliyor. Bu yüzden hesapta aynı alım partisinden gelip aynı yılı taşıyan kayıtlar bir kez sayıldı.

Milattan önceki tarihlerde yuvarlamanın adımı büyüyor. Met'in Yunan ve Roma eserlerinde (554 birim) tahmini yılların yüzde 95'i 10'un katı, yüzde 23'ü 100'ün katı. Mısır eserlerinde 100'ün katı olanların payı yüzde 50 (56 birimden 28'i). Yuvarlama olmasaydı bu paylar yüzde 10 ve yüzde 1 olurdu.

## Adı olmayanın yılı

Yuvarlama her eserde aynı ölçüde görülmüyor. Belirgin farklardan biri, eseri yapanın bilinip bilinmemesi. Met'te yapanın adı kayıtlı eserlerde tahmini yılların yüzde 31'i 0 ile bitiyor. Ad kayıtlı değilse bu pay yüzde 58. Cleveland'da fark daha da büyük: yüzde 34'e karşı yüzde 80.

Akla ilk gelen itiraz şu olabilir: isimsiz eserler daha eski, eski eserlerin tarihi de zaten daha belirsiz. Veri bu itirazı karşılıyor. Fark 15. yüzyıldan 20. yüzyıla kadar her yüzyılda, iki müzede de sürüyor. Met'te 17. yüzyıldan kalan isimsiz eserlerin tahmini yıllarının yüzde 82'si 0 ile bitiyor. Aynı yüzyılda yapanın adı kayıtlı eserlerde bu pay yüzde 35.

&#91;embedded content: Met ve Cleveland Open Access CSV · “ca.” ile yazılan yıllar, 15. → 20. yüzyıl, alım partisi başına bir birim · yuvarlak\_yillar.py ile hesaplandı\]

Bölümlere ayırınca da sonuç pek değişmiyor. İki grupta da en az 50 birimi olan bölümlere bakıldı. İsimsiz eserlerin tarihleri Met'te 10 bölümün 9'unda, Cleveland'da 3 bölümün üçünde de daha yuvarlak. Tek istisna Met'in Desen ve Baskı bölümü. Bölümler arasındaki fark da büyük. Met'te tahmini yılların 0 ile bitme payı Orta Çağ Sanatı bölümünde yüzde 82, Silah ve Zırh bölümünde yüzde 72. Desen ve Baskı bölümünde yüzde 27, Fotoğraf bölümünde yüzde 31.

Adı bilinen eserlerde de yuvarlama var, yalnızca daha az. Kesinliği, ismin etrafında biriken bilgi artırıyor gibi görünüyor. Vermeer iyi bir örnek. Ressam resimlerinin yalnızca üçüne tarih yazdı ([Essential Vermeer](https://www.essentialvermeer.com/references/dates.html)). Geri kalanların tarihi araştırmacıların tahminlerine dayanıyor. Yine de Met'teki beş Vermeer resmi dar aralıklarla tarihleniyor. [Young Woman with a Water Pitcher](https://www.metmuseum.org/art/collection/search/437881) “ca. 1662” olarak kayıtlı. Diğer dördünün tarihi iki ya da üç yılı kapsıyor.

Ün ise bu kesinliği getirmiyor. Met bazı eserleri “öne çıkan eser” olarak işaretliyor. Koleksiyon belgesi bunları popüler ve önemli eserler diye tanımlıyor ([Met API](https://metmuseum.github.io/)). Bu eserlerin tahmini yılları daha da yuvarlak: Whipple endeksi 271 birimde 351, koleksiyonun geri kalanında 275. Bu karşılaştırmada eserlerin yaşı ve bölümü hesaba katılmadı.

## Etiketin arkasındaki aralık

Etiket tek bir yıl gösteriyor. Müzenin veri tabanı ise arka planda bir aralık tutuyor. Met her kayıt için makinenin okuyabileceği bir başlangıç ve bir bitiş yılı saklıyor ([Met API](https://metmuseum.github.io/)). “ca.” ile tek bir yıl yazan kayıtların yüzde 51'inde bu aralık, yazılan yılın beş yıl öncesinden beş yıl sonrasına uzanıyor. Vermeer'in “ca. 1662” tarihli resmi veri tabanında 1657 → 1667. Getty rehberi de son birkaç yüzyılın “ca.” tarihleri için aramada on yıllık bir aralık öneriyor ([Getty](https://www.getty.edu/publications/categories-description-works-art/categories/object-architecture-group/4/)).

Bazı aralıklar çok daha geniş. Ahmedabad çizimi etikette “ca. 1701”, veri tabanında 1676 → 1726. Elli yıllık bir pencere. Bir olaya bağlanan tarih bile veri tabanında geniş bir payla saklanabiliyor. Sanat tarihinin hata payı bu aralıklarda yazılı duruyor. Etikette bu paydan geriye iki iz kalıyor: “ca.” kısaltması ve çoğu zaman yuvarlak bir yıl.

## Sıfırı okumak

Yuvarlak yıl, belirsizliği açıkça gösteriyor. Katalogcu kesin yılı bilmediğinde bunu “ca.” ile söylüyor ve tarihi sık sık en yakın yuvarlak sayıya bırakıyor. Bu yazıdaki sayılar, yuvarlak yılların nerede toplandığını gösteriyor: eski eserlerde, Orta Çağ eserlerinde, silah ve zırhlarda ve her yüzyılda yapanı bilinmeyen eserlerde.

Ahmedabad çizimini 1701'e resmin gösterdiği gün bağlıyor, Maratti portresini bir evlilik. Met'te “ca. 1700” yazan 389 kaydın arasında Orta Tibet'ten Buda Amitabha'yı gösteren [bir thangka](https://www.metmuseum.org/art/collection/search/72419) var. Fransa'da yapılmış [bir müzet](https://www.metmuseum.org/art/collection/search/503578), yani küçük bir gayda, ve Meksika'dan [bir çikolata kavanozu](https://www.metmuseum.org/art/collection/search/4470) da bu kayıtlar arasında. Üçünün de yapanı kayıtlı değil. Onlar için elde kalan sayı 1700.

Bir müzede “ca.” ile başlayan ve sıfırla biten bir tarih gördüğünüzde, onu bir ölçüm gibi okuyabilirsiniz. Çoğu zaman o sıfır, eser hakkında günümüze ulaşan bilginin nerede bittiğini gösteriyor.

## Yöntem

**Veri.** [Met Open Access CSV](https://github.com/metmuseum/openaccess), 30 Kasım 2026 sürümü, 503.480 kayıt. [Cleveland Museum of Art Open Access CSV](https://github.com/ClevelandMuseumArt/openaccess), 4 Aralık 2026 sürümü, 68.832 kayıt. İkisi de CC0 lisanslı, yani izin almadan kullanılabiliyor. Tarih için Met'te “Object Date”, Cleveland'da “creation\_date” alanı kullanıldı. Met'in başlangıç ve bitiş yılı alanları (“Object Begin Date”, “Object End Date”) müzenin [API belgesinde](https://metmuseum.github.io/) tanımlı.

**Seçim.** Yalnızca tarihi tek bir yıl olarak yazılmış kayıtlar alındı. Yalın yıl (“1853”) kesin, “ca.”, “c.” ya da “circa” ile yazılan yıl (“ca. 1850”) tahmini sayıldı. Aralık veren tarihler, yüzyıllar ve diğer biçimler dışarıda kaldı. Pencere 1000 → 1999 yılları. Böylece her son rakam aynı sayıda yılda yer alıyor. Milattan önceki tarihler ayrıca sayıldı: Met'in Yunan ve Roma ile Mısır bölümlerinde “ca.” ile tek bir yıl yazan kayıtlar.

**Sayma birimi.** Bazı eserler parça parça kaydediliyor. Cleveland'da [Tûtînâme](https://clevelandart.org/art/1962.279) el yazmasının resimleri ayrı ayrı kayıtlı: yaklaşık 1560 tarihli 654 kayıt. Met'te 1888 tarihli 1.800 kart da tek bir bağıştan geliyor. Tek bir parti sonucu bozmasın diye, aynı alım partisinden gelen ve aynı yılı taşıyan kayıtlar bir kez sayıldı. Parti, envanter numarasının ilk iki parçası: 1962.279.12 için 1962.279. Böylece Met'te 20.765 tahmini ve 49.577 kesin birim kaldı; Cleveland'da 4.470 ve 18.681. Düzeltme Met'te 0 ile biten payı neredeyse değiştirmiyor (yüzde 38,3 yerine 38,2). Cleveland'da payı yüzde 50,8'den 44,7'ye indiriyor. Yazıdaki oranlar ve endeksler düzeltilmiş sayılardan. Girişteki etiket sayıları, komşu yıl karşılaştırmaları, 1888 sayıları ve veri tabanındaki aralık payı ise kayıt başına.

**Ölçüler.** Son rakam payları ve BM tanımıyla Whipple endeksi. Yuvarlanan pay için şu varsayım kullanıldı: yuvarlayanlar hep beşin katını seçer, ötekilerin son rakamı eşit dağılır. Bu durumda endeksin 100'ü aşan kısmı 400'e bölününce yuvarlanan pay çıkar. Met için 276'nın 100'ü aşan kısmı 176, bunun 400'e bölümü 0,44. Yüzde 95 güven aralıkları Wilson yöntemiyle hesaplandı ([Wilson, 1927](https://doi.org/10.1080/01621459.1927.10502953)). Tahmini yıllar için endeks Met'te 276 (aralık 273 → 279), Cleveland'da 303 (295 → 310). Öne çıkan eserlerde 351 (322 → 376). Ek bir kontrol: Met'te tarih satırında “dated” yazan, yani yılı eserin üstünden okunan 751 birimde endeks 108. Aralığı 100'ü de kapsıyor, yani belirgin bir yığılma yok.

**İsim.** Met'te “Artist Display Name”, Cleveland'da “creators” alanı boşsa ya da yalnızca “Unknown”, “Unidentified”, “Anonymous” gibi ifadeler taşıyorsa eser isimsiz sayıldı. Atölye ve üretici adları isimli sayıldı. Bölüm karşılaştırmasına en az 100 birimi olan ve iki grubun her birinde en az 50 birim bulunan bölümler alındı.

**Sınırlar.** Yalın yılların bir kısmı da tahmin olabilir. Bu, iki grup arasındaki farkı küçültür. Bulgular bir ilişkiyi gösteriyor. Nedensellik bu yazıda sınanmadı. Müzeler kayıtlarını sık güncelliyor; sayılar sürüme göre biraz oynayabilir.

**Yazılım.** Python 3, yalnızca standart kütüphane. Betik: yuvarlak\_yillar.py. İki dosyayı yirmi saniyeden kısa sürede işliyor ve yazıdaki bütün sayıları üretiyor.

## Kaynaklar

**Veri**

- The Metropolitan Museum of Art, [Open Access CSV](https://github.com/metmuseum/openaccess). CC0. Sürüm: 30 Kasım 2026, commit edaffe3.
- The Metropolitan Museum of Art, [Collection API belgesi](https://metmuseum.github.io/).
- The Cleveland Museum of Art, [Open Access](https://github.com/ClevelandMuseumArt/openaccess). CC0. Sürüm: 4 Aralık 2026, commit 06d5081.

**Eserler**

- [Prince A'zam Shah Enters Ahmedabad](https://www.metmuseum.org/art/collection/search/76035), Chitarman II (Kalyan Das) atfıyla, ca. 1701. Met, 2022.194.
- Carlo Maratti, [Portrait of Francesca Gommi Maratti](https://clevelandart.org/art/2018.1), c. 1701. Cleveland, 2018.1.
- Johannes Vermeer, [Young Woman with a Water Pitcher](https://www.metmuseum.org/art/collection/search/437881), ca. 1662. Met, 89.15.21.
- [Amitabha, the Buddha of the Western Pure Land (Sukhavati)](https://www.metmuseum.org/art/collection/search/72419), thangka, Orta Tibet, ca. 1700. Met, 2004.139.
- [Musette Baroque](https://www.metmuseum.org/art/collection/search/503578), Fransa, ca. 1700. Met.
- [Chocolate Jar](https://www.metmuseum.org/art/collection/search/4470), Meksika, ca. 1700. Met, 11.87.7.
- Allen & Ginter, [Card 415, Emma Abbott](https://www.metmuseum.org/art/collection/search/411299), Actors and Actresses serisi, ca. 1888. Met, Jefferson R. Burdick koleksiyonu.
- [Tûtînâme (Tales of a Parrot)](https://clevelandart.org/art/1962.279), c. 1560. Cleveland, 1962.279.

**Yöntem ve bağlam**

- United Nations, [Demographic Yearbook, notes to Table 1c: Whipple's Index](https://unstats.un.org/unsd/demographic/products/dyb/DYBcensus/V1_Notes1c.pdf).
- A'Hearn, B., Baten, J. ve Crayen, D. (2009). Quantifying Quantitative Literacy: Age Heaping and the History of Human Capital. *The Journal of Economic History*, 69(3), 783 → 808. [doi:10.1017/S0022050709001120](https://doi.org/10.1017/S0022050709001120)
- Wilson, E. B. (1927). Probable Inference, the Law of Succession, and Statistical Inference. *Journal of the American Statistical Association*, 22(158), 209 → 212. [doi:10.1080/01621459.1927.10502953](https://doi.org/10.1080/01621459.1927.10502953)
- Getty Research Institute, [Categories for the Description of Works of Art (CDWA), 4. Creation](https://www.getty.edu/publications/categories-description-works-art/categories/object-architecture-group/4/).
- Essential Vermeer, [Dating Vermeer's Paintings](https://www.essentialvermeer.com/references/dates.html).
- Vikipedi, [Gujarat Subah](https://en.wikipedia.org/wiki/Gujarat_Subah).

**Yazılım**

- Python 3 standart kütüphanesi. Betik: yuvarlak\_yillar.py.
