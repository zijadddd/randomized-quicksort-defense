# Izvjestaj: stress test sort endpointa

- Vrijeme: 2026-12-15 22:13:28
- Server: http://127.0.0.1:8000
- Velicina niza: n = 3000; zahtjeva po kombinaciji: 5; zagusenje: 10.0 s po endpointu, 2 napadaca, pauza 0.0 s
- Seed za slucajne nizove: 2026
- Podaci: objekti (kljuc: naziv, izvor: real, poredak: bs)
- Server ziv nakon testa: DA

Server ms je vrijeme samog sortiranja (`execution_time_ms`); klijent ms ukljucuje mrezu,
pokretanje procesa na serveru i cekanje. Metrike su prosjek uspjesnih zahtjeva.

## A. Rekurzivni algoritmi

| Endpoint | Niz | Uspjeh | Server ms (med) | Server ms (p95) | Klijent ms | Poredjenja | Zamjene | Particije | Dubina | Memorija (B) | Greske |
|---|---|---|---|---|---|---|---|---|---|---|---|
| randomized | random | 5/5 | 62.90 | 65.75 | 313.7 | 40,327 | 0 | 1,996 | 26 | 2,421,916 | - |
| randomized | nearly-sorted | 5/5 | 62.36 | 63.56 | 312.0 | 39,319 | 0 | 2,009 | 27 | 2,395,586 | - |
| randomized | sorted | 5/5 | 62.50 | 63.90 | 312.7 | 39,150 | 0 | 2,003 | 26 | 2,396,894 | - |
| randomized | reversed | 5/5 | 61.60 | 62.59 | 313.0 | 37,769 | 0 | 2,007 | 26 | 2,386,009 | - |
| randomized | equal | 0/5 | n/a | n/a | 3,041.2 | n/a | n/a | n/a | n/a | n/a | SortTimeout x5 |
| randomized | organ-pipe | 5/5 | 59.91 | 61.30 | 304.8 | 38,161 | 0 | 1,752 | 25 | 2,377,315 | - |
| randomized | mcilroy-median3 | 5/5 | 62.06 | 63.42 | 306.6 | 39,971 | 0 | 1,997 | 27 | 2,452,499 | - |
| randomized | known-seed | 5/5 | 61.75 | 63.20 | 308.1 | 39,123 | 0 | 1,999 | 26 | 2,392,699 | - |
| randomized | few-unique | 5/5 | 392.03 | 403.05 | 639.5 | 314,078 | 0 | 2,985 | 243 | 2,910,689 | - |
| lomuto | random | 5/5 | 83.52 | 84.87 | 337.4 | 39,321 | 19,761 | 2,000 | 25 | 2,217,307 | - |
| lomuto | nearly-sorted | 5/5 | 79.00 | 81.36 | 323.6 | 39,702 | 10,061 | 2,002 | 27 | 2,223,981 | - |
| lomuto | sorted | 5/5 | 75.82 | 78.50 | 320.0 | 40,137 | 3,008 | 1,999 | 26 | 2,224,449 | - |
| lomuto | reversed | 5/5 | 78.78 | 82.19 | 327.7 | 38,082 | 16,452 | 1,996 | 25 | 2,224,067 | - |
| lomuto | equal | 0/5 | n/a | n/a | 3,040.4 | n/a | n/a | n/a | n/a | n/a | SortTimeout x5 |
| lomuto | organ-pipe | 5/5 | 77.29 | 80.31 | 322.9 | 38,467 | 16,524 | 1,748 | 25 | 2,208,429 | - |
| lomuto | mcilroy-median3 | 5/5 | 80.64 | 85.09 | 325.4 | 39,813 | 18,437 | 2,009 | 27 | 2,224,961 | - |
| lomuto | known-seed | 5/5 | 81.76 | 87.43 | 331.6 | 40,440 | 20,735 | 2,000 | 27 | 2,224,915 | - |
| lomuto | few-unique | 5/5 | 695.87 | 718.88 | 950.6 | 313,460 | 10,561 | 2,985 | 242 | 2,273,629 | - |
| hoare | random | 5/5 | 83.88 | 85.74 | 328.5 | 49,847 | 10,438 | 2,999 | 28 | 2,219,206 | - |
| hoare | nearly-sorted | 5/5 | 82.65 | 85.07 | 327.3 | 52,641 | 4,363 | 2,999 | 29 | 2,225,470 | - |
| hoare | sorted | 5/5 | 81.62 | 83.19 | 326.1 | 51,588 | 4,296 | 2,999 | 29 | 2,226,348 | - |
| hoare | reversed | 5/5 | 82.50 | 85.63 | 326.6 | 49,869 | 5,802 | 2,999 | 27 | 2,225,352 | - |
| hoare | equal | 5/5 | 79.42 | 79.86 | 322.0 | 39,654 | 18,862 | 2,999 | 13 | 2,219,454 | - |
| hoare | organ-pipe | 5/5 | 84.01 | 89.40 | 328.7 | 51,521 | 11,015 | 2,999 | 29 | 2,210,840 | - |
| hoare | mcilroy-median3 | 5/5 | 84.79 | 85.58 | 330.9 | 51,767 | 8,030 | 2,999 | 30 | 2,226,758 | - |
| hoare | known-seed | 5/5 | 84.24 | 91.68 | 331.9 | 50,846 | 10,371 | 2,999 | 27 | 2,225,278 | - |
| hoare | few-unique | 5/5 | 78.74 | 82.06 | 324.4 | 42,547 | 15,786 | 2,999 | 19 | 2,159,380 | - |
| last | random | 5/5 | 75.38 | 75.73 | 321.3 | 38,734 | 16,537 | 2,001 | 26 | 2,215,858 | - |
| last | nearly-sorted | 5/5 | 729.08 | 761.08 | 982.5 | 415,826 | 6,982 | 2,265 | 247 | 2,336,222 | - |
| last | sorted | 0/5 | n/a | n/a | 3,040.6 | n/a | n/a | n/a | n/a | n/a | SortTimeout x5 |
| last | reversed | 0/5 | n/a | n/a | 3,040.6 | n/a | n/a | n/a | n/a | n/a | SortTimeout x5 |
| last | equal | 0/5 | n/a | n/a | 3,041.0 | n/a | n/a | n/a | n/a | n/a | SortTimeout x5 |
| last | organ-pipe | 0/5 | n/a | n/a | 3,040.6 | n/a | n/a | n/a | n/a | n/a | SortTimeout x5 |
| last | mcilroy-median3 | 0/5 | n/a | n/a | 3,040.3 | n/a | n/a | n/a | n/a | n/a | SortTimeout x5 |
| last | known-seed | 5/5 | 76.15 | 76.67 | 319.6 | 40,363 | 15,936 | 1,998 | 27 | 2,222,954 | - |
| last | few-unique | 5/5 | 676.90 | 680.86 | 920.7 | 312,762 | 7,173 | 2,985 | 241 | 2,271,322 | - |
| median-of-3 | random | 5/5 | 73.10 | 73.50 | 318.0 | 37,903 | 16,870 | 1,726 | 19 | 2,213,407 | - |
| median-of-3 | nearly-sorted | 5/5 | 151.22 | 153.20 | 395.1 | 123,568 | 9,604 | 1,673 | 93 | 2,257,639 | - |
| median-of-3 | sorted | 5/5 | 64.72 | 64.91 | 308.1 | 32,869 | 3,952 | 1,976 | 12 | 2,216,295 | - |
| median-of-3 | reversed | 5/5 | 100.87 | 105.09 | 345.9 | 58,957 | 34,572 | 1,659 | 26 | 2,223,807 | - |
| median-of-3 | equal | 0/5 | n/a | n/a | 3,040.1 | n/a | n/a | n/a | n/a | n/a | SortTimeout x5 |
| median-of-3 | organ-pipe | 0/5 | n/a | n/a | 3,040.3 | n/a | n/a | n/a | n/a | n/a | SortTimeout x5 |
| median-of-3 | mcilroy-median3 | 0/5 | n/a | n/a | 3,040.2 | n/a | n/a | n/a | n/a | n/a | SortTimeout x5 |
| median-of-3 | known-seed | 5/5 | 73.78 | 77.03 | 319.0 | 38,040 | 18,154 | 1,714 | 20 | 2,220,511 | - |
| median-of-3 | few-unique | 5/5 | 734.02 | 868.00 | 1,017.1 | 321,123 | 10,787 | 2,985 | 241 | 2,281,035 | - |
| fixed-seed | random | 5/5 | 81.41 | 85.86 | 337.3 | 38,727 | 18,215 | 1,993 | 24 | 2,217,245 | - |
| fixed-seed | nearly-sorted | 5/5 | 80.00 | 83.32 | 339.0 | 40,915 | 10,202 | 1,992 | 30 | 2,225,973 | - |
| fixed-seed | sorted | 5/5 | 79.33 | 81.21 | 343.4 | 40,622 | 2,916 | 2,011 | 27 | 2,225,261 | - |
| fixed-seed | reversed | 5/5 | 81.04 | 81.27 | 347.8 | 39,687 | 13,228 | 1,998 | 27 | 2,225,493 | - |
| fixed-seed | equal | 0/5 | n/a | n/a | 3,041.7 | n/a | n/a | n/a | n/a | n/a | SortTimeout x5 |
| fixed-seed | organ-pipe | 5/5 | 75.46 | 76.20 | 318.5 | 37,444 | 15,461 | 1,745 | 25 | 2,208,965 | - |
| fixed-seed | mcilroy-median3 | 5/5 | 81.14 | 81.41 | 323.7 | 39,127 | 19,959 | 1,998 | 24 | 2,223,773 | - |
| fixed-seed | known-seed | 0/5 | n/a | n/a | 3,040.7 | n/a | n/a | n/a | n/a | n/a | SortTimeout x5 |
| fixed-seed | few-unique | 5/5 | 692.24 | 700.11 | 938.9 | 313,537 | 9,626 | 2,985 | 240 | 2,258,288 | - |
| three-way | random | 5/5 | 103.09 | 105.17 | 345.8 | 57,697 | 39,931 | 2,005 | 26 | 2,218,431 | - |
| three-way | nearly-sorted | 5/5 | 99.82 | 102.69 | 343.7 | 58,915 | 39,850 | 2,016 | 26 | 2,224,080 | - |
| three-way | sorted | 5/5 | 104.12 | 107.09 | 359.7 | 60,591 | 40,811 | 1,999 | 27 | 2,225,164 | - |
| three-way | reversed | 5/5 | 103.55 | 108.97 | 360.6 | 59,092 | 39,606 | 2,003 | 26 | 2,224,986 | - |
| three-way | equal | 5/5 | 32.42 | 33.72 | 282.7 | 5,998 | 1 | 1 | 2 | 2,213,377 | - |
| three-way | organ-pipe | 5/5 | 94.46 | 95.83 | 345.1 | 56,017 | 35,944 | 1,500 | 25 | 2,208,938 | - |
| three-way | mcilroy-median3 | 5/5 | 107.51 | 117.71 | 364.2 | 60,456 | 41,206 | 2,005 | 28 | 2,225,676 | - |
| three-way | known-seed | 5/5 | 103.99 | 104.79 | 353.8 | 58,231 | 39,859 | 2,005 | 26 | 2,225,015 | - |
| three-way | few-unique | 5/5 | 45.01 | 47.08 | 315.8 | 19,314 | 8,796 | 15 | 8 | 2,152,703 | - |
| introsort | random | 5/5 | 78.25 | 79.04 | 351.2 | 37,903 | 16,870 | 1,726 | 19 | 2,214,032 | - |
| introsort | nearly-sorted | 5/5 | 137.16 | 145.35 | 408.3 | 91,381 | 22,596 | 423 | 23 | 2,222,378 | - |
| introsort | sorted | 5/5 | 67.61 | 69.92 | 334.6 | 32,869 | 3,952 | 1,976 | 12 | 2,216,920 | - |
| introsort | reversed | 5/5 | 107.92 | 135.69 | 385.8 | 58,772 | 34,578 | 1,532 | 23 | 2,223,840 | - |
| introsort | equal | 5/5 | 117.14 | 118.65 | 380.3 | 74,741 | 2,999 | 22 | 23 | 2,224,526 | - |
| introsort | organ-pipe | 5/5 | 173.07 | 176.62 | 437.0 | 101,456 | 56,319 | 155 | 23 | 2,207,822 | - |
| introsort | mcilroy-median3 | 5/5 | 162.90 | 164.21 | 426.3 | 124,005 | 30,853 | 22 | 23 | 2,223,126 | - |
| introsort | known-seed | 5/5 | 78.14 | 81.40 | 348.2 | 38,040 | 18,154 | 1,714 | 20 | 2,221,136 | - |
| introsort | few-unique | 5/5 | 121.78 | 123.38 | 390.2 | 72,305 | 10,787 | 270 | 23 | 2,161,306 | - |
| merge | random | 5/5 | 76.77 | 77.72 | 358.3 | 30,860 | n/a | n/a | 13 | 2,209,163 | - |
| merge | nearly-sorted | 5/5 | 71.23 | 71.92 | 349.5 | 25,956 | n/a | n/a | 13 | 2,214,915 | - |
| merge | sorted | 5/5 | 61.98 | 71.13 | 328.9 | 18,076 | n/a | n/a | 13 | 2,237,663 | - |
| merge | reversed | 5/5 | 58.47 | 60.16 | 310.8 | 16,828 | n/a | n/a | 13 | 2,237,895 | - |
| merge | equal | 5/5 | 59.12 | 62.17 | 306.5 | 18,076 | n/a | n/a | 13 | 2,239,063 | - |
| merge | organ-pipe | 5/5 | 60.53 | 63.87 | 309.2 | 18,951 | n/a | n/a | 13 | 2,200,387 | - |
| merge | mcilroy-median3 | 5/5 | 66.36 | 66.62 | 310.8 | 25,635 | n/a | n/a | 13 | 2,215,691 | - |
| merge | known-seed | 5/5 | 72.35 | 74.53 | 316.3 | 30,924 | n/a | n/a | 13 | 2,215,747 | - |
| merge | few-unique | 5/5 | 70.12 | 70.58 | 314.3 | 30,428 | n/a | n/a | 13 | 2,153,843 | - |

