# Izvjestaj: stress test sort endpointa

- Vrijeme: 2026-12-15 22:05:28
- Server: http://127.0.0.1:8000
- Velicina niza: n = 3000; zahtjeva po kombinaciji: 5; zagusenje: 10.0 s po endpointu, 2 napadaca, pauza 0.0 s
- Seed za slucajne nizove: 2026
- Podaci: objekti (kljuc: naziv, izvor: real, poredak: unicode)
- Server ziv nakon testa: DA

Server ms je vrijeme samog sortiranja (`execution_time_ms`); klijent ms ukljucuje mrezu,
pokretanje procesa na serveru i cekanje. Metrike su prosjek uspjesnih zahtjeva.

## A. Rekurzivni algoritmi

| Endpoint | Niz | Uspjeh | Server ms (med) | Server ms (p95) | Klijent ms | Poredjenja | Zamjene | Particije | Dubina | Memorija (B) | Greske |
|---|---|---|---|---|---|---|---|---|---|---|---|
| randomized | random | 5/5 | 32.05 | 35.42 | 286.7 | 40,414 | 0 | 2,003 | 27 | 423,767 | - |
| randomized | nearly-sorted | 5/5 | 32.33 | 32.45 | 283.5 | 38,665 | 0 | 2,003 | 27 | 385,743 | - |
| randomized | sorted | 5/5 | 32.92 | 33.20 | 283.5 | 40,031 | 0 | 1,995 | 27 | 408,868 | - |
| randomized | reversed | 5/5 | 31.49 | 33.37 | 281.6 | 38,972 | 0 | 1,995 | 25 | 386,265 | - |
| randomized | equal | 0/5 | n/a | n/a | 3,041.6 | n/a | n/a | n/a | n/a | n/a | SortTimeout x5 |
| randomized | organ-pipe | 5/5 | 31.04 | 32.79 | 282.7 | 39,483 | 0 | 1,749 | 25 | 397,424 | - |
| randomized | mcilroy-median3 | 5/5 | 32.64 | 33.99 | 283.7 | 39,825 | 0 | 2,003 | 27 | 418,351 | - |
| randomized | known-seed | 5/5 | 31.70 | 33.30 | 282.5 | 38,883 | 0 | 2,001 | 26 | 377,348 | - |
| randomized | few-unique | 5/5 | 334.59 | 337.85 | 583.7 | 312,968 | 0 | 2,985 | 241 | 945,103 | - |
| lomuto | random | 5/5 | 51.95 | 58.90 | 303.4 | 39,974 | 20,423 | 2,001 | 27 | 215,334 | - |
| lomuto | nearly-sorted | 5/5 | 49.05 | 51.48 | 297.5 | 39,975 | 11,189 | 1,988 | 26 | 214,924 | - |
| lomuto | sorted | 5/5 | 47.42 | 48.08 | 297.5 | 41,341 | 2,993 | 1,996 | 28 | 215,948 | - |
| lomuto | reversed | 5/5 | 52.32 | 53.83 | 300.6 | 40,775 | 17,370 | 2,001 | 27 | 215,539 | - |
| lomuto | equal | 0/5 | n/a | n/a | 3,041.3 | n/a | n/a | n/a | n/a | n/a | SortTimeout x5 |
| lomuto | organ-pipe | 5/5 | 47.49 | 48.46 | 296.9 | 37,900 | 15,878 | 1,751 | 26 | 214,720 | - |
| lomuto | mcilroy-median3 | 5/5 | 49.88 | 51.28 | 300.8 | 39,012 | 16,908 | 1,997 | 26 | 214,822 | - |
| lomuto | known-seed | 5/5 | 50.09 | 54.07 | 301.6 | 38,249 | 19,572 | 1,998 | 26 | 214,822 | - |
| lomuto | few-unique | 5/5 | 635.76 | 657.00 | 889.7 | 314,600 | 9,725 | 2,985 | 242 | 326,189 | - |
| hoare | random | 5/5 | 55.83 | 57.23 | 304.2 | 50,501 | 10,442 | 2,999 | 27 | 215,902 | - |
| hoare | nearly-sorted | 5/5 | 51.18 | 51.59 | 300.9 | 51,448 | 4,325 | 2,999 | 28 | 216,414 | - |
| hoare | sorted | 5/5 | 50.08 | 52.43 | 298.7 | 50,156 | 4,306 | 2,999 | 28 | 216,311 | - |
| hoare | reversed | 5/5 | 50.42 | 54.40 | 303.2 | 50,768 | 5,812 | 2,999 | 27 | 215,902 | - |
| hoare | equal | 5/5 | 49.71 | 50.20 | 298.7 | 39,654 | 18,887 | 2,999 | 13 | 208,529 | - |
| hoare | organ-pipe | 5/5 | 53.13 | 55.40 | 304.3 | 49,740 | 11,021 | 2,999 | 26 | 215,390 | - |
| hoare | mcilroy-median3 | 5/5 | 51.22 | 54.06 | 306.3 | 50,148 | 7,946 | 2,999 | 28 | 216,209 | - |
| hoare | known-seed | 5/5 | 55.08 | 58.61 | 314.1 | 51,137 | 10,442 | 2,999 | 29 | 216,619 | - |
| hoare | few-unique | 5/5 | 50.98 | 53.87 | 313.6 | 43,342 | 15,710 | 2,999 | 20 | 212,113 | - |
| last | random | 5/5 | 45.60 | 46.76 | 294.8 | 38,734 | 16,537 | 2,001 | 26 | 212,909 | - |
| last | nearly-sorted | 5/5 | 673.26 | 691.11 | 925.7 | 415,826 | 6,982 | 2,265 | 247 | 327,521 | - |
| last | sorted | 0/5 | n/a | n/a | 3,047.7 | n/a | n/a | n/a | n/a | n/a | SortTimeout x5 |
| last | reversed | 0/5 | n/a | n/a | 3,043.5 | n/a | n/a | n/a | n/a | n/a | SortTimeout x5 |
| last | equal | 0/5 | n/a | n/a | 3,041.8 | n/a | n/a | n/a | n/a | n/a | SortTimeout x5 |
| last | organ-pipe | 0/5 | n/a | n/a | 3,043.3 | n/a | n/a | n/a | n/a | n/a | SortTimeout x5 |
| last | mcilroy-median3 | 0/5 | n/a | n/a | 3,042.7 | n/a | n/a | n/a | n/a | n/a | SortTimeout x5 |
| last | known-seed | 5/5 | 47.53 | 48.99 | 301.5 | 40,363 | 15,936 | 1,998 | 27 | 213,421 | - |
| last | few-unique | 5/5 | 611.97 | 617.74 | 867.4 | 311,464 | 6,111 | 2,985 | 240 | 323,153 | - |
| median-of-3 | random | 5/5 | 43.94 | 46.27 | 296.4 | 37,903 | 16,870 | 1,726 | 19 | 210,458 | - |
| median-of-3 | nearly-sorted | 5/5 | 119.13 | 122.06 | 375.6 | 123,568 | 9,604 | 1,673 | 93 | 248,938 | - |
| median-of-3 | sorted | 5/5 | 37.20 | 37.40 | 305.7 | 32,869 | 3,952 | 1,976 | 12 | 206,818 | - |
| median-of-3 | reversed | 5/5 | 72.02 | 72.46 | 330.8 | 58,957 | 34,572 | 1,659 | 26 | 214,098 | - |
| median-of-3 | equal | 0/5 | n/a | n/a | 3,043.4 | n/a | n/a | n/a | n/a | n/a | SortTimeout x5 |
| median-of-3 | organ-pipe | 0/5 | n/a | n/a | 3,042.2 | n/a | n/a | n/a | n/a | n/a | SortTimeout x5 |
| median-of-3 | mcilroy-median3 | 0/5 | n/a | n/a | 3,040.9 | n/a | n/a | n/a | n/a | n/a | SortTimeout x5 |
| median-of-3 | known-seed | 5/5 | 44.81 | 45.06 | 293.2 | 38,040 | 18,154 | 1,714 | 20 | 210,978 | - |
| median-of-3 | few-unique | 5/5 | 658.77 | 661.02 | 903.9 | 320,207 | 10,295 | 2,985 | 242 | 334,066 | - |
| fixed-seed | random | 5/5 | 50.38 | 51.01 | 303.0 | 38,727 | 18,215 | 1,993 | 24 | 213,984 | - |
| fixed-seed | nearly-sorted | 5/5 | 49.13 | 49.44 | 298.7 | 40,915 | 10,202 | 1,992 | 30 | 216,960 | - |
| fixed-seed | sorted | 5/5 | 46.79 | 49.01 | 302.5 | 40,622 | 2,916 | 2,011 | 27 | 215,472 | - |
| fixed-seed | reversed | 5/5 | 48.71 | 49.02 | 299.1 | 39,687 | 13,228 | 1,998 | 27 | 215,472 | - |
| fixed-seed | equal | 0/5 | n/a | n/a | 3,040.6 | n/a | n/a | n/a | n/a | n/a | SortTimeout x5 |
| fixed-seed | organ-pipe | 5/5 | 46.84 | 47.13 | 293.3 | 37,444 | 15,461 | 1,745 | 25 | 214,480 | - |
| fixed-seed | mcilroy-median3 | 5/5 | 52.41 | 56.41 | 301.6 | 39,127 | 19,959 | 1,998 | 24 | 213,984 | - |
| fixed-seed | known-seed | 0/5 | n/a | n/a | 3,041.7 | n/a | n/a | n/a | n/a | n/a | SortTimeout x5 |
| fixed-seed | few-unique | 5/5 | 628.28 | 632.34 | 879.2 | 311,280 | 9,668 | 2,985 | 240 | 311,004 | - |
| three-way | random | 5/5 | 67.96 | 73.85 | 316.6 | 57,986 | 39,246 | 1,996 | 26 | 215,434 | - |
| three-way | nearly-sorted | 5/5 | 67.54 | 68.57 | 318.0 | 57,318 | 38,475 | 1,987 | 25 | 214,922 | - |
| three-way | sorted | 5/5 | 69.05 | 77.67 | 323.8 | 60,582 | 40,475 | 2,004 | 27 | 215,536 | - |
| three-way | reversed | 5/5 | 71.28 | 73.82 | 315.9 | 59,887 | 40,609 | 1,990 | 27 | 215,639 | - |
| three-way | equal | 5/5 | 4.88 | 5.00 | 253.6 | 5,998 | 1 | 1 | 2 | 202,452 | - |
| three-way | organ-pipe | 5/5 | 64.37 | 67.50 | 314.4 | 56,611 | 36,361 | 1,500 | 25 | 214,922 | - |
| three-way | mcilroy-median3 | 5/5 | 67.87 | 70.72 | 312.3 | 59,311 | 39,623 | 2,006 | 27 | 215,536 | - |
| three-way | known-seed | 5/5 | 68.80 | 69.05 | 312.9 | 57,764 | 39,006 | 2,000 | 26 | 215,127 | - |
| three-way | few-unique | 5/5 | 19.01 | 19.60 | 261.4 | 20,816 | 9,191 | 15 | 7 | 204,821 | - |
| introsort | random | 5/5 | 43.87 | 44.95 | 287.7 | 37,903 | 16,870 | 1,726 | 19 | 211,083 | - |
| introsort | nearly-sorted | 5/5 | 97.97 | 100.30 | 341.0 | 91,381 | 22,596 | 423 | 23 | 213,677 | - |
| introsort | sorted | 5/5 | 35.98 | 36.50 | 279.3 | 32,869 | 3,952 | 1,976 | 12 | 207,443 | - |
| introsort | reversed | 5/5 | 71.14 | 72.42 | 314.8 | 58,772 | 34,578 | 1,532 | 23 | 214,131 | - |
| introsort | equal | 5/5 | 80.09 | 81.04 | 323.0 | 74,741 | 2,999 | 22 | 23 | 213,649 | - |
| introsort | organ-pipe | 5/5 | 135.20 | 136.87 | 387.8 | 101,456 | 56,319 | 155 | 23 | 213,649 | - |
| introsort | mcilroy-median3 | 5/5 | 118.57 | 120.09 | 361.2 | 124,005 | 30,853 | 22 | 23 | 213,649 | - |
| introsort | known-seed | 5/5 | 44.45 | 44.68 | 288.1 | 38,040 | 18,154 | 1,714 | 20 | 211,603 | - |
| introsort | few-unique | 5/5 | 81.81 | 82.42 | 326.9 | 72,222 | 10,295 | 274 | 23 | 213,677 | - |
| merge | random | 5/5 | 42.28 | 43.02 | 286.1 | 30,860 | n/a | n/a | 13 | 205,990 | - |
| merge | nearly-sorted | 5/5 | 37.98 | 40.27 | 281.7 | 25,956 | n/a | n/a | 13 | 205,990 | - |
| merge | sorted | 5/5 | 30.15 | 30.60 | 272.6 | 18,076 | n/a | n/a | 13 | 227,962 | - |
| merge | reversed | 5/5 | 29.13 | 29.32 | 273.5 | 16,828 | n/a | n/a | 13 | 227,962 | - |
| merge | equal | 5/5 | 30.58 | 30.68 | 274.1 | 18,076 | n/a | n/a | 13 | 227,962 | - |
| merge | organ-pipe | 5/5 | 31.57 | 31.67 | 273.9 | 18,951 | n/a | n/a | 13 | 205,990 | - |
| merge | mcilroy-median3 | 5/5 | 37.41 | 37.51 | 280.4 | 25,635 | n/a | n/a | 13 | 205,990 | - |
| merge | known-seed | 5/5 | 42.27 | 43.68 | 286.4 | 30,924 | n/a | n/a | 13 | 205,990 | - |
| merge | few-unique | 5/5 | 41.70 | 42.24 | 284.6 | 30,411 | n/a | n/a | 13 | 205,990 | - |

