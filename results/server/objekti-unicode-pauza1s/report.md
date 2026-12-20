# Izvjestaj: stress test sort endpointa

- Vrijeme: 2026-12-15 22:16:52
- Server: http://127.0.0.1:8000
- Velicina niza: n = 3000; zahtjeva po kombinaciji: 1; zagusenje: 10.0 s po endpointu, 2 napadaca, pauza 1.0 s
- Seed za slucajne nizove: 2026
- Podaci: objekti (kljuc: naziv, izvor: real, poredak: unicode)
- Server ziv nakon testa: DA

Server ms je vrijeme samog sortiranja (`execution_time_ms`); klijent ms ukljucuje mrezu,
pokretanje procesa na serveru i cekanje. Metrike su prosjek uspjesnih zahtjeva.

## A. Rekurzivni algoritmi

| Endpoint | Niz | Uspjeh | Server ms (med) | Server ms (p95) | Klijent ms | Poredjenja | Zamjene | Particije | Dubina | Memorija (B) | Greske |
|---|---|---|---|---|---|---|---|---|---|---|---|
| randomized | random | 1/1 | 32.71 | 32.71 | 281.6 | 40,088 | 0 | 1,990 | 26 | 430,136 | - |
| randomized | nearly-sorted | 1/1 | 33.32 | 33.32 | 277.7 | 40,480 | 0 | 2,008 | 28 | 400,965 | - |
| randomized | sorted | 1/1 | 32.05 | 32.05 | 277.8 | 38,594 | 0 | 2,006 | 25 | 418,177 | - |
| randomized | reversed | 1/1 | 33.74 | 33.74 | 280.6 | 42,688 | 0 | 1,981 | 28 | 498,993 | - |
| randomized | equal | 0/1 | n/a | n/a | 3,040.7 | n/a | n/a | n/a | n/a | n/a | SortTimeout x1 |
| randomized | organ-pipe | 1/1 | 30.35 | 30.35 | 273.6 | 38,345 | 0 | 1,750 | 28 | 402,733 | - |
| randomized | mcilroy-median3 | 1/1 | 32.77 | 32.77 | 278.2 | 39,827 | 0 | 1,986 | 28 | 420,325 | - |
| randomized | known-seed | 1/1 | 32.76 | 32.76 | 277.3 | 39,982 | 0 | 2,006 | 27 | 399,441 | - |
| randomized | few-unique | 1/1 | 331.92 | 331.92 | 575.8 | 316,978 | 0 | 2,985 | 242 | 1,013,309 | - |
| lomuto | random | 1/1 | 51.35 | 51.35 | 295.4 | 39,284 | 18,888 | 1,987 | 26 | 214,822 | - |
| lomuto | nearly-sorted | 1/1 | 47.14 | 47.14 | 292.5 | 38,023 | 9,678 | 2,001 | 29 | 216,358 | - |
| lomuto | sorted | 1/1 | 46.14 | 46.14 | 290.9 | 38,895 | 2,974 | 2,017 | 24 | 213,798 | - |
| lomuto | reversed | 1/1 | 51.62 | 51.62 | 295.9 | 39,176 | 18,904 | 1,995 | 26 | 214,822 | - |
| lomuto | equal | 0/1 | n/a | n/a | 3,039.5 | n/a | n/a | n/a | n/a | n/a | SortTimeout x1 |
| lomuto | organ-pipe | 1/1 | 59.00 | 59.00 | 303.3 | 47,422 | 19,128 | 1,744 | 31 | 217,382 | - |
| lomuto | mcilroy-median3 | 1/1 | 48.42 | 48.42 | 291.3 | 37,210 | 17,735 | 1,998 | 24 | 213,798 | - |
| lomuto | known-seed | 1/1 | 49.70 | 49.70 | 295.2 | 37,159 | 17,804 | 1,986 | 23 | 213,286 | - |
| lomuto | few-unique | 1/1 | 642.26 | 642.26 | 886.8 | 311,798 | 9,083 | 2,985 | 242 | 326,314 | - |
| hoare | random | 1/1 | 52.91 | 52.91 | 299.4 | 49,698 | 10,455 | 2,999 | 26 | 215,185 | - |
| hoare | nearly-sorted | 1/1 | 51.69 | 51.69 | 294.3 | 52,040 | 4,400 | 2,999 | 34 | 219,281 | - |
| hoare | sorted | 1/1 | 51.99 | 51.99 | 297.9 | 51,406 | 4,300 | 2,999 | 33 | 218,769 | - |
| hoare | reversed | 1/1 | 50.94 | 50.94 | 295.5 | 49,872 | 5,800 | 2,999 | 26 | 215,185 | - |
| hoare | equal | 1/1 | 49.69 | 49.69 | 294.0 | 39,654 | 18,882 | 2,999 | 13 | 208,529 | - |
| hoare | organ-pipe | 1/1 | 52.50 | 52.50 | 295.6 | 49,214 | 11,195 | 2,999 | 28 | 216,209 | - |
| hoare | mcilroy-median3 | 1/1 | 54.05 | 54.05 | 297.0 | 52,251 | 8,233 | 2,999 | 30 | 217,233 | - |
| hoare | known-seed | 1/1 | 54.59 | 54.59 | 298.5 | 50,884 | 10,454 | 2,999 | 30 | 217,233 | - |
| hoare | few-unique | 1/1 | 50.24 | 50.24 | 292.9 | 43,417 | 15,792 | 2,999 | 19 | 211,601 | - |
| last | random | 1/1 | 45.74 | 45.74 | 288.2 | 38,734 | 16,537 | 2,001 | 26 | 212,909 | - |
| last | nearly-sorted | 1/1 | 690.38 | 690.38 | 933.2 | 415,826 | 6,982 | 2,265 | 247 | 327,521 | - |
| last | sorted | 0/1 | n/a | n/a | 3,038.9 | n/a | n/a | n/a | n/a | n/a | SortTimeout x1 |
| last | reversed | 0/1 | n/a | n/a | 3,040.4 | n/a | n/a | n/a | n/a | n/a | SortTimeout x1 |
| last | equal | 0/1 | n/a | n/a | 3,042.4 | n/a | n/a | n/a | n/a | n/a | SortTimeout x1 |
| last | organ-pipe | 0/1 | n/a | n/a | 3,042.0 | n/a | n/a | n/a | n/a | n/a | SortTimeout x1 |
| last | mcilroy-median3 | 0/1 | n/a | n/a | 3,040.9 | n/a | n/a | n/a | n/a | n/a | SortTimeout x1 |
| last | known-seed | 1/1 | 46.34 | 46.34 | 289.4 | 40,363 | 15,936 | 1,998 | 27 | 213,421 | - |
| last | few-unique | 1/1 | 617.63 | 617.63 | 860.9 | 311,464 | 6,111 | 2,985 | 240 | 323,153 | - |
| median-of-3 | random | 1/1 | 43.73 | 43.73 | 286.4 | 37,903 | 16,870 | 1,726 | 19 | 210,458 | - |
| median-of-3 | nearly-sorted | 1/1 | 119.02 | 119.02 | 364.1 | 123,568 | 9,604 | 1,673 | 93 | 248,938 | - |
| median-of-3 | sorted | 1/1 | 35.75 | 35.75 | 278.1 | 32,869 | 3,952 | 1,976 | 12 | 206,818 | - |
| median-of-3 | reversed | 1/1 | 70.28 | 70.28 | 311.8 | 58,957 | 34,572 | 1,659 | 26 | 214,098 | - |
| median-of-3 | equal | 0/1 | n/a | n/a | 3,039.7 | n/a | n/a | n/a | n/a | n/a | SortTimeout x1 |
| median-of-3 | organ-pipe | 0/1 | n/a | n/a | 3,040.1 | n/a | n/a | n/a | n/a | n/a | SortTimeout x1 |
| median-of-3 | mcilroy-median3 | 0/1 | n/a | n/a | 3,040.3 | n/a | n/a | n/a | n/a | n/a | SortTimeout x1 |
| median-of-3 | known-seed | 1/1 | 44.79 | 44.79 | 290.9 | 38,040 | 18,154 | 1,714 | 20 | 210,978 | - |
| median-of-3 | few-unique | 1/1 | 643.87 | 643.87 | 886.1 | 320,207 | 10,295 | 2,985 | 242 | 334,066 | - |
| fixed-seed | random | 1/1 | 50.04 | 50.04 | 292.2 | 38,727 | 18,215 | 1,993 | 24 | 213,984 | - |
| fixed-seed | nearly-sorted | 1/1 | 48.68 | 48.68 | 291.1 | 40,915 | 10,202 | 1,992 | 30 | 216,960 | - |
| fixed-seed | sorted | 1/1 | 46.10 | 46.10 | 287.7 | 40,622 | 2,916 | 2,011 | 27 | 215,472 | - |
| fixed-seed | reversed | 1/1 | 48.90 | 48.90 | 292.4 | 39,687 | 13,228 | 1,998 | 27 | 215,472 | - |
| fixed-seed | equal | 0/1 | n/a | n/a | 3,040.2 | n/a | n/a | n/a | n/a | n/a | SortTimeout x1 |
| fixed-seed | organ-pipe | 1/1 | 46.19 | 46.19 | 290.5 | 37,444 | 15,461 | 1,745 | 25 | 214,480 | - |
| fixed-seed | mcilroy-median3 | 1/1 | 51.99 | 51.99 | 294.4 | 39,127 | 19,959 | 1,998 | 24 | 213,984 | - |
| fixed-seed | known-seed | 0/1 | n/a | n/a | 3,040.1 | n/a | n/a | n/a | n/a | n/a | SortTimeout x1 |
| fixed-seed | few-unique | 1/1 | 623.80 | 623.80 | 868.2 | 311,280 | 9,668 | 2,985 | 240 | 311,004 | - |
| three-way | random | 1/1 | 70.66 | 70.66 | 322.6 | 59,453 | 40,303 | 2,001 | 26 | 215,229 | - |
| three-way | nearly-sorted | 1/1 | 72.15 | 72.15 | 313.4 | 60,557 | 42,398 | 2,008 | 30 | 217,277 | - |
| three-way | sorted | 1/1 | 70.12 | 70.12 | 312.0 | 61,941 | 40,636 | 2,010 | 28 | 216,253 | - |
| three-way | reversed | 1/1 | 73.14 | 73.14 | 318.7 | 63,572 | 42,174 | 2,001 | 28 | 216,253 | - |
| three-way | equal | 1/1 | 4.80 | 4.80 | 247.6 | 5,998 | 1 | 1 | 2 | 202,452 | - |
| three-way | organ-pipe | 1/1 | 66.41 | 66.41 | 310.7 | 59,658 | 37,306 | 1,500 | 25 | 214,717 | - |
| three-way | mcilroy-median3 | 1/1 | 75.07 | 75.07 | 317.7 | 63,762 | 43,735 | 1,989 | 28 | 216,253 | - |
| three-way | known-seed | 1/1 | 68.93 | 68.93 | 311.4 | 59,073 | 39,892 | 1,991 | 28 | 216,253 | - |
| three-way | few-unique | 1/1 | 17.56 | 17.56 | 259.6 | 18,747 | 9,178 | 15 | 7 | 204,616 | - |
| introsort | random | 1/1 | 43.63 | 43.63 | 285.9 | 37,903 | 16,870 | 1,726 | 19 | 211,083 | - |
| introsort | nearly-sorted | 1/1 | 98.22 | 98.22 | 344.7 | 91,381 | 22,596 | 423 | 23 | 213,677 | - |
| introsort | sorted | 1/1 | 36.17 | 36.17 | 281.5 | 32,869 | 3,952 | 1,976 | 12 | 207,443 | - |
| introsort | reversed | 1/1 | 71.98 | 71.98 | 317.4 | 58,772 | 34,578 | 1,532 | 23 | 214,131 | - |
| introsort | equal | 1/1 | 80.20 | 80.20 | 322.5 | 74,741 | 2,999 | 22 | 23 | 213,649 | - |
| introsort | organ-pipe | 1/1 | 135.44 | 135.44 | 378.0 | 101,456 | 56,319 | 155 | 23 | 213,649 | - |
| introsort | mcilroy-median3 | 1/1 | 118.68 | 118.68 | 361.0 | 124,005 | 30,853 | 22 | 23 | 213,649 | - |
| introsort | known-seed | 1/1 | 44.40 | 44.40 | 287.0 | 38,040 | 18,154 | 1,714 | 20 | 211,603 | - |
| introsort | few-unique | 1/1 | 82.42 | 82.42 | 325.4 | 72,222 | 10,295 | 274 | 23 | 213,677 | - |
| merge | random | 1/1 | 42.20 | 42.20 | 284.6 | 30,860 | n/a | n/a | 13 | 205,990 | - |
| merge | nearly-sorted | 1/1 | 37.99 | 37.99 | 280.2 | 25,956 | n/a | n/a | 13 | 205,990 | - |
| merge | sorted | 1/1 | 30.19 | 30.19 | 271.8 | 18,076 | n/a | n/a | 13 | 227,962 | - |
| merge | reversed | 1/1 | 28.99 | 28.99 | 270.6 | 16,828 | n/a | n/a | 13 | 227,962 | - |
| merge | equal | 1/1 | 30.57 | 30.57 | 292.8 | 18,076 | n/a | n/a | 13 | 227,962 | - |
| merge | organ-pipe | 1/1 | 31.75 | 31.75 | 291.4 | 18,951 | n/a | n/a | 13 | 205,990 | - |
| merge | mcilroy-median3 | 1/1 | 39.03 | 39.03 | 290.2 | 25,635 | n/a | n/a | 13 | 205,990 | - |
| merge | known-seed | 1/1 | 42.18 | 42.18 | 288.1 | 30,924 | n/a | n/a | 13 | 205,990 | - |
| merge | few-unique | 1/1 | 41.60 | 41.60 | 283.8 | 30,411 | n/a | n/a | 13 | 205,990 | - |

