# Izvjestaj: stress test sort endpointa

- Vrijeme: 2026-12-15 20:57:29
- Server: http://127.0.0.1:8000
- Velicina niza: n = 3000; zahtjeva po kombinaciji: 5; zagusenje: 10.0 s po endpointu, 2 napadaca, pauza 0.0 s
- Seed za slucajne nizove: 2026
- Podaci: brojevi
- Server ziv nakon testa: DA

Server ms je vrijeme samog sortiranja (`execution_time_ms`); klijent ms ukljucuje mrezu,
pokretanje procesa na serveru i cekanje. Metrike su prosjek uspjesnih zahtjeva.

## A. Rekurzivni algoritmi

| Endpoint | Niz | Uspjeh | Server ms (med) | Server ms (p95) | Klijent ms | Poredjenja | Zamjene | Particije | Dubina | Memorija (B) | Greske |
|---|---|---|---|---|---|---|---|---|---|---|---|
| randomized | random | 5/5 | 24.43 | 25.58 | 262.3 | 39,314 | 0 | 1,997 | 26 | 243,296 | - |
| randomized | nearly-sorted | 5/5 | 23.80 | 25.25 | 251.5 | 38,340 | 0 | 1,994 | 26 | 213,994 | - |
| randomized | sorted | 5/5 | 24.70 | 41.58 | 272.3 | 38,545 | 0 | 1,995 | 26 | 207,564 | - |
| randomized | reversed | 5/5 | 25.74 | 27.46 | 263.3 | 40,680 | 0 | 1,997 | 27 | 267,946 | - |
| randomized | equal | 0/5 | n/a | n/a | 3,007.4 | n/a | n/a | n/a | n/a | n/a | SortTimeout x5 |
| randomized | organ-pipe | 5/5 | 22.73 | 23.13 | 260.8 | 37,928 | 0 | 1,756 | 25 | 207,311 | - |
| randomized | mcilroy-median3 | 5/5 | 23.64 | 24.88 | 247.3 | 38,358 | 0 | 2,000 | 25 | 226,953 | - |
| randomized | known-seed | 5/5 | 23.91 | 24.56 | 247.7 | 38,756 | 0 | 1,994 | 26 | 226,440 | - |
| lomuto | random | 5/5 | 43.47 | 43.96 | 266.9 | 38,381 | 19,777 | 2,003 | 25 | 18,680 | - |
| lomuto | nearly-sorted | 5/5 | 39.65 | 41.34 | 264.1 | 38,637 | 10,477 | 1,990 | 27 | 19,999 | - |
| lomuto | sorted | 5/5 | 38.19 | 40.21 | 262.8 | 39,747 | 3,001 | 2,000 | 26 | 19,215 | - |
| lomuto | reversed | 5/5 | 43.71 | 44.90 | 266.2 | 40,863 | 16,999 | 1,997 | 27 | 19,720 | - |
| lomuto | equal | 0/5 | n/a | n/a | 3,006.8 | n/a | n/a | n/a | n/a | n/a | SortTimeout x5 |
| lomuto | organ-pipe | 5/5 | 40.80 | 45.09 | 268.3 | 39,231 | 16,787 | 1,760 | 25 | 18,852 | - |
| lomuto | mcilroy-median3 | 5/5 | 42.24 | 48.03 | 266.3 | 39,882 | 18,540 | 1,996 | 27 | 19,906 | - |
| lomuto | known-seed | 5/5 | 43.79 | 45.16 | 280.3 | 39,176 | 19,724 | 1,998 | 28 | 20,485 | - |
| hoare | random | 5/5 | 43.97 | 46.05 | 268.1 | 50,673 | 10,425 | 2,999 | 27 | 18,901 | - |
| hoare | nearly-sorted | 5/5 | 39.91 | 42.52 | 264.2 | 50,808 | 4,366 | 2,999 | 28 | 19,486 | - |
| hoare | sorted | 5/5 | 40.66 | 41.17 | 264.5 | 50,139 | 4,327 | 2,999 | 28 | 19,668 | - |
| hoare | reversed | 5/5 | 41.37 | 43.29 | 264.6 | 50,684 | 5,820 | 2,999 | 27 | 18,851 | - |
| hoare | equal | 5/5 | 41.16 | 41.41 | 264.1 | 39,654 | 18,889 | 2,999 | 13 | 10,837 | - |
| hoare | organ-pipe | 5/5 | 43.50 | 46.73 | 270.7 | 50,259 | 11,142 | 2,999 | 27 | 18,817 | - |
| hoare | mcilroy-median3 | 5/5 | 41.94 | 44.70 | 270.0 | 50,719 | 7,835 | 2,999 | 28 | 19,163 | - |
| hoare | known-seed | 5/5 | 45.05 | 46.79 | 270.0 | 52,212 | 10,424 | 2,999 | 29 | 19,957 | - |
| last | random | 5/5 | 37.71 | 40.05 | 269.6 | 38,734 | 16,537 | 2,001 | 26 | 17,481 | - |
| last | nearly-sorted | 5/5 | 550.86 | 555.24 | 775.9 | 415,826 | 6,982 | 2,265 | 247 | 155,385 | - |
| last | sorted | 0/5 | n/a | n/a | 3,007.7 | n/a | n/a | n/a | n/a | n/a | SortTimeout x5 |
| last | reversed | 0/5 | n/a | n/a | 3,006.9 | n/a | n/a | n/a | n/a | n/a | SortTimeout x5 |
| last | equal | 0/5 | n/a | n/a | 3,007.3 | n/a | n/a | n/a | n/a | n/a | SortTimeout x5 |
| last | organ-pipe | 5/5 | 2,636.66 | 2,712.48 | 2,895.3 | 462,325 | 430,439 | 1,502 | 523 | 334,441 | - |
| last | mcilroy-median3 | 0/5 | n/a | n/a | 3,007.2 | n/a | n/a | n/a | n/a | n/a | SortTimeout x5 |
| last | known-seed | 5/5 | 39.14 | 40.88 | 271.8 | 40,363 | 15,936 | 1,998 | 27 | 18,105 | - |
| median-of-3 | random | 5/5 | 36.12 | 36.52 | 267.6 | 37,903 | 16,870 | 1,726 | 19 | 14,334 | - |
| median-of-3 | nearly-sorted | 5/5 | 96.07 | 97.51 | 324.6 | 123,568 | 9,604 | 1,673 | 93 | 61,354 | - |
| median-of-3 | sorted | 5/5 | 29.31 | 30.35 | 257.5 | 32,869 | 3,952 | 1,976 | 12 | 9,714 | - |
| median-of-3 | reversed | 5/5 | 60.16 | 61.37 | 287.6 | 58,957 | 34,572 | 1,659 | 26 | 18,814 | - |
| median-of-3 | equal | 0/5 | n/a | n/a | 3,007.0 | n/a | n/a | n/a | n/a | n/a | SortTimeout x5 |
| median-of-3 | organ-pipe | 0/5 | n/a | n/a | 3,007.2 | n/a | n/a | n/a | n/a | n/a | SortTimeout x5 |
| median-of-3 | mcilroy-median3 | 0/5 | n/a | n/a | 3,007.0 | n/a | n/a | n/a | n/a | n/a | SortTimeout x5 |
| median-of-3 | known-seed | 5/5 | 37.41 | 37.91 | 276.5 | 38,040 | 18,154 | 1,714 | 20 | 14,994 | - |
| fixed-seed | random | 5/5 | 42.84 | 43.85 | 280.3 | 38,727 | 18,215 | 1,993 | 24 | 19,664 | - |
| fixed-seed | nearly-sorted | 5/5 | 41.18 | 41.56 | 275.9 | 40,915 | 10,202 | 1,992 | 30 | 22,976 | - |
| fixed-seed | sorted | 5/5 | 39.20 | 39.77 | 271.1 | 40,622 | 2,916 | 2,011 | 27 | 21,292 | - |
| fixed-seed | reversed | 5/5 | 41.20 | 41.59 | 268.5 | 39,687 | 13,228 | 1,998 | 27 | 21,208 | - |
| fixed-seed | equal | 0/5 | n/a | n/a | 3,006.9 | n/a | n/a | n/a | n/a | n/a | SortTimeout x5 |
| fixed-seed | organ-pipe | 5/5 | 40.19 | 40.73 | 277.5 | 37,444 | 15,461 | 1,745 | 25 | 20,188 | - |
| fixed-seed | mcilroy-median3 | 5/5 | 44.26 | 44.87 | 276.5 | 39,127 | 19,959 | 1,998 | 24 | 19,608 | - |
| fixed-seed | known-seed | 0/5 | n/a | n/a | 3,006.9 | n/a | n/a | n/a | n/a | n/a | SortTimeout x5 |
| three-way | random | 5/5 | 56.73 | 61.08 | 288.4 | 58,642 | 39,047 | 2,008 | 26 | 18,979 | - |
| three-way | nearly-sorted | 5/5 | 56.97 | 60.88 | 289.6 | 57,439 | 38,842 | 1,998 | 27 | 19,621 | - |
| three-way | sorted | 5/5 | 57.75 | 65.10 | 289.7 | 59,525 | 40,375 | 2,001 | 27 | 19,796 | - |
| three-way | reversed | 5/5 | 57.77 | 65.84 | 286.2 | 60,871 | 41,091 | 1,999 | 27 | 20,057 | - |
| three-way | equal | 5/5 | 2.46 | 2.85 | 232.4 | 5,998 | 1 | 1 | 2 | 3,440 | - |
| three-way | organ-pipe | 5/5 | 51.16 | 55.55 | 276.8 | 56,489 | 36,235 | 1,500 | 26 | 18,647 | - |
| three-way | mcilroy-median3 | 5/5 | 57.53 | 58.15 | 287.5 | 57,958 | 38,782 | 2,001 | 25 | 18,684 | - |
| three-way | known-seed | 5/5 | 58.17 | 62.80 | 289.4 | 59,706 | 39,903 | 1,990 | 27 | 19,659 | - |
| introsort | random | 5/5 | 35.93 | 36.46 | 259.5 | 37,903 | 16,870 | 1,726 | 19 | 14,007 | - |
| introsort | nearly-sorted | 5/5 | 79.86 | 82.37 | 310.9 | 91,381 | 22,596 | 423 | 23 | 17,077 | - |
| introsort | sorted | 5/5 | 29.51 | 29.78 | 256.0 | 32,869 | 3,952 | 1,976 | 12 | 9,779 | - |
| introsort | reversed | 5/5 | 60.20 | 61.12 | 290.9 | 58,772 | 34,578 | 1,532 | 23 | 17,531 | - |
| introsort | equal | 5/5 | 66.39 | 67.27 | 298.9 | 74,741 | 2,999 | 22 | 23 | 16,993 | - |
| introsort | organ-pipe | 5/5 | 113.79 | 114.92 | 344.0 | 101,456 | 56,319 | 155 | 23 | 16,685 | - |
| introsort | mcilroy-median3 | 5/5 | 97.01 | 98.17 | 325.9 | 124,005 | 30,853 | 22 | 23 | 15,817 | - |
| introsort | known-seed | 5/5 | 37.29 | 38.03 | 268.5 | 38,040 | 18,154 | 1,714 | 20 | 14,527 | - |
| merge | random | 5/5 | 36.49 | 36.70 | 271.8 | 30,860 | n/a | n/a | 13 | 31,862 | - |
| merge | nearly-sorted | 5/5 | 32.98 | 33.46 | 267.6 | 25,956 | n/a | n/a | 13 | 32,462 | - |
| merge | sorted | 5/5 | 26.17 | 26.30 | 258.1 | 18,076 | n/a | n/a | 13 | 55,826 | - |
| merge | reversed | 5/5 | 25.07 | 25.88 | 260.9 | 16,828 | n/a | n/a | 13 | 55,826 | - |
| merge | equal | 5/5 | 26.23 | 26.43 | 259.7 | 18,076 | n/a | n/a | 13 | 55,826 | - |
| merge | organ-pipe | 5/5 | 27.85 | 28.12 | 264.5 | 18,951 | n/a | n/a | 13 | 31,882 | - |
| merge | mcilroy-median3 | 5/5 | 32.63 | 33.57 | 267.9 | 25,635 | n/a | n/a | 13 | 31,882 | - |
| merge | known-seed | 5/5 | 36.42 | 36.85 | 271.9 | 30,924 | n/a | n/a | 13 | 31,862 | - |

