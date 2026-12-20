# Izvjestaj: stress test sort endpointa

- Vrijeme: 2026-12-15 21:15:12
- Server: http://127.0.0.1:8000
- Velicina niza: n = 3000; zahtjeva po kombinaciji: 1; zagusenje: 10.0 s po endpointu, 2 napadaca, pauza 1.0 s
- Seed za slucajne nizove: 2026
- Podaci: brojevi
- Server ziv nakon testa: DA

Server ms je vrijeme samog sortiranja (`execution_time_ms`); klijent ms ukljucuje mrezu,
pokretanje procesa na serveru i cekanje. Metrike su prosjek uspjesnih zahtjeva.

## A. Rekurzivni algoritmi

| Endpoint | Niz | Uspjeh | Server ms (med) | Server ms (p95) | Klijent ms | Poredjenja | Zamjene | Particije | Dubina | Memorija (B) | Greske |
|---|---|---|---|---|---|---|---|---|---|---|---|
| randomized | random | 1/1 | 24.91 | 24.91 | 256.3 | 40,060 | 0 | 1,999 | 25 | 207,252 | - |
| randomized | nearly-sorted | 1/1 | 24.79 | 24.79 | 259.1 | 39,344 | 0 | 1,990 | 24 | 221,281 | - |
| randomized | sorted | 1/1 | 24.22 | 24.22 | 266.7 | 38,397 | 0 | 2,007 | 26 | 191,405 | - |
| randomized | reversed | 1/1 | 23.29 | 23.29 | 257.6 | 36,398 | 0 | 1,995 | 23 | 166,697 | - |
| randomized | equal | 0/1 | n/a | n/a | 3,007.3 | n/a | n/a | n/a | n/a | n/a | SortTimeout x1 |
| randomized | organ-pipe | 1/1 | 23.56 | 23.56 | 254.3 | 38,750 | 0 | 1,757 | 27 | 199,389 | - |
| randomized | mcilroy-median3 | 1/1 | 23.62 | 23.62 | 249.4 | 36,426 | 0 | 1,998 | 25 | 195,897 | - |
| randomized | known-seed | 1/1 | 25.02 | 25.02 | 250.6 | 39,677 | 0 | 1,989 | 26 | 244,693 | - |
| lomuto | random | 1/1 | 44.00 | 44.00 | 270.9 | 39,568 | 19,248 | 2,011 | 26 | 19,170 | - |
| lomuto | nearly-sorted | 1/1 | 38.26 | 38.26 | 288.5 | 37,668 | 7,958 | 2,000 | 26 | 19,394 | - |
| lomuto | sorted | 1/1 | 36.83 | 36.83 | 262.6 | 37,932 | 3,028 | 1,982 | 27 | 20,018 | - |
| lomuto | reversed | 1/1 | 41.90 | 41.90 | 267.7 | 38,829 | 14,516 | 1,987 | 26 | 19,394 | - |
| lomuto | equal | 0/1 | n/a | n/a | 3,006.9 | n/a | n/a | n/a | n/a | n/a | SortTimeout x1 |
| lomuto | organ-pipe | 1/1 | 40.73 | 40.73 | 268.1 | 38,001 | 17,165 | 1,754 | 25 | 18,434 | - |
| lomuto | mcilroy-median3 | 1/1 | 42.77 | 42.77 | 266.0 | 37,707 | 18,555 | 2,027 | 23 | 17,410 | - |
| lomuto | known-seed | 1/1 | 43.26 | 43.26 | 268.3 | 39,539 | 19,292 | 2,000 | 25 | 18,462 | - |
| hoare | random | 1/1 | 44.82 | 44.82 | 269.7 | 50,577 | 10,293 | 2,999 | 29 | 20,121 | - |
| hoare | nearly-sorted | 1/1 | 40.35 | 40.35 | 265.2 | 49,638 | 4,314 | 2,999 | 26 | 18,333 | - |
| hoare | sorted | 1/1 | 40.96 | 40.96 | 264.5 | 50,348 | 4,246 | 2,999 | 30 | 20,801 | - |
| hoare | reversed | 1/1 | 41.78 | 41.78 | 268.1 | 48,927 | 5,808 | 2,999 | 25 | 17,821 | - |
| hoare | equal | 1/1 | 41.88 | 41.88 | 266.9 | 39,654 | 18,893 | 2,999 | 13 | 10,837 | - |
| hoare | organ-pipe | 1/1 | 43.59 | 43.59 | 269.6 | 49,105 | 11,472 | 2,999 | 33 | 21,805 | - |
| hoare | mcilroy-median3 | 1/1 | 42.88 | 42.88 | 266.2 | 49,281 | 8,417 | 2,999 | 25 | 17,709 | - |
| hoare | known-seed | 1/1 | 44.43 | 44.43 | 268.4 | 50,881 | 10,356 | 2,999 | 28 | 19,413 | - |
| last | random | 1/1 | 38.65 | 38.65 | 263.3 | 38,734 | 16,537 | 2,001 | 26 | 17,481 | - |
| last | nearly-sorted | 1/1 | 568.71 | 568.71 | 793.9 | 415,826 | 6,982 | 2,265 | 247 | 155,385 | - |
| last | sorted | 0/1 | n/a | n/a | 3,007.1 | n/a | n/a | n/a | n/a | n/a | SortTimeout x1 |
| last | reversed | 0/1 | n/a | n/a | 3,007.0 | n/a | n/a | n/a | n/a | n/a | SortTimeout x1 |
| last | equal | 0/1 | n/a | n/a | 3,007.0 | n/a | n/a | n/a | n/a | n/a | SortTimeout x1 |
| last | organ-pipe | 1/1 | 2,650.09 | 2,650.09 | 2,874.5 | 462,325 | 430,439 | 1,502 | 523 | 334,441 | - |
| last | mcilroy-median3 | 0/1 | n/a | n/a | 3,007.0 | n/a | n/a | n/a | n/a | n/a | SortTimeout x1 |
| last | known-seed | 1/1 | 38.20 | 38.20 | 260.9 | 40,363 | 15,936 | 1,998 | 27 | 18,105 | - |
| median-of-3 | random | 1/1 | 35.43 | 35.43 | 258.1 | 37,903 | 16,870 | 1,726 | 19 | 14,334 | - |
| median-of-3 | nearly-sorted | 1/1 | 95.47 | 95.47 | 319.2 | 123,568 | 9,604 | 1,673 | 93 | 61,354 | - |
| median-of-3 | sorted | 1/1 | 29.14 | 29.14 | 252.4 | 32,869 | 3,952 | 1,976 | 12 | 9,714 | - |
| median-of-3 | reversed | 1/1 | 59.92 | 59.92 | 284.0 | 58,957 | 34,572 | 1,659 | 26 | 18,814 | - |
| median-of-3 | equal | 0/1 | n/a | n/a | 3,008.3 | n/a | n/a | n/a | n/a | n/a | SortTimeout x1 |
| median-of-3 | organ-pipe | 0/1 | n/a | n/a | 3,007.8 | n/a | n/a | n/a | n/a | n/a | SortTimeout x1 |
| median-of-3 | mcilroy-median3 | 0/1 | n/a | n/a | 3,007.4 | n/a | n/a | n/a | n/a | n/a | SortTimeout x1 |
| median-of-3 | known-seed | 1/1 | 37.15 | 37.15 | 260.9 | 38,040 | 18,154 | 1,714 | 20 | 14,994 | - |
| fixed-seed | random | 1/1 | 42.26 | 42.26 | 266.2 | 38,727 | 18,215 | 1,993 | 24 | 19,664 | - |
| fixed-seed | nearly-sorted | 1/1 | 41.69 | 41.69 | 266.1 | 40,915 | 10,202 | 1,992 | 30 | 22,976 | - |
| fixed-seed | sorted | 1/1 | 39.17 | 39.17 | 263.6 | 40,622 | 2,916 | 2,011 | 27 | 21,292 | - |
| fixed-seed | reversed | 1/1 | 41.11 | 41.11 | 264.2 | 39,687 | 13,228 | 1,998 | 27 | 21,208 | - |
| fixed-seed | equal | 0/1 | n/a | n/a | 3,007.0 | n/a | n/a | n/a | n/a | n/a | SortTimeout x1 |
| fixed-seed | organ-pipe | 1/1 | 39.03 | 39.03 | 261.8 | 37,444 | 15,461 | 1,745 | 25 | 20,188 | - |
| fixed-seed | mcilroy-median3 | 1/1 | 44.10 | 44.10 | 265.8 | 39,127 | 19,959 | 1,998 | 24 | 19,608 | - |
| fixed-seed | known-seed | 0/1 | n/a | n/a | 3,007.1 | n/a | n/a | n/a | n/a | n/a | SortTimeout x1 |
| three-way | random | 1/1 | 57.91 | 57.91 | 283.7 | 57,308 | 40,188 | 1,996 | 25 | 18,509 | - |
| three-way | nearly-sorted | 1/1 | 56.24 | 56.24 | 278.5 | 57,221 | 38,500 | 2,002 | 30 | 21,769 | - |
| three-way | sorted | 1/1 | 70.38 | 70.38 | 294.2 | 76,179 | 47,688 | 2,018 | 35 | 24,749 | - |
| three-way | reversed | 1/1 | 55.67 | 55.67 | 276.5 | 56,096 | 38,790 | 1,990 | 25 | 18,593 | - |
| three-way | equal | 1/1 | 2.49 | 2.49 | 225.0 | 5,998 | 1 | 1 | 2 | 3,440 | - |
| three-way | organ-pipe | 1/1 | 49.39 | 49.39 | 272.3 | 52,674 | 34,706 | 1,500 | 24 | 17,689 | - |
| three-way | mcilroy-median3 | 1/1 | 57.44 | 57.44 | 280.0 | 59,062 | 39,567 | 2,009 | 25 | 18,537 | - |
| three-way | known-seed | 1/1 | 56.47 | 56.47 | 278.5 | 56,840 | 38,812 | 2,007 | 26 | 18,909 | - |
| introsort | random | 1/1 | 36.15 | 36.15 | 257.6 | 37,903 | 16,870 | 1,726 | 19 | 14,007 | - |
| introsort | nearly-sorted | 1/1 | 79.73 | 79.73 | 301.3 | 91,381 | 22,596 | 423 | 23 | 17,077 | - |
| introsort | sorted | 1/1 | 30.17 | 30.17 | 253.1 | 32,869 | 3,952 | 1,976 | 12 | 9,779 | - |
| introsort | reversed | 1/1 | 59.23 | 59.23 | 284.4 | 58,772 | 34,578 | 1,532 | 23 | 17,531 | - |
| introsort | equal | 1/1 | 66.19 | 66.19 | 289.0 | 74,741 | 2,999 | 22 | 23 | 16,993 | - |
| introsort | organ-pipe | 1/1 | 120.61 | 120.61 | 344.3 | 101,456 | 56,319 | 155 | 23 | 16,685 | - |
| introsort | mcilroy-median3 | 1/1 | 96.65 | 96.65 | 319.2 | 124,005 | 30,853 | 22 | 23 | 15,817 | - |
| introsort | known-seed | 1/1 | 37.10 | 37.10 | 263.0 | 38,040 | 18,154 | 1,714 | 20 | 14,527 | - |
| merge | random | 1/1 | 35.89 | 35.89 | 257.6 | 30,860 | n/a | n/a | 13 | 31,862 | - |
| merge | nearly-sorted | 1/1 | 32.41 | 32.41 | 254.6 | 25,956 | n/a | n/a | 13 | 32,462 | - |
| merge | sorted | 1/1 | 25.87 | 25.87 | 249.2 | 18,076 | n/a | n/a | 13 | 55,826 | - |
| merge | reversed | 1/1 | 24.83 | 24.83 | 246.8 | 16,828 | n/a | n/a | 13 | 55,826 | - |
| merge | equal | 1/1 | 26.12 | 26.12 | 250.0 | 18,076 | n/a | n/a | 13 | 55,826 | - |
| merge | organ-pipe | 1/1 | 27.09 | 27.09 | 250.0 | 18,951 | n/a | n/a | 13 | 31,882 | - |
| merge | mcilroy-median3 | 1/1 | 32.04 | 32.04 | 254.1 | 25,635 | n/a | n/a | 13 | 31,882 | - |
| merge | known-seed | 1/1 | 35.95 | 35.95 | 258.1 | 30,924 | n/a | n/a | 13 | 31,862 | - |