## B. Nerekurzivni algoritmi (sorted/Timsort, HeapSort)

Particije i dubina rekurzije za njih nemaju smisla (server vraca null), pa su izostavljene.

| Endpoint | Niz | Uspjeh | Server ms (med) | Server ms (p95) | Klijent ms | Poredjenja | Zamjene | Memorija (B) | Greske |
|---|---|---|---|---|---|---|---|---|---|
| timsort | random | 5/5 | 19.79 | 20.16 | 262.1 | 30,716 | n/a | 394,472 | - |
| timsort | nearly-sorted | 5/5 | 7.35 | 7.39 | 251.4 | 8,286 | n/a | 394,472 | - |
| timsort | sorted | 5/5 | 4.46 | 4.54 | 246.8 | 2,999 | n/a | 394,472 | - |
| timsort | reversed | 5/5 | 4.46 | 4.59 | 247.6 | 2,999 | n/a | 394,472 | - |
| timsort | equal | 5/5 | 4.46 | 4.50 | 248.3 | 2,999 | n/a | 394,472 | - |
| timsort | organ-pipe | 5/5 | 6.09 | 6.24 | 249.2 | 5,998 | n/a | 394,472 | - |
| timsort | mcilroy-median3 | 5/5 | 9.95 | 10.10 | 254.1 | 13,114 | n/a | 394,472 | - |
| timsort | known-seed | 5/5 | 19.88 | 20.17 | 263.4 | 30,694 | n/a | 394,472 | - |
| timsort | few-unique | 5/5 | 15.42 | 15.83 | 260.8 | 22,668 | n/a | 394,472 | - |
| heap | random | 5/5 | 61.66 | 62.11 | 304.6 | 60,171 | 32,050 | 201,177 | - |
| heap | nearly-sorted | 5/5 | 65.41 | 66.50 | 308.2 | 62,839 | 34,154 | 201,177 | - |
| heap | sorted | 5/5 | 65.93 | 66.33 | 310.3 | 62,875 | 34,252 | 201,177 | - |
| heap | reversed | 5/5 | 56.45 | 56.72 | 299.2 | 57,537 | 29,750 | 201,177 | - |
| heap | equal | 5/5 | 10.72 | 11.00 | 253.2 | 8,994 | 2,999 | 201,177 | - |
| heap | organ-pipe | 5/5 | 61.61 | 64.73 | 306.0 | 61,093 | 32,333 | 201,177 | - |
| heap | mcilroy-median3 | 5/5 | 59.76 | 60.48 | 302.6 | 59,545 | 31,355 | 201,177 | - |
| heap | known-seed | 5/5 | 61.45 | 61.97 | 304.4 | 60,182 | 32,048 | 201,177 | - |
| heap | few-unique | 5/5 | 58.63 | 59.06 | 301.8 | 57,646 | 30,145 | 201,177 | - |