## B. Nerekurzivni algoritmi (sorted/Timsort, HeapSort)

Particije i dubina rekurzije za njih nemaju smisla (server vraca null), pa su izostavljene.

| Endpoint | Niz | Uspjeh | Server ms (med) | Server ms (p95) | Klijent ms | Poredjenja | Zamjene | Memorija (B) | Greske |
|---|---|---|---|---|---|---|---|---|---|
| timsort | random | 5/5 | 14.70 | 15.22 | 246.7 | 30,716 | n/a | 222,336 | - |
| timsort | nearly-sorted | 5/5 | 5.44 | 5.71 | 245.2 | 8,286 | n/a | 222,336 | - |
| timsort | sorted | 5/5 | 3.11 | 3.43 | 238.7 | 2,999 | n/a | 222,336 | - |
| timsort | reversed | 5/5 | 3.11 | 3.34 | 244.4 | 2,999 | n/a | 222,336 | - |
| timsort | equal | 5/5 | 3.13 | 3.32 | 235.0 | 2,999 | n/a | 222,336 | - |
| timsort | organ-pipe | 5/5 | 4.40 | 4.74 | 239.9 | 5,998 | n/a | 222,336 | - |
| timsort | mcilroy-median3 | 5/5 | 7.30 | 7.56 | 239.1 | 13,114 | n/a | 222,336 | - |
| timsort | known-seed | 5/5 | 14.96 | 15.51 | 251.4 | 30,694 | n/a | 222,336 | - |
| heap | random | 5/5 | 50.83 | 51.99 | 285.6 | 60,171 | 32,050 | 2,285 | - |
| heap | nearly-sorted | 5/5 | 55.72 | 56.39 | 290.4 | 62,839 | 34,154 | 2,285 | - |
| heap | sorted | 5/5 | 55.55 | 55.90 | 290.0 | 62,875 | 34,252 | 2,285 | - |
| heap | reversed | 5/5 | 45.81 | 45.92 | 275.6 | 57,537 | 29,750 | 2,285 | - |
| heap | equal | 5/5 | 7.92 | 8.18 | 241.2 | 8,994 | 2,999 | 2,229 | - |
| heap | organ-pipe | 5/5 | 51.91 | 52.07 | 287.6 | 61,093 | 32,333 | 2,285 | - |
| heap | mcilroy-median3 | 5/5 | 50.48 | 51.94 | 289.6 | 59,545 | 31,355 | 2,285 | - |
| heap | known-seed | 5/5 | 51.05 | 51.75 | 284.0 | 60,182 | 32,048 | 2,285 | - |