## B. Nerekurzivni algoritmi (sorted/Timsort, HeapSort)

Particije i dubina rekurzije za njih nemaju smisla (server vraca null), pa su izostavljene.

| Endpoint | Niz | Uspjeh | Server ms (med) | Server ms (p95) | Klijent ms | Poredjenja | Zamjene | Memorija (B) | Greske |
|---|---|---|---|---|---|---|---|---|---|
| timsort | random | 1/1 | 15.11 | 15.11 | 236.9 | 30,716 | n/a | 222,336 | - |
| timsort | nearly-sorted | 1/1 | 5.25 | 5.25 | 227.0 | 8,286 | n/a | 222,336 | - |
| timsort | sorted | 1/1 | 3.02 | 3.02 | 224.7 | 2,999 | n/a | 222,336 | - |
| timsort | reversed | 1/1 | 3.06 | 3.06 | 225.7 | 2,999 | n/a | 222,336 | - |
| timsort | equal | 1/1 | 3.06 | 3.06 | 226.0 | 2,999 | n/a | 222,336 | - |
| timsort | organ-pipe | 1/1 | 4.27 | 4.27 | 227.0 | 5,998 | n/a | 222,336 | - |
| timsort | mcilroy-median3 | 1/1 | 7.21 | 7.21 | 231.1 | 13,114 | n/a | 222,336 | - |
| timsort | known-seed | 1/1 | 14.84 | 14.84 | 238.4 | 30,694 | n/a | 222,336 | - |
| heap | random | 1/1 | 50.80 | 50.80 | 273.3 | 60,171 | 32,050 | 2,285 | - |
| heap | nearly-sorted | 1/1 | 56.01 | 56.01 | 279.4 | 62,839 | 34,154 | 2,285 | - |
| heap | sorted | 1/1 | 54.67 | 54.67 | 276.5 | 62,875 | 34,252 | 2,285 | - |
| heap | reversed | 1/1 | 45.64 | 45.64 | 267.7 | 57,537 | 29,750 | 2,285 | - |
| heap | equal | 1/1 | 7.78 | 7.78 | 229.4 | 8,994 | 2,999 | 2,229 | - |
| heap | organ-pipe | 1/1 | 50.83 | 50.83 | 273.3 | 61,093 | 32,333 | 2,285 | - |
| heap | mcilroy-median3 | 1/1 | 49.46 | 49.46 | 272.6 | 59,545 | 31,355 | 2,285 | - |
| heap | known-seed | 1/1 | 51.00 | 51.00 | 273.0 | 60,182 | 32,048 | 2,285 | - |