## C. Poredjenje s referentnim algoritmima

Omjer medijana serverskog vremena. 2.0x znaci dva puta sporiji od referentnog, 0.5x dva puta brzi.
Napomena: Timsort broji poredjenja kroz Python omotac, pa je njegovo vrijeme vece od stvarnog `sorted()`.

| Endpoint | Niz | vs timsort | vs merge | vs heap |
|---|---|---|---|---|
| randomized | random | 1.6x | 0.8x | 0.5x |
| randomized | nearly-sorted | 4.4x | 0.9x | 0.5x |
| randomized | sorted | 7.4x | 1.1x | 0.5x |
| randomized | reversed | 7.1x | 1.1x | 0.6x |
| randomized | equal | pao | pao | pao |
| randomized | organ-pipe | 5.1x | 1.0x | 0.5x |
| randomized | mcilroy-median3 | 3.3x | 0.9x | 0.5x |
| randomized | known-seed | 1.6x | 0.8x | 0.5x |
| randomized | few-unique | 21.7x | 8.0x | 5.7x |
| lomuto | random | 2.6x | 1.2x | 0.8x |
| lomuto | nearly-sorted | 6.7x | 1.3x | 0.7x |
| lomuto | sorted | 10.6x | 1.6x | 0.7x |
| lomuto | reversed | 11.7x | 1.8x | 0.9x |
| lomuto | equal | pao | pao | pao |
| lomuto | organ-pipe | 7.8x | 1.5x | 0.8x |
| lomuto | mcilroy-median3 | 5.0x | 1.3x | 0.8x |
| lomuto | known-seed | 2.5x | 1.2x | 0.8x |
| lomuto | few-unique | 41.2x | 15.2x | 10.8x |
| hoare | random | 2.8x | 1.3x | 0.9x |
| hoare | nearly-sorted | 7.0x | 1.3x | 0.8x |
| hoare | sorted | 11.2x | 1.7x | 0.8x |
| hoare | reversed | 11.3x | 1.7x | 0.9x |
| hoare | equal | 11.1x | 1.6x | 4.6x |
| hoare | organ-pipe | 8.7x | 1.7x | 0.9x |
| hoare | mcilroy-median3 | 5.2x | 1.4x | 0.9x |
| hoare | known-seed | 2.8x | 1.3x | 0.9x |
| hoare | few-unique | 3.3x | 1.2x | 0.9x |
| last | random | 2.3x | 1.1x | 0.7x |
| last | nearly-sorted | 91.6x | 17.7x | 10.3x |
| last | sorted | pao | pao | pao |
| last | reversed | pao | pao | pao |
| last | equal | pao | pao | pao |
| last | organ-pipe | pao | pao | pao |
| last | mcilroy-median3 | pao | pao | pao |
| last | known-seed | 2.4x | 1.1x | 0.8x |
| last | few-unique | 39.7x | 14.7x | 10.4x |
| median-of-3 | random | 2.2x | 1.0x | 0.7x |
| median-of-3 | nearly-sorted | 16.2x | 3.1x | 1.8x |
| median-of-3 | sorted | 8.3x | 1.2x | 0.6x |
| median-of-3 | reversed | 16.1x | 2.5x | 1.3x |
| median-of-3 | equal | pao | pao | pao |
| median-of-3 | organ-pipe | pao | pao | pao |
| median-of-3 | mcilroy-median3 | pao | pao | pao |
| median-of-3 | known-seed | 2.3x | 1.1x | 0.7x |
| median-of-3 | few-unique | 42.7x | 15.8x | 11.2x |
| fixed-seed | random | 2.5x | 1.2x | 0.8x |
| fixed-seed | nearly-sorted | 6.7x | 1.3x | 0.8x |
| fixed-seed | sorted | 10.5x | 1.6x | 0.7x |
| fixed-seed | reversed | 10.9x | 1.7x | 0.9x |
| fixed-seed | equal | pao | pao | pao |
| fixed-seed | organ-pipe | 7.7x | 1.5x | 0.8x |
| fixed-seed | mcilroy-median3 | 5.3x | 1.4x | 0.9x |
| fixed-seed | known-seed | pao | pao | pao |
| fixed-seed | few-unique | 40.8x | 15.1x | 10.7x |
| three-way | random | 3.4x | 1.6x | 1.1x |
| three-way | nearly-sorted | 9.2x | 1.8x | 1.0x |
| three-way | sorted | 15.5x | 2.3x | 1.0x |
| three-way | reversed | 16.0x | 2.4x | 1.3x |
| three-way | equal | 1.1x | 0.2x | 0.5x |
| three-way | organ-pipe | 10.6x | 2.0x | 1.0x |
| three-way | mcilroy-median3 | 6.8x | 1.8x | 1.1x |
| three-way | known-seed | 3.5x | 1.6x | 1.1x |
| three-way | few-unique | 1.2x | 0.5x | 0.3x |
| introsort | random | 2.2x | 1.0x | 0.7x |
| introsort | nearly-sorted | 13.3x | 2.6x | 1.5x |
| introsort | sorted | 8.1x | 1.2x | 0.5x |
| introsort | reversed | 15.9x | 2.4x | 1.3x |
| introsort | equal | 18.0x | 2.6x | 7.5x |
| introsort | organ-pipe | 22.2x | 4.3x | 2.2x |
| introsort | mcilroy-median3 | 11.9x | 3.2x | 2.0x |
| introsort | known-seed | 2.2x | 1.1x | 0.7x |
| introsort | few-unique | 5.3x | 2.0x | 1.4x |