## C. Poredjenje s referentnim algoritmima

Omjer medijana serverskog vremena. 2.0x znaci dva puta sporiji od referentnog, 0.5x dva puta brzi.
Napomena: Timsort broji poredjenja kroz Python omotac, pa je njegovo vrijeme vece od stvarnog `sorted()`.

| Endpoint | Niz | vs timsort | vs merge | vs heap |
|---|---|---|---|---|
| randomized | random | 1.7x | 0.7x | 0.5x |
| randomized | nearly-sorted | 4.4x | 0.7x | 0.4x |
| randomized | sorted | 7.9x | 0.9x | 0.4x |
| randomized | reversed | 8.3x | 1.0x | 0.6x |
| randomized | equal | pao | pao | pao |
| randomized | organ-pipe | 5.2x | 0.8x | 0.4x |
| randomized | mcilroy-median3 | 3.2x | 0.7x | 0.5x |
| randomized | known-seed | 1.6x | 0.7x | 0.5x |
| lomuto | random | 3.0x | 1.2x | 0.9x |
| lomuto | nearly-sorted | 7.3x | 1.2x | 0.7x |
| lomuto | sorted | 12.3x | 1.5x | 0.7x |
| lomuto | reversed | 14.1x | 1.7x | 1.0x |
| lomuto | equal | pao | pao | pao |
| lomuto | organ-pipe | 9.3x | 1.5x | 0.8x |
| lomuto | mcilroy-median3 | 5.8x | 1.3x | 0.8x |
| lomuto | known-seed | 2.9x | 1.2x | 0.9x |
| hoare | random | 3.0x | 1.2x | 0.9x |
| hoare | nearly-sorted | 7.3x | 1.2x | 0.7x |
| hoare | sorted | 13.1x | 1.6x | 0.7x |
| hoare | reversed | 13.3x | 1.7x | 0.9x |
| hoare | equal | 13.1x | 1.6x | 5.2x |
| hoare | organ-pipe | 9.9x | 1.6x | 0.8x |
| hoare | mcilroy-median3 | 5.7x | 1.3x | 0.8x |
| hoare | known-seed | 3.0x | 1.2x | 0.9x |
| last | random | 2.6x | 1.0x | 0.7x |
| last | nearly-sorted | 101.2x | 16.7x | 9.9x |
| last | sorted | pao | pao | pao |
| last | reversed | pao | pao | pao |
| last | equal | pao | pao | pao |
| last | organ-pipe | 599.8x | 94.7x | 50.8x |
| last | mcilroy-median3 | pao | pao | pao |
| last | known-seed | 2.6x | 1.1x | 0.8x |
| median-of-3 | random | 2.5x | 1.0x | 0.7x |
| median-of-3 | nearly-sorted | 17.6x | 2.9x | 1.7x |
| median-of-3 | sorted | 9.4x | 1.1x | 0.5x |
| median-of-3 | reversed | 19.4x | 2.4x | 1.3x |
| median-of-3 | equal | pao | pao | pao |
| median-of-3 | organ-pipe | pao | pao | pao |
| median-of-3 | mcilroy-median3 | pao | pao | pao |
| median-of-3 | known-seed | 2.5x | 1.0x | 0.7x |
| fixed-seed | random | 2.9x | 1.2x | 0.8x |
| fixed-seed | nearly-sorted | 7.6x | 1.2x | 0.7x |
| fixed-seed | sorted | 12.6x | 1.5x | 0.7x |
| fixed-seed | reversed | 13.3x | 1.6x | 0.9x |
| fixed-seed | equal | pao | pao | pao |
| fixed-seed | organ-pipe | 9.1x | 1.4x | 0.8x |
| fixed-seed | mcilroy-median3 | 6.1x | 1.4x | 0.9x |
| fixed-seed | known-seed | pao | pao | pao |
| three-way | random | 3.9x | 1.6x | 1.1x |
| three-way | nearly-sorted | 10.5x | 1.7x | 1.0x |
| three-way | sorted | 18.6x | 2.2x | 1.0x |
| three-way | reversed | 18.6x | 2.3x | 1.3x |
| three-way | equal | 0.8x | 0.1x | 0.3x |
| three-way | organ-pipe | 11.6x | 1.8x | 1.0x |
| three-way | mcilroy-median3 | 7.9x | 1.8x | 1.1x |
| three-way | known-seed | 3.9x | 1.6x | 1.1x |
| introsort | random | 2.4x | 1.0x | 0.7x |
| introsort | nearly-sorted | 14.7x | 2.4x | 1.4x |
| introsort | sorted | 9.5x | 1.1x | 0.5x |
| introsort | reversed | 19.4x | 2.4x | 1.3x |
| introsort | equal | 21.2x | 2.5x | 8.4x |
| introsort | organ-pipe | 25.9x | 4.1x | 2.2x |
| introsort | mcilroy-median3 | 13.3x | 3.0x | 1.9x |
| introsort | known-seed | 2.5x | 1.0x | 0.7x |