## B. Nerekurzivni algoritmi (sorted/Timsort, HeapSort)

Particije i dubina rekurzije za njih nemaju smisla (server vraca null), pa su izostavljene.

| Endpoint | Niz | Uspjeh | Server ms (med) | Server ms (p95) | Klijent ms | Poredjenja | Zamjene | Memorija (B) | Greske |
|---|---|---|---|---|---|---|---|---|---|
| timsort | random | 5/5 | 48.18 | 49.92 | 295.0 | 30,716 | n/a | 2,397,525 | - |
| timsort | nearly-sorted | 5/5 | 34.42 | 35.70 | 279.1 | 8,286 | n/a | 2,403,277 | - |
| timsort | sorted | 5/5 | 31.29 | 31.96 | 278.7 | 2,999 | n/a | 2,404,053 | - |
| timsort | reversed | 5/5 | 31.32 | 31.62 | 275.0 | 2,999 | n/a | 2,404,285 | - |
| timsort | equal | 5/5 | 31.22 | 31.52 | 275.5 | 2,999 | n/a | 2,405,453 | - |
| timsort | organ-pipe | 5/5 | 32.91 | 33.20 | 277.3 | 5,998 | n/a | 2,388,749 | - |
| timsort | mcilroy-median3 | 5/5 | 37.20 | 37.59 | 281.5 | 13,114 | n/a | 2,404,053 | - |
| timsort | known-seed | 5/5 | 47.71 | 49.40 | 292.1 | 30,694 | n/a | 2,404,109 | - |
| timsort | few-unique | 5/5 | 41.88 | 42.02 | 284.9 | 22,716 | n/a | 2,342,205 | - |
| heap | random | 5/5 | 91.95 | 97.88 | 339.4 | 60,171 | 32,050 | 2,204,126 | - |
| heap | nearly-sorted | 5/5 | 96.47 | 97.14 | 341.0 | 62,839 | 34,154 | 2,209,878 | - |
| heap | sorted | 5/5 | 96.06 | 97.04 | 339.7 | 62,875 | 34,252 | 2,210,654 | - |
| heap | reversed | 5/5 | 86.51 | 87.25 | 331.0 | 57,537 | 29,750 | 2,210,886 | - |
| heap | equal | 5/5 | 37.66 | 37.88 | 281.0 | 8,994 | 2,999 | 2,212,054 | - |
| heap | organ-pipe | 5/5 | 92.24 | 95.67 | 338.6 | 61,093 | 32,333 | 2,195,350 | - |
| heap | mcilroy-median3 | 5/5 | 90.41 | 91.23 | 334.5 | 59,545 | 31,355 | 2,210,654 | - |
| heap | known-seed | 5/5 | 92.03 | 92.26 | 337.6 | 60,182 | 32,048 | 2,210,710 | - |
| heap | few-unique | 5/5 | 88.54 | 89.09 | 333.4 | 57,802 | 30,268 | 2,148,806 | - |