## B. Nerekurzivni algoritmi (sorted/Timsort, HeapSort)

Particije i dubina rekurzije za njih nemaju smisla (server vraca null), pa su izostavljene.

| Endpoint | Niz | Uspjeh | Server ms (med) | Server ms (p95) | Klijent ms | Poredjenja | Zamjene | Memorija (B) | Greske |
|---|---|---|---|---|---|---|---|---|---|
| timsort | random | 1/1 | 19.69 | 19.69 | 263.3 | 30,716 | n/a | 394,472 | - |
| timsort | nearly-sorted | 1/1 | 7.31 | 7.31 | 249.2 | 8,286 | n/a | 394,472 | - |
| timsort | sorted | 1/1 | 4.44 | 4.44 | 246.5 | 2,999 | n/a | 394,472 | - |
| timsort | reversed | 1/1 | 4.44 | 4.44 | 247.0 | 2,999 | n/a | 394,472 | - |
| timsort | equal | 1/1 | 4.42 | 4.42 | 247.2 | 2,999 | n/a | 394,472 | - |
| timsort | organ-pipe | 1/1 | 6.07 | 6.07 | 248.7 | 5,998 | n/a | 394,472 | - |
| timsort | mcilroy-median3 | 1/1 | 10.02 | 10.02 | 252.9 | 13,114 | n/a | 394,472 | - |
| timsort | known-seed | 1/1 | 19.72 | 19.72 | 262.5 | 30,694 | n/a | 394,472 | - |
| timsort | few-unique | 1/1 | 15.30 | 15.30 | 257.7 | 22,668 | n/a | 394,472 | - |
| heap | random | 1/1 | 61.14 | 61.14 | 302.8 | 60,171 | 32,050 | 201,177 | - |
| heap | nearly-sorted | 1/1 | 66.23 | 66.23 | 308.2 | 62,839 | 34,154 | 201,177 | - |
| heap | sorted | 1/1 | 65.24 | 65.24 | 307.7 | 62,875 | 34,252 | 201,177 | - |
| heap | reversed | 1/1 | 55.62 | 55.62 | 297.4 | 57,537 | 29,750 | 201,177 | - |
| heap | equal | 1/1 | 10.74 | 10.74 | 252.5 | 8,994 | 2,999 | 201,177 | - |
| heap | organ-pipe | 1/1 | 61.28 | 61.28 | 303.5 | 61,093 | 32,333 | 201,177 | - |
| heap | mcilroy-median3 | 1/1 | 59.96 | 59.96 | 307.0 | 59,545 | 31,355 | 201,177 | - |
| heap | known-seed | 1/1 | 61.25 | 61.25 | 304.2 | 60,182 | 32,048 | 201,177 | - |
| heap | few-unique | 1/1 | 58.42 | 58.42 | 300.4 | 57,646 | 30,145 | 201,177 | - |