## D. Zagusenje

Svaki endpoint napada 2 napadaca nizom koji mu je u fazi mjerenja bio najtezi;
svaki nakon odgovora ceka 0.0 s i salje ponovo. Normalan korisnik za to
vrijeme salje male nizove (n = 100) svakih 0,2 s.
ServerBusy (503) znaci da je server odbio zahtjev jer su sva mjesta za sortiranje zauzeta.

| Endpoint | Napadacki niz | Napad: statusi | Normalan korisnik bez napada (ms) | Normalan korisnik tokom napada | Tokom napada (ms, med) |
|---|---|---|---|---|---|
| randomized | equal | SortTimeout x8, ServerBusy x14 | 222.2 | 1/46 uspjesno | 239.2 |
| lomuto | equal | SortTimeout x8, ServerBusy x14 | 225.8 | 1/46 uspjesno | 246.1 |
| hoare | known-seed | 200 x60, ServerBusy x75 | 224.3 | 6/40 uspjesno | 248.3 |
| last | sorted | ServerBusy x14, SortTimeout x8 | 223.3 | 1/46 uspjesno | 245.1 |
| median-of-3 | equal | SortTimeout x8, ServerBusy x14 | 223.8 | 1/46 uspjesno | 251.5 |
| fixed-seed | known-seed | SortTimeout x8, ServerBusy x14 | 232.7 | 1/46 uspjesno | 246.6 |
| three-way | sorted | 200 x53, ServerBusy x149 | 229.5 | 12/33 uspjesno | 257.8 |
| introsort | organ-pipe | 200 x48, ServerBusy x51 | 226.6 | 4/43 uspjesno | 251.7 |
| merge | known-seed | 200 x62, ServerBusy x76 | 225.0 | 6/40 uspjesno | 248.2 |
| timsort | known-seed | 200 x65, ServerBusy x100 | 224.4 | 8/38 uspjesno | 256.5 |
| heap | nearly-sorted | 200 x53, ServerBusy x151 | 224.6 | 12/33 uspjesno | 259.3 |