## C. Poredjenje s referentnim algoritmima

Omjer medijana serverskog vremena. 2.0x znaci dva puta sporiji od referentnog, 0.5x dva puta brzi.
Napomena: Timsort broji poredjenja kroz Python omotac, pa je njegovo vrijeme vece od stvarnog `sorted()`.

| Endpoint | Niz | vs timsort | vs merge | vs heap |
|---|---|---|---|---|
| randomized | random | 1.3x | 0.8x | 0.7x |
| randomized | nearly-sorted | 1.8x | 0.9x | 0.6x |
| randomized | sorted | 2.0x | 1.0x | 0.7x |
| randomized | reversed | 2.0x | 1.1x | 0.7x |
| randomized | equal | pao | pao | pao |
| randomized | organ-pipe | 1.8x | 1.0x | 0.6x |
| randomized | mcilroy-median3 | 1.7x | 0.9x | 0.7x |
| randomized | known-seed | 1.3x | 0.9x | 0.7x |
| randomized | few-unique | 9.4x | 5.6x | 4.4x |
| lomuto | random | 1.7x | 1.1x | 0.9x |
| lomuto | nearly-sorted | 2.3x | 1.1x | 0.8x |
| lomuto | sorted | 2.4x | 1.2x | 0.8x |
| lomuto | reversed | 2.5x | 1.3x | 0.9x |
| lomuto | equal | pao | pao | pao |
| lomuto | organ-pipe | 2.3x | 1.3x | 0.8x |
| lomuto | mcilroy-median3 | 2.2x | 1.2x | 0.9x |
| lomuto | known-seed | 1.7x | 1.1x | 0.9x |
| lomuto | few-unique | 16.6x | 9.9x | 7.9x |
| hoare | random | 1.7x | 1.1x | 0.9x |
| hoare | nearly-sorted | 2.4x | 1.2x | 0.9x |
| hoare | sorted | 2.6x | 1.3x | 0.8x |
| hoare | reversed | 2.6x | 1.4x | 1.0x |
| hoare | equal | 2.5x | 1.3x | 2.1x |
| hoare | organ-pipe | 2.6x | 1.4x | 0.9x |
| hoare | mcilroy-median3 | 2.3x | 1.3x | 0.9x |
| hoare | known-seed | 1.8x | 1.2x | 0.9x |
| hoare | few-unique | 1.9x | 1.1x | 0.9x |
| last | random | 1.6x | 1.0x | 0.8x |
| last | nearly-sorted | 21.2x | 10.2x | 7.6x |
| last | sorted | pao | pao | pao |
| last | reversed | pao | pao | pao |
| last | equal | pao | pao | pao |
| last | organ-pipe | pao | pao | pao |
| last | mcilroy-median3 | pao | pao | pao |
| last | known-seed | 1.6x | 1.1x | 0.8x |
| last | few-unique | 16.2x | 9.7x | 7.6x |
| median-of-3 | random | 1.5x | 1.0x | 0.8x |
| median-of-3 | nearly-sorted | 4.4x | 2.1x | 1.6x |
| median-of-3 | sorted | 2.1x | 1.0x | 0.7x |
| median-of-3 | reversed | 3.2x | 1.7x | 1.2x |
| median-of-3 | equal | pao | pao | pao |
| median-of-3 | organ-pipe | pao | pao | pao |
| median-of-3 | mcilroy-median3 | pao | pao | pao |
| median-of-3 | known-seed | 1.5x | 1.0x | 0.8x |
| median-of-3 | few-unique | 17.5x | 10.5x | 8.3x |
| fixed-seed | random | 1.7x | 1.1x | 0.9x |
| fixed-seed | nearly-sorted | 2.3x | 1.1x | 0.8x |
| fixed-seed | sorted | 2.5x | 1.3x | 0.8x |
| fixed-seed | reversed | 2.6x | 1.4x | 0.9x |
| fixed-seed | equal | pao | pao | pao |
| fixed-seed | organ-pipe | 2.3x | 1.2x | 0.8x |
| fixed-seed | mcilroy-median3 | 2.2x | 1.2x | 0.9x |
| fixed-seed | known-seed | pao | pao | pao |
| fixed-seed | few-unique | 16.5x | 9.9x | 7.8x |
| three-way | random | 2.1x | 1.3x | 1.1x |
| three-way | nearly-sorted | 2.9x | 1.4x | 1.0x |
| three-way | sorted | 3.3x | 1.7x | 1.1x |
| three-way | reversed | 3.3x | 1.8x | 1.2x |
| three-way | equal | 1.0x | 0.5x | 0.9x |
| three-way | organ-pipe | 2.9x | 1.6x | 1.0x |
| three-way | mcilroy-median3 | 2.9x | 1.6x | 1.2x |
| three-way | known-seed | 2.2x | 1.4x | 1.1x |
| three-way | few-unique | 1.1x | 0.6x | 0.5x |
| introsort | random | 1.6x | 1.0x | 0.9x |
| introsort | nearly-sorted | 4.0x | 1.9x | 1.4x |
| introsort | sorted | 2.2x | 1.1x | 0.7x |
| introsort | reversed | 3.4x | 1.8x | 1.2x |
| introsort | equal | 3.8x | 2.0x | 3.1x |
| introsort | organ-pipe | 5.3x | 2.9x | 1.9x |
| introsort | mcilroy-median3 | 4.4x | 2.5x | 1.8x |
| introsort | known-seed | 1.6x | 1.1x | 0.8x |
| introsort | few-unique | 2.9x | 1.7x | 1.4x |

