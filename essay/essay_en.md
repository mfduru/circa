# Art history's margin of error

Dec 5, 2026

*On a museum label, the “ca.” before a year marks an estimate. Open data from two large museums makes it possible to count these estimates. Counted, they show which years the estimates pile up on.*

The Metropolitan Museum of Art in New York (the Met) publishes its collection records as a file that anyone can download. The version of 30 November 2026 holds 503,480 records. In 389 of them the date line reads “ca. 1700”. Only one record reads “ca. 1701”.

That one object is a drawing: [Prince A'zam Shah Enters Ahmedabad](https://www.metmuseum.org/art/collection/search/76035). The Met attributes it to the Indian painter Chitarman II (Kalyan Das). The scene holds hundreds of figures. Prince A'zam Shah rides into the city with his son Wala Jah. Part of the crowd scrambles for coins thrown to them. The museum notes that no other drawing of this kind is known. The drawing shows a particular day: A'zam Shah became governor of Gujarat in 1701, and Ahmedabad was the capital of the province ([Wikipedia](https://en.wikipedia.org/wiki/Gujarat_Subah)).

The open data of the Cleveland Museum of Art shows the same pattern. Of its 68,832 records, 237 read “c. 1700”. Again, only one object reads “c. 1701”: Carlo Maratti's [Portrait of Francesca Gommi Maratti](https://clevelandart.org/art/2018.1), a portrait of his wife. According to the museum, the painter's first wife died in 1700. Maratti then married Francesca Gommi, his partner of many years. The portrait was most likely painted soon after the wedding.

In both museums, the single “1701” is tied to an event in someone's life: a governor's entry into a city and a painter's marriage. In both cases this anchor narrows the estimate to one year. Without such an anchor, a date can easily settle on a round number. This essay counts those round numbers. The result in brief: when the maker is not recorded, or the object is very old, its date ends in zero far more often.

## A measure borrowed from the census

In a census, people who do not know their exact age often give a round number: 40, 45, 50. Census tables therefore swell at ages ending in 0 and 5. Demographers call this age heaping.

A common measure of heaping is Whipple's index. The arithmetic is short. Take the share of ages ending in 0 or 5, divide it by one fifth and multiply by 100. If nobody rounds, the index is 100. If everybody gives an age ending in 0 or 5, it is 500. The United Nations sorts these values into five classes. Below 105 counts as “highly accurate” data, 175 and above as “very rough” data ([UN Demographic Yearbook](https://unstats.un.org/unsd/demographic/products/dyb/DYBcensus/V1_Notes1c.pdf)).

Economic historians use the same heaping to measure numeracy in past societies ([A'Hearn, Baten and Crayen, 2009](https://doi.org/10.1017/S0022050709001120)). This essay applies the measure to the years in which works of art were made.

Museum labels suit this test because two kinds of date sit side by side. One gives only a year, such as “1853”. The other puts “ca.” before the year. It is short for the Latin circa, “about”. The Getty's cataloguing guide, CDWA, advises putting “ca.” before the year when the exact year is unknown. The same guide also advises giving an unknown date to the nearest decade or century when appropriate ([Getty](https://www.getty.edu/publications/categories-description-works-art/categories/object-architecture-group/4/)). So rounding is part of the rules.

The test is simple. Here, a year ending in 0 or 5 is called a round year. If estimated years are not rounded, their last digits should spread evenly, as bare years do. Each digit should then hold about 10 percent.

## The pull of zero

At the Met, 10.3 percent of bare years end in 0. That is very close to the expected 10 percent. Among years written with “ca.”, the share is 38.2 percent. Another 17 percent of estimated years end in 5. Each of the other eight digits holds between 4 and 8 percent.

&#91;embedded content: Met Open Access CSV, 30 November 2026 version · 20,765 estimated and 49,577 bare units, one unit per acquisition lot · computed with yuvarlak\_yillar.py\]

Whipple's index turns this gap into a single number. At the Met the index for bare years is 100, so no heaping shows. For estimated years it is 276. At Cleveland the same two numbers are 93 and 303. In both museums the estimated dates fall into the UN's “very rough” class. A simple assumption turns the index into a share: roughly half of all estimated dates were rounded to a multiple of five. The share is 44 percent at the Met and 51 percent at Cleveland. The Method section gives the details.

Neighbouring years make the gap concrete. At the Met, 524 records read “ca. 1600” and 4 read “ca. 1601”. The label “ca. 1750” appears 632 times, “ca. 1751” 14 times. The ratio between “ca. 1800” and “ca. 1801” is 716 to 20. Nobody would expect 36 times as many objects to have been made in 1800 as in 1801. Rounded estimates build these peaks.

The most common estimated year at the Met is 1888. Of the 2,110 records that carry it, 1,800 come from a single donor: Jefferson R. Burdick's [card collection](https://www.metmuseum.org/art/collection/search/411299). One collection can create a peak of its own. That is why records from the same acquisition lot carrying the same year were counted once.

Before the common era, the rounding step grows. In the Met's Greek and Roman Art department (554 units), 95 percent of estimated years are multiples of 10 and 23 percent are multiples of 100. In Egyptian Art, multiples of 100 make up 50 percent (28 of 56 units). Without rounding, these shares would be 10 percent and 1 percent.

## The year of the nameless

Rounding is not spread evenly across objects. One clear difference is whether the maker is known. At the Met, 31 percent of estimated years end in 0 when the maker's name is recorded. When no name is recorded, the share is 58 percent. At Cleveland the gap is wider still: 34 percent against 80 percent.

An obvious objection: anonymous works are older, and the dates of older works are less certain anyway. The data meet this objection. The gap holds in every century from the 15th to the 20th, in both museums. At the Met, 82 percent of the estimated years of anonymous works from the 17th century end in 0. For works from the same century with a recorded maker, the share is 35 percent.

&#91;embedded content: Met and Cleveland Open Access CSV · years written with “ca.”, 15th → 20th century, one unit per acquisition lot · computed with yuvarlak\_yillar.py\]

Splitting by department barely changes the result. Departments with at least 50 units in each group were compared. Anonymous works have rounder dates in 9 of 10 such departments at the Met and in all 3 at Cleveland. The one exception is the Met's Drawings and Prints. The departments also differ widely from one another. At the Met, the share of estimated years ending in 0 is 82 percent in Medieval Art and 72 percent in Arms and Armor. It is 27 percent in Drawings and Prints and 31 percent in Photographs.

Works with a known maker are rounded too, only less. The knowledge that gathers around a name seems to add precision. Vermeer is a good example. He dated only three of his paintings ([Essential Vermeer](https://www.essentialvermeer.com/references/dates.html)). The dates of the others rest on scholars' estimates. Even so, the Met dates its five Vermeers within narrow ranges. [Young Woman with a Water Pitcher](https://www.metmuseum.org/art/collection/search/437881) is recorded as “ca. 1662”. The dates of the other four each span two or three years.

Fame does not bring this precision. The Met flags some objects as highlights. Its collection documentation describes them as popular and important artworks ([Met API](https://metmuseum.github.io/)). Their estimated years are even rounder: Whipple's index is 351 across 271 units, against 275 for the rest of the collection. This comparison does not account for the age or department of the objects.

## The range behind the label

A label shows a single year. Behind it, the museum's database keeps a range. For every record, the Met stores a start year and an end year that a computer can read ([Met API](https://metmuseum.github.io/)). In 51 percent of records with a single “ca.” year, the range spans five years on each side. Vermeer's painting dated “ca. 1662” appears in the database as 1657 → 1667. The Getty guide likewise recommends a search range of ten years for “ca.” dates from the last few centuries ([Getty](https://www.getty.edu/publications/categories-description-works-art/categories/object-architecture-group/4/)).

Some ranges are much wider. The Ahmedabad drawing reads “ca. 1701” on the label and 1676 → 1726 in the database. That is a window of fifty years. Even a date tied to an event can be stored with a wide margin. Art history's margin of error is written into these ranges. On the label, two traces of it remain: the abbreviation “ca.” and, often, a round year.

## Reading the zero

A round year shows uncertainty openly. A cataloguer who does not know the exact year says so with “ca.” and often leaves the date at the nearest round number. The numbers in this essay show where round years gather: in ancient objects, in medieval art, in arms and armour. In every century, they also gather among works whose makers are unknown.

The day it shows ties the Ahmedabad drawing to 1701. A marriage does the same for the Maratti portrait. Among the 389 Met records that read “ca. 1700” is [a thangka](https://www.metmuseum.org/art/collection/search/72419) from Central Tibet showing the Buddha Amitabha. So are a small French bagpipe called [a musette](https://www.metmuseum.org/art/collection/search/503578) and [a chocolate jar](https://www.metmuseum.org/art/collection/search/4470) from Mexico. None of the three has a recorded maker. For them, the number that remains is 1700.

When you see a museum date that begins with “ca.” and ends in zero, you can read it like a measurement. More often than not, that zero marks where surviving knowledge of the object ends.

## Method

**Data.** [Met Open Access CSV](https://github.com/metmuseum/openaccess), version of 30 November 2026, 503,480 records. [Cleveland Museum of Art Open Access CSV](https://github.com/ClevelandMuseumArt/openaccess), version of 4 December 2026, 68,832 records. Both are released under CC0, so they can be used without permission. Dates come from the “Object Date” field at the Met and the “creation\_date” field at Cleveland. The Met's start and end year fields (“Object Begin Date”, “Object End Date”) are defined in the museum's [API documentation](https://metmuseum.github.io/).

**Selection.** Only records whose date is written as a single year were kept. A bare year (“1853”) counts as exact. A year written with “ca.”, “c.” or “circa” (“ca. 1850”) counts as estimated. Date ranges, centuries and other forms were left out. The window is the years 1000 → 1999, so every last digit appears in the same number of years. Dates before the common era were counted separately: records giving a single year with “ca.” in the Met's Greek and Roman Art and Egyptian Art departments.

**Counting unit.** Some objects are catalogued in parts. At Cleveland, the pictures of the manuscript [Tales of a Parrot](https://clevelandart.org/art/1962.279) are catalogued one by one: 654 records dated about 1560. At the Met, 1,800 cards dated about 1888 come from a single gift. So that one lot cannot sway the result, records from the same acquisition lot that carry the same year were counted once. The lot is the first two parts of the accession number: 1962.279 for 1962.279.12. This leaves 20,765 estimated and 49,577 exact units at the Met, and 4,470 and 18,681 at Cleveland. At the Met the correction barely moves the share ending in 0 (38.2 percent instead of 38.3). At Cleveland it lowers the share from 50.8 to 44.7 percent. Shares and indexes in the essay use the corrected counts. The label counts in the opening, the neighbouring year comparisons, the 1888 counts and the share of database ranges are per record.

**Measures.** Last digit shares, and Whipple's index as the UN defines it. The rounded share rests on one assumption: rounders always pick a multiple of five, and everyone else's last digits spread evenly. Under this assumption, the part of the index above 100, divided by 400, gives the rounded share. For the Met, 276 minus 100 is 176, and 176 divided by 400 is 0.44. The 95 percent confidence intervals use Wilson's method ([Wilson, 1927](https://doi.org/10.1080/01621459.1927.10502953)). For estimated years the index is 276 at the Met (interval 273 → 279) and 303 at Cleveland (295 → 310). For highlights it is 351 (322 → 376). An extra check: at the Met, the 751 units whose date line reads “dated”, meaning the year is read off the object itself, have an index of 108. Their interval includes 100, so no clear heaping shows.

**Names.** An object counts as anonymous when the “Artist Display Name” field at the Met or the “creators” field at Cleveland is empty or holds only phrases such as “Unknown”, “Unidentified” or “Anonymous”. Names of workshops and manufacturers count as names. The department comparison includes departments with at least 100 units overall and at least 50 units in each group.

**Limits.** Some bare years may also be estimates. That would shrink the gap between the two groups. The findings show an association. This essay does not test causation. Museums update their records often, so the counts may shift a little between versions.

**Software.** Python 3, standard library only. Script: yuvarlak\_yillar.py. It processes both files in under twenty seconds and produces every number in the essay.

## Sources

**Data**

- The Metropolitan Museum of Art, [Open Access CSV](https://github.com/metmuseum/openaccess). CC0. Version: 30 November 2026, commit edaffe3.
- The Metropolitan Museum of Art, [Collection API documentation](https://metmuseum.github.io/).
- The Cleveland Museum of Art, [Open Access](https://github.com/ClevelandMuseumArt/openaccess). CC0. Version: 4 December 2026, commit 06d5081.

**Works**

- [Prince A'zam Shah Enters Ahmedabad](https://www.metmuseum.org/art/collection/search/76035), attributed to Chitarman II (Kalyan Das), ca. 1701. Met, 2022.194.
- Carlo Maratti, [Portrait of Francesca Gommi Maratti](https://clevelandart.org/art/2018.1), c. 1701. Cleveland, 2018.1.
- Johannes Vermeer, [Young Woman with a Water Pitcher](https://www.metmuseum.org/art/collection/search/437881), ca. 1662. Met, 89.15.21.
- [Amitabha, the Buddha of the Western Pure Land (Sukhavati)](https://www.metmuseum.org/art/collection/search/72419), thangka, Central Tibet, ca. 1700. Met, 2004.139.
- [Musette Baroque](https://www.metmuseum.org/art/collection/search/503578), France, ca. 1700. Met.
- [Chocolate Jar](https://www.metmuseum.org/art/collection/search/4470), Mexico, ca. 1700. Met, 11.87.7.
- Allen & Ginter, [Card 415, Emma Abbott](https://www.metmuseum.org/art/collection/search/411299), from the Actors and Actresses series, ca. 1888. Met, Jefferson R. Burdick Collection.
- [Tales of a Parrot (Tutinama)](https://clevelandart.org/art/1962.279), c. 1560. Cleveland, 1962.279.

**Method and context**

- United Nations, [Demographic Yearbook, notes to Table 1c: Whipple's Index](https://unstats.un.org/unsd/demographic/products/dyb/DYBcensus/V1_Notes1c.pdf).
- A'Hearn, B., Baten, J. and Crayen, D. (2009). Quantifying Quantitative Literacy: Age Heaping and the History of Human Capital. *The Journal of Economic History*, 69(3), 783 → 808. [doi:10.1017/S0022050709001120](https://doi.org/10.1017/S0022050709001120)
- Wilson, E. B. (1927). Probable Inference, the Law of Succession, and Statistical Inference. *Journal of the American Statistical Association*, 22(158), 209 → 212. [doi:10.1080/01621459.1927.10502953](https://doi.org/10.1080/01621459.1927.10502953)
- Getty Research Institute, [Categories for the Description of Works of Art (CDWA), 4. Creation](https://www.getty.edu/publications/categories-description-works-art/categories/object-architecture-group/4/).
- Essential Vermeer, [Dating Vermeer's Paintings](https://www.essentialvermeer.com/references/dates.html).
- Wikipedia, [Gujarat Subah](https://en.wikipedia.org/wiki/Gujarat_Subah).

**Software**

- Python 3 standard library. Script: yuvarlak\_yillar.py.
