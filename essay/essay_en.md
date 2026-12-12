# Art history's margin of error

*On museum labels, the “ca.” in front of a year is a sign of an estimate. It makes life a lot easier for art history professors and art lovers alike. The open data of two large museums is a good place to study these estimates. Looked at closely, it shows quite clearly which years they pile up on.*

The Metropolitan Museum of Art in New York, the Met for short, publishes all of its collection records as a single file that anyone can download. The version of 30 November 2026 holds exactly 503,480 records. In 389 of them the date line reads “ca. 1700”. There is only one record that reads “ca. 1701”.

That object is a drawing called [Prince A’zam Shah Enters Ahmedabad](https://www.metmuseum.org/art/collection/search/76035). The Met attributes it to the Indian painter Chitarman II (Kalyan Das). Painted in colour and gold on paper, it measures about 36 × 62 centimetres. It holds hundreds of figures. Prince A’zam Shah rides into the city with his son Wala Jah, while part of the crowd scrambles for the coins thrown to them. The Met bought it in 2022 from the collection of Howard Hodgkin. The drawing’s estimated date actually comes from the moment it shows. A’zam Shah became governor of Gujarat in 1701, and Ahmedabad was the capital of the province ([Wikipedia](https://en.wikipedia.org/wiki/Gujarat_Subah)).

The open data of the Cleveland Museum of Art tells the same story. Of its 68,832 records, 237 read “c. 1700”, but again only one object reads “c. 1701”. It is Carlo Maratti’s [Portrait of Francesca Gommi Maratti](https://clevelandart.org/art/2018.1), an oil on canvas of about 99 × 75 centimetres. According to the museum, the painter’s first wife died in 1700. This cleared the way for Maratti to marry Francesca Gommi, his partner of many years. Francesca had modelled for Maratti since the 1670s and was the mother of his only child, Faustina. The portrait was most likely painted soon after the wedding. There is another picture inside the painting. It is a drawing of Venus breaking the arrows of love of her son Cupid. The museum reads it as a nod to the idea that love conquers all.

The single “1701” in each museum is tied to an event in someone’s life. One is a governor entering a city and the other is a painter’s wedding. That kind of anchor is what narrows an estimated date down to one year. Without an anchor, the date easily settles on a round number. This essay counts those round numbers and looks at them closely. Why? Why not. To give away the ending, when the maker’s name is not recorded or the object is very old, the estimated date usually ends in zero.

## A measure borrowed from the census

In a census, someone who does not know their exact age will usually give a round number such as 40, 45 or 50. This is why ages ending in 0 and 5 look swollen in census tables. Demographers call this age heaping.

One common measure of this heaping is Whipple’s index. The calculation is actually very short. The share of ages ending in 0 or 5 is divided by one fifth and multiplied by 100.

```latex
\text{Whipple's index} = \frac{P_{25} + P_{30} + P_{35} + \dots + P_{60}}{\frac{1}{5}\left(P_{23} + P_{24} + P_{25} + \dots + P_{62}\right)} \times 100
```

Each P in the formula is the number of people who give that age. P₂₅, for example, is the number of people who say they are 25. The top holds the ages ending in 0 or 5, and the bottom holds every age from 23 to 62. In that range each last digit appears exactly four times. So when nobody rounds, the top comes to roughly one fifth of the bottom.

If nobody rounds, the index is 100. If everyone gives an age ending in 0 or 5, it is 500. The United Nations sorts these values into five classes. Below 105 counts as “highly accurate data”, and 175 or more as “very rough data” ([UN Demographic Yearbook](https://unstats.un.org/unsd/demographic/products/dyb/DYBcensus/V1_Notes1c.pdf)).

Economic historians use the same heaping to measure how numerate past societies were ([A’Hearn, Baten and Crayen, 2009](https://doi.org/10.1017/S0022050709001120)). This essay applies the same measure to the years in which works of art were made.

The pull of round numbers shows up in other parts of life too. A study of about 9.8 million marathon results found that finishing times bunch up just below round times such as 4 hours ([Allen and others, 2017](https://doi.org/10.1287/mnsc.2015.2417)). Runners plan their race so they stay under that line, and they adjust their pace as they near the finish. On a museum label the object itself stays as it is. The rounding happens only in the year that is written down.

Museum labels suit this test well, because two kinds of date sit side by side. One gives only the year, for example “1853”. The other puts “ca.” in front of the year. “ca.” is short for the Latin word circa and means “about”. The Getty’s cataloguing guide, CDWA, asks for “ca.” in front of the year when the exact year is not known. The same guide also suggests giving an uncertain date to the nearest decade or century where that fits ([Getty](https://www.getty.edu/publications/categories-description-works-art/categories/object-architecture-group/4/)). So rounding is actually part of the rules.

The test itself is quite simple. Let us call years ending in 0 or 5 round years. A bare year is a year written on its own, with no “ca.” in front, for example “1853”. If estimated years were not rounded, their last digits should be spread as evenly as those of bare years. In other words, each digit should hold about 10%.

## The pull of zero

Now let us look at the numbers. At the Met, 10.3% of bare years end in 0, which is very close to the expected 10%. For years written with “ca.”, this share climbs to 38.2%. Another 17% of estimated years end in 5. Each of the other eight digits stays between 4% and 8%. In Cleveland the picture is even clearer. There, 44.7% of estimated years end in 0 and 15.8% end in 5.

::: chart digits
Met Open Access CSV, version of 30 November 2026 · 20,765 estimated and 49,577 bare units, one unit per acquisition lot · computed with yuvarlak_yillar.py
:::

::: table digits
**Table 1. Last digit of the year, per cent**
|  | Met, bare year | Met, “ca.” | Cleveland, bare year | Cleveland, “c.” |
| Ending in 0 | 10.3 | 38.2 | 9.7 | 44.7 |
| Ending in 5 | 9.7 | 17.0 | 8.9 | 15.8 |
| Other eight digits, average | 10.0 | 5.6 | 10.2 | 4.9 |
| Whipple’s index | 100 | 276 | 93 | 303 |
| Units | 49,577 | 20,765 | 18,681 | 4,470 |
Open data of the Met and Cleveland, each acquisition lot counted as one unit. With an even spread each digit would hold 10%.
:::

Whipple’s index boils this gap down to a single number. At the Met the index for bare years is 100, so there is no heaping at all. For estimated years it climbs to 276. In Cleveland the same two numbers are 93 and 303. This puts the estimated dates of both museums in the UN’s “very rough data” class. With one simple assumption, the index also gives a share. By that measure roughly half of the estimated dates were rounded to a multiple of five. The share is 44% at the Met and 51% in Cleveland. (You can find every detail of the calculation in the Method section.)

There is actually a neat way to test this. At the Met some dates have “dated” in front of them, which means the year was not estimated but read straight off the object. For the 751 units of this kind, Whipple’s index comes out at 108, quite close to the 100 you would expect with no rounding at all. A unit here means the records that came in with the same gift or purchase and carry the same year, counted once. The confidence interval shows how much the result could move by chance alone. That interval also covers 100, so the small gap could come from chance. In short, when the year is written on the object, there is no clear heaping.

The neighbouring years make the gap even more concrete. At the Met, 524 records read “ca. 1600” while only 4 read “ca. 1601”. For “ca. 1800” and “ca. 1801” the ratio is 716 to 20. It is hardly likely that thirty six times as many works were made in 1800 as in 1801. These peaks are made by rounded estimates. In Cleveland, too, “c. 1700” appears in 237 records while “c. 1699” never appears, and “c. 1701” appears in just one.

::: table neighbours
**Table 2. Six round years at the Met and their neighbours, number of records**
| Year written with “ca.” | Year before | That year | Year after |
| 1600 | 5 | 524 | 4 |
| 1700 | 2 | 389 | 1 |
| 1750 | 28 | 632 | 14 |
| 1800 | 17 | 716 | 20 |
| 1850 | 42 | 724 | 23 |
| 1900 | 69 | 1,627 | 192 |
Open data of the Met, version of 30 November 2026. Only records whose date line reads exactly this were counted.
:::

## One book, 658 records

But not every peak comes from rounding. Sometimes a single collection makes its own peak. The busiest estimated year at the Met is 1888, with 2,110 records. Of these, 1,800 come from one gift, the card collection of Jefferson R. Burdick. One of these cards is the [Emma Abbott card](https://www.metmuseum.org/art/collection/search/411299) that the firm Allen & Ginter printed for its Virginia Brights cigarettes. The card belongs to the “Actors and Actresses” series and is a small photograph of 7 × 3.5 centimetres. The rest of the list is as you would expect. Nine of the ten busiest estimated years end in 0 or 5. From the busiest down, these nine years are 1900, 1850, 1800, 1910, 1930, 1925, 1890, 1920 and 1870.

In Cleveland something else stands out. There too, nine of the ten busiest estimated years end in 0 or 5. But each of the first four years comes largely from a single manuscript, because the museum recorded these books page by page.

- Of the 659 records reading **c. 1560**, 654 come from the [Tûtînâme](https://clevelandart.org/art/1962.279). This copy, illustrated for the Mughal emperor Akbar, holds the tales a parrot tells over 52 nights.
- All 658 records reading **c. 1405** come from the [book of hours](https://clevelandart.org/art/1964.40) of Charles the Noble, King of Navarre. The museum writes that the king may have acquired this prayer book on a journey to Paris in 1404 and 1405. The book’s main record reads c. 1404 and its pages read c. 1405.
- Of the 632 records reading **c. 1500**, 561 come from the [book of hours](https://clevelandart.org/art/1963.256) of Queen Isabella. It was made for the Spanish queen who backed the voyage of Columbus.
- Of the 330 records reading **c. 1375**, 329 come from the [Gotha Missal](https://clevelandart.org/art/1962.287), a service book made in Paris.

In the book of Charles the Noble, the year ending in 5 matches a journey. So not every year ending in 0 or 5 is a rough guess. But the pages of a single book can shift the result on their own. This is why records from the same acquisition lot that carry the same year were counted as one unit. This correction brings the share ending in 0 down from 50.8% to 44.7% in Cleveland, while at the Met it barely changes it (38.2% instead of 38.3%).

The correction turns out to help with bare years too. When the Met’s records are counted one by one, 13.3% of bare years end in 0. When each lot is counted once, the share drops to 10.3%, the expected level.

## Before the common era, the steps grow

For dates before the common era, the step of the rounding grows as well. At the Met, of the 1,388 estimated years before the common era, 81% are multiples of 10 and 28% are multiples of 100. For Greek and Roman art (554 units) these shares are 95% and 23%. For Egyptian art, 28 of 56 units, exactly half, are multiples of 100. In Cleveland too, of the 120 estimated years before the common era, 96% are multiples of 10 and 57.5% are multiples of 100. Without rounding these shares would be around 10% and 1%.

## The year of the nameless

Rounding does not show up equally in every work. The clearest gap is whether the maker is known or not. At the Met, 31% of estimated years end in 0 when the maker’s name is recorded. When no name is recorded, the share rises to 58%. In Cleveland the gap is even wider, 34% against 80%.

An objection comes to mind right away. Nameless works tend to be older, and older works have less certain dates anyway. But the data answers this objection too, because the gap holds in every century from the 15th to the 20th, in both museums.

::: table centuries
**Table 3. Share of estimated years ending in 0, per cent**
| Century | Met, maker recorded | Met, nameless | Cleveland, maker recorded | Cleveland, nameless |
| 15th | 42.7 | 77.7 | 52.5 | 78.2 |
| 16th | 30.2 | 78.0 | 35.2 | 80.7 |
| 17th | 35.0 | 81.6 | 37.8 | 85.2 |
| 18th | 33.2 | 65.3 | 42.7 | 82.5 |
| 19th | 34.3 | 50.0 | 32.2 | 80.1 |
| 20th | 25.8 | 41.1 | 29.4 | 71.2 |
Open data of the Met and Cleveland. Only years written with “ca.” were counted, one unit per acquisition lot.
:::

The table shows one more thing. At the Met, the share of years ending in 0 for nameless works falls clearly towards recent centuries. It is 82% in the 17th century and drops to 41% in the 20th. For works with a recorded maker, the share stays between 26% and 43% in every century. In Cleveland the share for nameless works is above 70% in every century.

Splitting the works by department hardly changes the result. Among departments with at least 50 units in both groups, the dates of nameless works are rounder in 9 of 10 departments at the Met and in all 3 in Cleveland. The one exception is the Met’s Drawings and Prints.

The gaps between departments are large too. At The Cloisters, which shows part of the Met’s medieval art, 85% of estimated years end in 0. The index there is 490, which means 98% of the years end in 0 or 5. The share ending in 0 is 82% in Medieval Art, 79% in Islamic Art and 72% in Arms and Armor. At the other end are Drawings and Prints (27%), Modern and Contemporary Art (27%), the Costume Institute (28%) and Photographs (31%). In Cleveland the roundest department is Indian and Southeast Asian Art at 88%, and the least round is Prints at 21%.

Works with a known maker are rounded too, just less. The more knowledge gathers around a name, the narrower the date seems to get. Vermeer is a good example. The painter dated only three of his pictures ([Essential Vermeer](https://www.essentialvermeer.com/references/dates.html)). The dates of the rest rest on the estimates of scholars. Even so, the five Vermeers at the Met are dated within narrow ranges. [Young Woman with a Water Pitcher](https://www.metmuseum.org/art/collection/search/437881) is recorded as “ca. 1662”, and the dates of the other four each span two or three years.

## Highlights are round too

Fame does not bring this precision. The Met marks some works as highlights, and the museum’s API documentation describes them as popular and important works ([Met API](https://metmuseum.github.io/)). Their estimated years come out even rounder. Of 271 units, 54.6% end in 0, against 38.1% for the rest of the collection. Whipple’s index is 351 against 275. Nameless works do not seem to explain the gap either, since the share of nameless works is 30% among highlights and 27% in the rest. This comparison does not take the age or the department of the works into account, though. So the result is best read with some caution.

## The range behind the label

The label shows one year, but behind it the museum’s database keeps a range. For every record the Met stores a start year and an end year that a machine can read ([Met API](https://metmuseum.github.io/)). In 51% of the records that give one year with “ca.”, this range runs from five years before the written year to five years after it. The most common range width is 10 years (24,890 records). Vermeer’s “ca. 1662” painting, for example, sits in the database as 1657 → 1667. The Getty guide also suggests a ten year range in searches for “ca.” dates of the last few centuries ([Getty](https://www.getty.edu/publications/categories-description-works-art/categories/object-architecture-group/4/)).

But the ranges are not always this tidy. The same “ca. 1700” label can hide very different ranges. A thangka from Central Tibet sits in the database between 1690 and 1710, a window of twenty years. A chocolate jar from Mexico sits between 1697 and 1700. The range of a French musette is 1700 → 1700, with no margin left at all. At the Met there are exactly 4,384 records whose label says “ca.” but whose start and end years are the same. In the database these records look as if their year were known for certain.

Some ranges are much wider. The Ahmedabad drawing shows as “ca. 1701” on its label, but in the database it sits at 1676 → 1726, a window of fifty years. Even a date tied to an event can be stored with a wide margin. Art history’s margin of error is written in exactly these ranges. On the label only two traces of it remain. One is the abbreviation “ca.”, the other is, more often than not, a round year.

## Reading the zero

A round year actually shows the uncertainty openly. When the cataloguer does not know the exact year, they say so with “ca.” and often leave the date on the nearest round number. The numbers in this essay show where round years gather most. They are old works, medieval works, arms and armour, Islamic art, and in every century the works whose maker is unknown.

The moment it shows ties the Ahmedabad drawing to 1701, and a wedding ties the Maratti portrait. Among the 389 Met records reading “ca. 1700” is [a thangka](https://www.metmuseum.org/art/collection/search/72419) of 143 × 100 centimetres showing the Buddha Amitabha. A [French musette](https://www.metmuseum.org/art/collection/search/503578), a small bagpipe made of leather, ivory, silk, wood, silver and iron, is among these records too, and so is a [Mexican chocolate jar](https://www.metmuseum.org/art/collection/search/4470) of tin glazed earthenware and iron. None of the three has a recorded maker. The thangka and the musette are even among the Met’s highlights. Still, the only number left for them is 1700.

So next time you see a date in a museum that starts with “ca.” and ends in zero, you can read it like a measurement. More often than not, that zero shows you where the knowledge about the work that has reached us today runs out.

## Method

**Data.** [Met Open Access CSV](https://github.com/metmuseum/openaccess), version of 30 November 2026, 503,480 records. [Cleveland Museum of Art Open Access CSV](https://github.com/ClevelandMuseumArt/openaccess), version of 4 December 2026, 68,832 records. Both are released under CC0, so they can be used without asking for permission. For the date, the field “Object Date” was used at the Met and “creation_date” in Cleveland. The Met’s start and end year fields (“Object Begin Date”, “Object End Date”) are defined in the museum’s [API documentation](https://metmuseum.github.io/). The materials, sizes and museum descriptions of the works were read from the museums’ own records in December 2026. For this the Collection API was used at the Met and the Open Access API in Cleveland.

**Selection.** Only records whose date is written as one single year were kept. A bare year (“1853”) was counted as exact, and a year written with “ca.”, “c.” or “circa” (“ca. 1850”) as estimated. Dates giving a range, centuries and other forms were left out. The window is the years 1000 → 1999, so that each last digit falls on the same number of years. Dates before the common era were counted separately. For this, all records giving one year before the common era with “ca.” were looked at, and the Met’s Greek and Roman and Egyptian departments were also looked at on their own.

**Unit of counting.** Some works are recorded piece by piece. In Cleveland the Tûtînâme, two books of hours and the Gotha Missal are recorded page by page. At the Met, 1,800 cards dated 1888 come from a single gift. So that one lot does not skew the result, records from the same acquisition lot that carry the same year were counted once. A lot here is the first two parts of the accession number, so 1962.279 for 1962.279.12. This leaves 20,765 estimated and 49,577 bare units at the Met, and 4,470 estimated and 18,681 bare units in Cleveland. Table 1, Table 3 and the shares and indices in the text were computed from the corrected counts. The label counts in the introduction, Table 2, the busiest estimated years and their lot counts were counted per record. So were the shares before the correction (50.8%, 38.3% and 13.3%), the overall shares for dates before the common era in both museums, and the ranges in the database.

**Measures.** Last digit shares and Whipple’s index as the UN defines it were used. In this essay years are counted in place of ages. So each P in the formula is the number of units carrying that year. The top holds the years ending in 0 or 5 and the bottom holds every year in the window 1000 → 1999. To compute the rounded share, the people who round were assumed to always pick a multiple of five, and the last digits of everyone else were assumed to be evenly spread. Then the part of the index above 100, divided by 400, gives the rounded share. For the Met the part of 276 above 100 is 176, and 176 divided by 400 is 0.44. 95% confidence intervals were computed with the Wilson method ([Wilson, 1927](https://doi.org/10.1080/01621459.1927.10502953)). For estimated years the index is 276 at the Met (interval 273 → 279) and 303 in Cleveland (295 → 310). For highlights it is 351 (322 → 376), and for the 751 units marked “dated” it is 108 (94 → 123).

**Name.** At the Met a work was counted as nameless when the field “Artist Display Name” was empty, and in Cleveland when the field “creators” was empty, or when either held only words such as “Unknown”, “Unidentified” or “Anonymous”. Workshop and manufacturer names were counted as names. Department shares are given for departments with at least 100 units. The comparison between named and nameless works uses those of these departments with at least 50 units in each of the two groups.

**Limits.** Some bare years may in fact be estimates too, which would make the gap between the two groups smaller. The findings show an association, but this essay does not test cause and effect. The highlights comparison does not take the age or the department of the works into account. The details of the works were read from the museums’ current records, so they may differ a little from the CSV versions. Museums update their records often, so the numbers may also move a little from version to version.

**Software.** Python 3 with the standard library only. The script is yuvarlak_yillar.py. It processes the two CSV files in under twenty seconds and produces the shares, indices and record counts in this essay. Claude, an AI assistant, helped with this work.

## Sources

**Data**

- The Metropolitan Museum of Art, [Open Access CSV](https://github.com/metmuseum/openaccess). CC0. Version: 30 November 2026, commit edaffe3.
- The Metropolitan Museum of Art, [Collection API documentation](https://metmuseum.github.io/).
- The Cleveland Museum of Art, [Open Access](https://github.com/ClevelandMuseumArt/openaccess). CC0. Version: 4 December 2026, commit 06d5081.
- The Cleveland Museum of Art, [Open Access API](https://openaccess-api.clevelandart.org/).

**Works**

- [Prince A’zam Shah Enters Ahmedabad](https://www.metmuseum.org/art/collection/search/76035), attributed to Chitarman II (Kalyan Das), ca. 1701. Met, 2022.194.
- Carlo Maratti, [Portrait of Francesca Gommi Maratti](https://clevelandart.org/art/2018.1), c. 1701. Cleveland, 2018.1.
- Johannes Vermeer, [Young Woman with a Water Pitcher](https://www.metmuseum.org/art/collection/search/437881), ca. 1662. Met, 89.15.21.
- [Amitabha, the Buddha of the Western Pure Land (Sukhavati)](https://www.metmuseum.org/art/collection/search/72419), thangka, Central Tibet, ca. 1700. Met, 2004.139.
- [Musette Baroque](https://www.metmuseum.org/art/collection/search/503578), France, ca. 1700. Met.
- [Chocolate Jar](https://www.metmuseum.org/art/collection/search/4470), Mexico, ca. 1700. Met, 11.87.7.
- Allen & Ginter, [Card 415, Emma Abbott](https://www.metmuseum.org/art/collection/search/411299), Actors and Actresses series, ca. 1888. Met, Jefferson R. Burdick collection.
- [Tûtînâme (Tales of a Parrot)](https://clevelandart.org/art/1962.279), c. 1560. Cleveland, 1962.279.
- [Hours of Charles the Noble, King of Navarre](https://clevelandart.org/art/1964.40), c. 1404. Cleveland, 1964.40.
- [Hours of Queen Isabella the Catholic, Queen of Spain](https://clevelandart.org/art/1963.256), c. 1500. Cleveland, 1963.256.
- [The Gotha Missal](https://clevelandart.org/art/1962.287), c. 1375. Cleveland, 1962.287.

**Method and context**

- United Nations, [Demographic Yearbook, notes to Table 1c: Whipple’s Index](https://unstats.un.org/unsd/demographic/products/dyb/DYBcensus/V1_Notes1c.pdf).
- A’Hearn, B., Baten, J. and Crayen, D. (2009). Quantifying Quantitative Literacy: Age Heaping and the History of Human Capital. *The Journal of Economic History*, 69(3), 783 → 808. [doi:10.1017/S0022050709001120](https://doi.org/10.1017/S0022050709001120)
- Allen, E. J., Dechow, P. M., Pope, D. G. and Wu, G. (2017). Reference-Dependent Preferences: Evidence from Marathon Runners. *Management Science*, 63(6), 1657 → 1672. [doi:10.1287/mnsc.2015.2417](https://doi.org/10.1287/mnsc.2015.2417)
- Wilson, E. B. (1927). Probable Inference, the Law of Succession, and Statistical Inference. *Journal of the American Statistical Association*, 22(158), 209 → 212. [doi:10.1080/01621459.1927.10502953](https://doi.org/10.1080/01621459.1927.10502953)
- Getty Research Institute, [Categories for the Description of Works of Art (CDWA), 4. Creation](https://www.getty.edu/publications/categories-description-works-art/categories/object-architecture-group/4/).
- Essential Vermeer, [Dating Vermeer’s Paintings](https://www.essentialvermeer.com/references/dates.html).
- Wikipedia, [Gujarat Subah](https://en.wikipedia.org/wiki/Gujarat_Subah).

**Software**

- Python 3 standard library. Script: yuvarlak_yillar.py.