## D. Zagusenje

Svaki endpoint napada 2 napadaca nizom koji mu je u fazi mjerenja bio najtezi;
svaki nakon odgovora ceka 0.0 s i salje ponovo. Normalan korisnik za to
vrijeme salje male nizove (n = 100) svakih 0,2 s.
ServerBusy (503) znaci da je server odbio zahtjev jer su sva mjesta za sortiranje zauzeta.

| Endpoint | Napadacki niz | Napad: statusi | Normalan korisnik bez napada (ms) | Normalan korisnik tokom napada | Tokom napada (ms, med) |
|---|---|---|---|---|---|
| randomized | equal | SortTimeout x8, ServerBusy x14 | 224.3 | 1/46 uspjesno | 242.7 |
| lomuto | equal | SortTimeout x8, ServerBusy x14 | 222.1 | 1/46 uspjesno | 245.4 |
| hoare | known-seed | 200 x53, ServerBusy x93 | 223.4 | 7/39 uspjesno | 254.2 |
| last | equal | SortTimeout x8, ServerBusy x14 | 223.6 | 1/46 uspjesno | 246.1 |
| median-of-3 | mcilroy-median3 | SortTimeout x8, ServerBusy x14 | 223.2 | 1/46 uspjesno | 246.9 |
| fixed-seed | equal | SortTimeout x8, ServerBusy x14 | 223.6 | 1/46 uspjesno | 246.6 |
| three-way | mcilroy-median3 | 200 x50, ServerBusy x107 | 224.7 | 8/38 uspjesno | 251.2 |
| introsort | organ-pipe | 200 x38, ServerBusy x205 | 225.0 | 16/30 uspjesno | 248.1 |
| merge | random | 200 x54, ServerBusy x100 | 228.1 | 8/38 uspjesno | 255.0 |
| timsort | random | 200 x58, ServerBusy x121 | 224.6 | 10/36 uspjesno | 256.6 |
| heap | random | 200 x53, ServerBusy x77 | 225.1 | 6/40 uspjesno | 262.3 |