## C. Poredjenje s referentnim algoritmima

Omjer medijana serverskog vremena. 2.0x znaci dva puta sporiji od referentnog, 0.5x dva puta brzi.
Napomena: Timsort broji poredjenja kroz Python omotac, pa je njegovo vrijeme vece od stvarnog `sorted()`.

| Endpoint | Niz | vs timsort | vs merge | vs heap |
|---|---|---|---|---|
| randomized | random | 1.6x | 0.7x | 0.5x |
| randomized | nearly-sorted | 4.7x | 0.8x | 0.4x |
| randomized | sorted | 8.0x | 0.9x | 0.4x |
| randomized | reversed | 7.6x | 0.9x | 0.5x |
| randomized | equal | pao | pao | pao |
| randomized | organ-pipe | 5.5x | 0.9x | 0.5x |
| randomized | mcilroy-median3 | 3.3x | 0.7x | 0.5x |
| randomized | known-seed | 1.7x | 0.7x | 0.5x |
| lomuto | random | 2.9x | 1.2x | 0.9x |
| lomuto | nearly-sorted | 7.3x | 1.2x | 0.7x |
| lomuto | sorted | 12.2x | 1.4x | 0.7x |
| lomuto | reversed | 13.7x | 1.7x | 0.9x |
| lomuto | equal | pao | pao | pao |
| lomuto | organ-pipe | 9.5x | 1.5x | 0.8x |
| lomuto | mcilroy-median3 | 5.9x | 1.3x | 0.9x |
| lomuto | known-seed | 2.9x | 1.2x | 0.8x |
| hoare | random | 3.0x | 1.2x | 0.9x |
| hoare | nearly-sorted | 7.7x | 1.2x | 0.7x |
| hoare | sorted | 13.5x | 1.6x | 0.7x |
| hoare | reversed | 13.6x | 1.7x | 0.9x |
| hoare | equal | 13.7x | 1.6x | 5.4x |
| hoare | organ-pipe | 10.2x | 1.6x | 0.9x |
| hoare | mcilroy-median3 | 5.9x | 1.3x | 0.9x |
| hoare | known-seed | 3.0x | 1.2x | 0.9x |
| last | random | 2.6x | 1.1x | 0.8x |
| last | nearly-sorted | 108.4x | 17.5x | 10.2x |
| last | sorted | pao | pao | pao |
| last | reversed | pao | pao | pao |
| last | equal | pao | pao | pao |
| last | organ-pipe | 620.3x | 97.8x | 52.1x |
| last | mcilroy-median3 | pao | pao | pao |
| last | known-seed | 2.6x | 1.1x | 0.7x |
| median-of-3 | random | 2.3x | 1.0x | 0.7x |
| median-of-3 | nearly-sorted | 18.2x | 2.9x | 1.7x |
| median-of-3 | sorted | 9.6x | 1.1x | 0.5x |
| median-of-3 | reversed | 19.6x | 2.4x | 1.3x |
| median-of-3 | equal | pao | pao | pao |
| median-of-3 | organ-pipe | pao | pao | pao |
| median-of-3 | mcilroy-median3 | pao | pao | pao |
| median-of-3 | known-seed | 2.5x | 1.0x | 0.7x |
| fixed-seed | random | 2.8x | 1.2x | 0.8x |
| fixed-seed | nearly-sorted | 7.9x | 1.3x | 0.7x |
| fixed-seed | sorted | 13.0x | 1.5x | 0.7x |
| fixed-seed | reversed | 13.4x | 1.7x | 0.9x |
| fixed-seed | equal | pao | pao | pao |
| fixed-seed | organ-pipe | 9.1x | 1.4x | 0.8x |
| fixed-seed | mcilroy-median3 | 6.1x | 1.4x | 0.9x |
| fixed-seed | known-seed | pao | pao | pao |
| three-way | random | 3.8x | 1.6x | 1.1x |
| three-way | nearly-sorted | 10.7x | 1.7x | 1.0x |
| three-way | sorted | 23.3x | 2.7x | 1.3x |
| three-way | reversed | 18.2x | 2.2x | 1.2x |
| three-way | equal | 0.8x | 0.1x | 0.3x |
| three-way | organ-pipe | 11.6x | 1.8x | 1.0x |
| three-way | mcilroy-median3 | 8.0x | 1.8x | 1.2x |
| three-way | known-seed | 3.8x | 1.6x | 1.1x |
| introsort | random | 2.4x | 1.0x | 0.7x |
| introsort | nearly-sorted | 15.2x | 2.5x | 1.4x |
| introsort | sorted | 10.0x | 1.2x | 0.6x |
| introsort | reversed | 19.3x | 2.4x | 1.3x |
| introsort | equal | 21.6x | 2.5x | 8.5x |
| introsort | organ-pipe | 28.2x | 4.5x | 2.4x |
| introsort | mcilroy-median3 | 13.4x | 3.0x | 2.0x |
| introsort | known-seed | 2.5x | 1.0x | 0.7x |