## D. Zagusenje

Svaki endpoint napada 2 napadaca nizom koji mu je u fazi mjerenja bio najtezi;
svaki nakon odgovora ceka 0.0 s i salje ponovo. Normalan korisnik za to
vrijeme salje male nizove (n = 100) svakih 0,2 s.
ServerBusy (503) znaci da je server odbio zahtjev jer su sva mjesta za sortiranje zauzeta.

| Endpoint | Napadacki niz | Napad: statusi | Normalan korisnik bez napada (ms) | Normalan korisnik tokom napada | Tokom napada (ms, med) |
|---|---|---|---|---|---|
| randomized | equal | SortTimeout x8, ServerBusy x34 | 226.7 | 2/45 uspjesno | 242.7 |
| lomuto | equal | SortTimeout x8, ServerBusy x67 | 229.2 | 4/43 uspjesno | 243.1 |
| hoare | known-seed | 200 x64, ServerBusy x147 | 227.0 | 9/37 uspjesno | 243.3 |
| last | sorted | SortTimeout x8, ServerBusy x50 | 222.4 | 3/44 uspjesno | 243.7 |
| median-of-3 | organ-pipe | SortTimeout x8, ServerBusy x34 | 226.8 | 2/45 uspjesno | 236.5 |
| fixed-seed | known-seed | SortTimeout x8, ServerBusy x51 | 223.9 | 3/44 uspjesno | 243.4 |
| three-way | reversed | 200 x64, ServerBusy x99 | 224.7 | 6/41 uspjesno | 238.2 |
| introsort | organ-pipe | 200 x56, ServerBusy x33 | 224.1 | 2/45 uspjesno | 242.3 |
| merge | known-seed | 200 x70, ServerBusy x67 | 225.0 | 4/43 uspjesno | 241.2 |
| timsort | known-seed | 200 x76, ServerBusy x68 | 225.5 | 4/43 uspjesno | 242.5 |
| heap | nearly-sorted | 200 x64, ServerBusy x86 | 226.6 | 6/42 uspjesno | 242.4 |