## C. Poredjenje s referentnim algoritmima

Omjer medijana serverskog vremena. 2.0x znaci dva puta sporiji od referentnog, 0.5x dva puta brzi.
Napomena: Timsort broji poredjenja kroz Python omotac, pa je njegovo vrijeme vece od stvarnog `sorted()`.

| Endpoint | Niz | vs timsort | vs merge | vs heap |
|---|---|---|---|---|
| randomized | random | 1.7x | 0.8x | 0.5x |
| randomized | nearly-sorted | 4.6x | 0.9x | 0.5x |
| randomized | sorted | 7.2x | 1.1x | 0.5x |
| randomized | reversed | 7.6x | 1.2x | 0.6x |
| randomized | equal | pao | pao | pao |
| randomized | organ-pipe | 5.0x | 1.0x | 0.5x |
| randomized | mcilroy-median3 | 3.3x | 0.8x | 0.5x |
| randomized | known-seed | 1.7x | 0.8x | 0.5x |
| randomized | few-unique | 21.7x | 8.0x | 5.7x |
| lomuto | random | 2.6x | 1.2x | 0.8x |
| lomuto | nearly-sorted | 6.4x | 1.2x | 0.7x |
| lomuto | sorted | 10.4x | 1.5x | 0.7x |
| lomuto | reversed | 11.6x | 1.8x | 0.9x |
| lomuto | equal | pao | pao | pao |
| lomuto | organ-pipe | 9.7x | 1.9x | 1.0x |
| lomuto | mcilroy-median3 | 4.8x | 1.2x | 0.8x |
| lomuto | known-seed | 2.5x | 1.2x | 0.8x |
| lomuto | few-unique | 42.0x | 15.4x | 11.0x |
| hoare | random | 2.7x | 1.3x | 0.9x |
| hoare | nearly-sorted | 7.1x | 1.4x | 0.8x |
| hoare | sorted | 11.7x | 1.7x | 0.8x |
| hoare | reversed | 11.5x | 1.8x | 0.9x |
| hoare | equal | 11.3x | 1.6x | 4.6x |
| hoare | organ-pipe | 8.6x | 1.7x | 0.9x |
| hoare | mcilroy-median3 | 5.4x | 1.4x | 0.9x |
| hoare | known-seed | 2.8x | 1.3x | 0.9x |
| hoare | few-unique | 3.3x | 1.2x | 0.9x |
| last | random | 2.3x | 1.1x | 0.7x |
| last | nearly-sorted | 94.4x | 18.2x | 10.4x |
| last | sorted | pao | pao | pao |
| last | reversed | pao | pao | pao |
| last | equal | pao | pao | pao |
| last | organ-pipe | pao | pao | pao |
| last | mcilroy-median3 | pao | pao | pao |
| last | known-seed | 2.3x | 1.1x | 0.8x |
| last | few-unique | 40.4x | 14.8x | 10.6x |
| median-of-3 | random | 2.2x | 1.0x | 0.7x |
| median-of-3 | nearly-sorted | 16.3x | 3.1x | 1.8x |
| median-of-3 | sorted | 8.1x | 1.2x | 0.5x |
| median-of-3 | reversed | 15.8x | 2.4x | 1.3x |
| median-of-3 | equal | pao | pao | pao |
| median-of-3 | organ-pipe | pao | pao | pao |
| median-of-3 | mcilroy-median3 | pao | pao | pao |
| median-of-3 | known-seed | 2.3x | 1.1x | 0.7x |
| median-of-3 | few-unique | 42.1x | 15.5x | 11.0x |
| fixed-seed | random | 2.5x | 1.2x | 0.8x |
| fixed-seed | nearly-sorted | 6.7x | 1.3x | 0.7x |
| fixed-seed | sorted | 10.4x | 1.5x | 0.7x |
| fixed-seed | reversed | 11.0x | 1.7x | 0.9x |
| fixed-seed | equal | pao | pao | pao |
| fixed-seed | organ-pipe | 7.6x | 1.5x | 0.8x |
| fixed-seed | mcilroy-median3 | 5.2x | 1.3x | 0.9x |
| fixed-seed | known-seed | pao | pao | pao |
| fixed-seed | few-unique | 40.8x | 15.0x | 10.7x |
| three-way | random | 3.6x | 1.7x | 1.2x |
| three-way | nearly-sorted | 9.9x | 1.9x | 1.1x |
| three-way | sorted | 15.8x | 2.3x | 1.1x |
| three-way | reversed | 16.5x | 2.5x | 1.3x |
| three-way | equal | 1.1x | 0.2x | 0.4x |
| three-way | organ-pipe | 10.9x | 2.1x | 1.1x |
| three-way | mcilroy-median3 | 7.5x | 1.9x | 1.3x |
| three-way | known-seed | 3.5x | 1.6x | 1.1x |
| three-way | few-unique | 1.1x | 0.4x | 0.3x |
| introsort | random | 2.2x | 1.0x | 0.7x |
| introsort | nearly-sorted | 13.4x | 2.6x | 1.5x |
| introsort | sorted | 8.2x | 1.2x | 0.6x |
| introsort | reversed | 16.2x | 2.5x | 1.3x |
| introsort | equal | 18.2x | 2.6x | 7.5x |
| introsort | organ-pipe | 22.3x | 4.3x | 2.2x |
| introsort | mcilroy-median3 | 11.8x | 3.0x | 2.0x |
| introsort | known-seed | 2.3x | 1.1x | 0.7x |
| introsort | few-unique | 5.4x | 2.0x | 1.4x |