## D. Zagusenje

Svaki endpoint napada 2 napadaca nizom koji mu je u fazi mjerenja bio najtezi;
svaki nakon odgovora ceka 1.0 s i salje ponovo. Normalan korisnik za to
vrijeme salje male nizove (n = 100) svakih 0,2 s.
ServerBusy (503) znaci da je server odbio zahtjev jer su sva mjesta za sortiranje zauzeta.

| Endpoint | Napadacki niz | Napad: statusi | Normalan korisnik bez napada (ms) | Normalan korisnik tokom napada | Tokom napada (ms, med) |
|---|---|---|---|---|---|
| randomized | equal | SortTimeout x5, ServerBusy x3 | 241.2 | 17/31 uspjesno | 232.5 |
| lomuto | equal | SortTimeout x5, ServerBusy x3 | 228.9 | 17/31 uspjesno | 233.2 |
| hoare | random | 200 x13, ServerBusy x5 | 225.4 | 22/23 uspjesno | 251.3 |
| last | sorted | SortTimeout x4, ServerBusy x4 | 232.6 | 14/32 uspjesno | 235.6 |
| median-of-3 | equal | SortTimeout x5, ServerBusy x5 | 220.0 | 19/28 uspjesno | 229.3 |
| fixed-seed | known-seed | SortTimeout x5, ServerBusy x5 | 223.6 | 19/28 uspjesno | 229.3 |
| three-way | sorted | 200 x14, ServerBusy x4 | 224.5 | 22/23 uspjesno | 243.3 |
| introsort | organ-pipe | 200 x11, ServerBusy x7 | 223.8 | 23/24 uspjesno | 250.6 |
| merge | known-seed | 200 x14, ServerBusy x4 | 220.1 | 22/24 uspjesno | 247.5 |
| timsort | random | 200 x14, ServerBusy x4 | 219.6 | 22/23 uspjesno | 249.6 |
| heap | nearly-sorted | 200 x14, ServerBusy x3 | 225.6 | 22/23 uspjesno | 245.6 |