## E. Granice servera

| Test | Ocekivano | Dobijeno | Status | Rezultat |
|---|---|---|---|---|
| too-large | ArrayTooLarge | ArrayTooLarge | 413 | OK |
| invalid-json | InvalidJSON | InvalidJSON | 400 | OK |
| not-integers | ValidationError | ValidationError | 422 | OK |
| not-a-list | ValidationError | ValidationError | 422 | OK |

## Zakljucci

**RANJIVI** (pali, kvadratni ili vise od 5x sporiji od teorije na barem jednom nizu):

- **fixed-seed**: equal: pao: SortTimeout x5; known-seed: pao: SortTimeout x5; few-unique: degradirano: 311,280 poredjenja (6x od 1,39 n log2 n)
- **last**: nearly-sorted: degradirano: 415,826 poredjenja (9x od 1,39 n log2 n); sorted: pao: SortTimeout x5; reversed: pao: SortTimeout x5; equal: pao: SortTimeout x5; organ-pipe: pao: SortTimeout x5; mcilroy-median3: pao: SortTimeout x5; few-unique: degradirano: 311,464 poredjenja (6x od 1,39 n log2 n)
- **lomuto**: equal: pao: SortTimeout x5; few-unique: degradirano: 314,600 poredjenja (7x od 1,39 n log2 n)
- **median-of-3**: equal: pao: SortTimeout x5; organ-pipe: pao: SortTimeout x5; mcilroy-median3: pao: SortTimeout x5; few-unique: degradirano: 320,207 poredjenja (7x od 1,39 n log2 n)
- **randomized**: equal: pao: SortTimeout x5; few-unique: degradirano: 312,968 poredjenja (6x od 1,39 n log2 n)

**Izdrzali sve nizove:** hoare, three-way, introsort, merge, timsort, heap