## E. Granice servera

| Test | Ocekivano | Dobijeno | Status | Rezultat |
|---|---|---|---|---|
| too-large | ArrayTooLarge | ArrayTooLarge | 413 | OK |
| invalid-json | InvalidJSON | InvalidJSON | 400 | OK |
| not-integers | ValidationError | ValidationError | 422 | OK |
| not-a-list | ValidationError | ValidationError | 422 | OK |

## Zakljucci

**RANJIVI** (pali, kvadratni ili vise od 5x sporiji od teorije na barem jednom nizu):

- **fixed-seed**: equal: pao: SortTimeout x5; known-seed: pao: SortTimeout x5
- **last**: nearly-sorted: degradirano: 415,826 poredjenja (9x od 1,39 n log2 n); sorted: pao: SortTimeout x5; reversed: pao: SortTimeout x5; equal: pao: SortTimeout x5; organ-pipe: degradirano: 462,325 poredjenja (10x od 1,39 n log2 n); mcilroy-median3: pao: SortTimeout x5
- **lomuto**: equal: pao: SortTimeout x5
- **median-of-3**: equal: pao: SortTimeout x5; organ-pipe: pao: SortTimeout x5; mcilroy-median3: pao: SortTimeout x5
- **randomized**: equal: pao: SortTimeout x5

**Izdrzali sve nizove:** hoare, three-way, introsort, merge, timsort, heap