## E. Granice servera

| Test | Ocekivano | Dobijeno | Status | Rezultat |
|---|---|---|---|---|
| too-large | ArrayTooLarge | ArrayTooLarge | 413 | OK |
| invalid-json | InvalidJSON | InvalidJSON | 400 | OK |
| not-integers | ValidationError | ValidationError | 422 | OK |
| not-a-list | ValidationError | ValidationError | 422 | OK |

## Zakljucci

**RANJIVI** (pali, kvadratni ili vise od 5x sporiji od teorije na barem jednom nizu):

- **fixed-seed**: equal: pao: SortTimeout x1; known-seed: pao: SortTimeout x1
- **last**: nearly-sorted: degradirano: 415,826 poredjenja (9x od 1,39 n log2 n); sorted: pao: SortTimeout x1; reversed: pao: SortTimeout x1; equal: pao: SortTimeout x1; organ-pipe: degradirano: 462,325 poredjenja (10x od 1,39 n log2 n); mcilroy-median3: pao: SortTimeout x1
- **lomuto**: equal: pao: SortTimeout x1
- **median-of-3**: equal: pao: SortTimeout x1; organ-pipe: pao: SortTimeout x1; mcilroy-median3: pao: SortTimeout x1
- **randomized**: equal: pao: SortTimeout x1

**Izdrzali sve nizove:** hoare, three-way, introsort, merge, timsort, heap