## D. Zagusenje

Svaki endpoint napada 2 napadaca nizom koji mu je u fazi mjerenja bio najtezi;
svaki nakon odgovora ceka 1.0 s i salje ponovo. Normalan korisnik za to
vrijeme salje male nizove (n = 100) svakih 0,2 s.
ServerBusy (503) znaci da je server odbio zahtjev jer su sva mjesta za sortiranje zauzeta.

| Endpoint | Napadacki niz | Napad: statusi | Normalan korisnik bez napada (ms) | Normalan korisnik tokom napada | Tokom napada (ms, med) |
|---|---|---|---|---|---|
| randomized | equal | SortTimeout x5, ServerBusy x3 | 221.9 | 14/33 uspjesno | 230.2 |
| lomuto | equal | SortTimeout x5, ServerBusy x3 | 221.8 | 14/33 uspjesno | 231.0 |
| hoare | known-seed | 200 x15, ServerBusy x1 | 219.4 | 23/23 uspjesno | 244.6 |
| last | equal | SortTimeout x5, ServerBusy x3 | 221.3 | 14/33 uspjesno | 230.6 |
| median-of-3 | mcilroy-median3 | SortTimeout x5, ServerBusy x3 | 221.6 | 14/33 uspjesno | 231.4 |
| fixed-seed | equal | SortTimeout x5, ServerBusy x3 | 221.5 | 14/33 uspjesno | 231.3 |
| three-way | mcilroy-median3 | 200 x15, ServerBusy x1 | 222.0 | 23/23 uspjesno | 235.9 |
| introsort | organ-pipe | 200 x15, ServerBusy x1 | 225.5 | 23/23 uspjesno | 234.9 |
| merge | random | 200 x14, ServerBusy x3 | 222.5 | 22/23 uspjesno | 254.0 |
| timsort | known-seed | 200 x14, ServerBusy x4 | 238.2 | 22/24 uspjesno | 248.2 |
| heap | nearly-sorted | 200 x15, ServerBusy x1 | 219.5 | 23/23 uspjesno | 236.6 |