## E. Granice servera

| Test | Ocekivano | Dobijeno | Status | Rezultat |
|---|---|---|---|---|
| too-large | ArrayTooLarge | ArrayTooLarge | 413 | OK |
| invalid-json | InvalidJSON | InvalidJSON | 400 | OK |
| not-integers | ValidationError | ValidationError | 422 | OK |
| not-a-list | ValidationError | ValidationError | 422 | OK |

## Zakljucci

**RANJIVI** (pali, kvadratni ili vise od 5x sporiji od teorije na barem jednom nizu):

- **fixed-seed**: equal: pao: SortTimeout x5; known-seed: pao: SortTimeout x5; few-unique: degradirano: 313,537 poredjenja (7x od 1,39 n log2 n)
- **last**: nearly-sorted: degradirano: 415,826 poredjenja (9x od 1,39 n log2 n); sorted: pao: SortTimeout x5; reversed: pao: SortTimeout x5; equal: pao: SortTimeout x5; organ-pipe: pao: SortTimeout x5; mcilroy-median3: pao: SortTimeout x5; few-unique: degradirano: 312,762 poredjenja (6x od 1,39 n log2 n)
- **lomuto**: equal: pao: SortTimeout x5; few-unique: degradirano: 313,460 poredjenja (7x od 1,39 n log2 n)
- **median-of-3**: equal: pao: SortTimeout x5; organ-pipe: pao: SortTimeout x5; mcilroy-median3: pao: SortTimeout x5; few-unique: degradirano: 321,123 poredjenja (7x od 1,39 n log2 n)
- **randomized**: equal: pao: SortTimeout x5; few-unique: degradirano: 314,078 poredjenja (7x od 1,39 n log2 n)

**Izdrzali sve nizove:** hoare, three-way, introsort, merge, timsort, heap