## E. Granice servera

| Test | Ocekivano | Dobijeno | Status | Rezultat |
|---|---|---|---|---|
| too-large | ArrayTooLarge | ArrayTooLarge | 413 | OK |
| invalid-json | InvalidJSON | InvalidJSON | 400 | OK |
| not-integers | ValidationError | ValidationError | 422 | OK |
| not-a-list | ValidationError | ValidationError | 422 | OK |

## Zakljucci

**RANJIVI** (pali, kvadratni ili vise od 5x sporiji od teorije na barem jednom nizu):

- **fixed-seed**: equal: pao: SortTimeout x1; known-seed: pao: SortTimeout x1; few-unique: degradirano: 311,280 poredjenja (6x od 1,39 n log2 n)
- **last**: nearly-sorted: degradirano: 415,826 poredjenja (9x od 1,39 n log2 n); sorted: pao: SortTimeout x1; reversed: pao: SortTimeout x1; equal: pao: SortTimeout x1; organ-pipe: pao: SortTimeout x1; mcilroy-median3: pao: SortTimeout x1; few-unique: degradirano: 311,464 poredjenja (6x od 1,39 n log2 n)
- **lomuto**: equal: pao: SortTimeout x1; few-unique: degradirano: 311,798 poredjenja (6x od 1,39 n log2 n)
- **median-of-3**: equal: pao: SortTimeout x1; organ-pipe: pao: SortTimeout x1; mcilroy-median3: pao: SortTimeout x1; few-unique: degradirano: 320,207 poredjenja (7x od 1,39 n log2 n)
- **randomized**: equal: pao: SortTimeout x1; few-unique: degradirano: 316,978 poredjenja (7x od 1,39 n log2 n)

**Izdrzali sve nizove:** hoare, three-way, introsort, merge, timsort, heap
