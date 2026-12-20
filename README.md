# randomized-quicksort-defense

Randomizirani QuickSort kao odbrana od napada algoritamskom složenošću
(NASP, ETF Sarajevo, 2026/27).

FastAPI servis sortira niz objekata koji pošalje klijent, npr. listu fajlova,
programa ili pojmova po nazivu. Endpointi koriste različite varijante QuickSorta
(fiksni pivot, median-of-3, slučajni pivot, poznati seed, trostruka podjela,
introsort) i referentne algoritme (MergeSort, HeapSort, `sorted()`/Timsort).
`stress_test.py` napada server nizovima koji obaraju pojedine varijante
(sortiran niz, svi jednaki, McIlroyev adversary, napad na poznati seed) i mjeri
posljedice.

## Skup podataka

Glavni podaci su **objekti iz stvarnog skupa** `data/realni_skup.csv`
(9.960 različitih naziva; napravio ga je `dataset.py` iz javno dostupnih izvora
na macOS/Unix sistemu): riječi iz rječnika (6.000), nazivi programa i stranica
uputstava (2.090, npr. `c++filt`, `crc325.34`, `4ccconv.1`), lična imena (1.272),
nazivi sistemskih biblioteka (305) i lokalizacija (293, npr. `af_ZA.ISO8859-1`).
Nazivi miješaju tekst, cifre i znakove. Svaki objekat je
`{"id": …, "naziv": …, "kategorija": …}` i sortira se po polju `naziv`.

Napadački nizovi (sortiran, svi jednaki, McIlroy, poznati seed …) prave se od
stvarnih naziva tako da imaju traženi poredak. Pomoćni, generisani skup
(korisnička imena sa č, ć, dž, đ, š, ž, ciframa i simbolima) bira se opcijom
`--keys synthetic`. Ključ se poredi po Unicode poretku ili, opcionalno, po
bosanskoj abecedi (`collation=bs`). Nizovi cijelih brojeva su i dalje podržani,
kao poređenje.

## Pokretanje

Potreban je Python 3.9 ili noviji. Mjerenja su rađena na macOS 26.7.3 s Pythonom 3.9.6 i verzijama paketa iz `requirements.txt`.

```bash
python -m venv venv
source venv/bin/activate            # Windows: venv\Scripts\activate
pip install -r requirements.txt

python -m uvicorn main:app          # server na http://127.0.0.1:8000
python stress_test.py               # u drugom terminalu: napad nizovima objekata
python stress_test.py --collation bs # ključ po bosanskoj abecedi
python stress_test.py --keys synthetic # generisana korisnička imena umjesto stvarnih naziva
python stress_test.py --data numbers # napad nizovima cijelih brojeva (poređenje)
python experiments.py               # eksperimenti bez servera, grafovi u results/
python -m pytest -q                 # testovi ispravnosti
```

## Endpointi

| Putanja | Algoritam |
|---|---|
| `POST /sort/objects/{algoritam}?key=naziv&collation=unicode` | **niz objekata** (glavni endpoint), algoritmi ispod |
| `POST /sort/randomized` | QS-Random, jednostavna verzija (nove liste) |
| `POST /sort/randomized/lomuto` | QS-Random, Lomuto podjela |
| `POST /sort/randomized/hoare` | QS-Random, Hoare podjela |
| `POST /sort/last` | QS-last (pivot je zadnji element) |
| `POST /sort/median-of-3` | QS-median-of-3 |
| `POST /sort/randomized/fixed-seed` | QS-Random s fiksnim (poznatim) seedom |
| `POST /sort/randomized/three-way` | QS-Random s trostrukom podjelom |
| `POST /sort/introsort` | Introsort (QuickSort + HeapSort kad dubina pređe 2·log₂ n) |
| `POST /sort/reference/{merge,heap,timsort}` | referentni algoritmi |

Body za objekte je JSON niz objekata koji imaju polje `key` (tekst do 100 znakova
ili cijeli broj; najviše 3000 objekata, 1 MB), ili niz tekstova.
`algoritam` je jedno od: `randomized`, `lomuto`, `hoare`, `last`, `median`,
`fixed-seed`, `three-way`, `introsort`, `merge`, `heap`, `timsort`.
`collation` je `unicode` (poredak po Unicode kodu znaka) ili `bs` (bosanska
abeceda: a b c č ć d dž đ e … z ž, velika i mala slova ista, cifre prije slova).
Body za ostale endpointe je JSON niz cijelih brojeva (najviše 3000 elemenata, 64 KB).

```bash
curl -X POST "http://127.0.0.1:8000/sort/objects/introsort?key=naziv" \
     -H "Content-Type: application/json" \
     -d '[{"id": 1, "naziv": "crc325.34"}, {"id": 2, "naziv": "Epicurean"}, {"id": 3, "naziv": "af_ZA.ISO8859-1"}]'
```

Odgovor sadrži sortirane objekte i metrike: vrijeme, broj poređenja, zamjena,
particija, najveću dubinu rekurzije i najveću zauzetu memoriju.

## Zaštite servera

Ograničena veličina tijela zahtjeva i broj elemenata, sortiranje u zasebnom
procesu s vremenskim limitom 3 s i ograničenom memorijom, najviše 2 sortiranja
istovremeno (ostali dobijaju 503). Napad se izvodi isključivo na vlastitom
serveru (localhost).

## Struktura

| Fajl | Sadržaj |
|---|---|
| `algorithms.py` | sve varijante sortiranja i brojanje metrika |
| `dataset.py`, `data/realni_skup.csv` | stvarni skup podataka (9.960 naziva) |
| `records.py` | objekti s ključem (`SortItem`), Unicode i bosanski poredak |
| `inputs.py` | generatori nizova brojeva i objekata, McIlroyev adversary |
| `main.py` | FastAPI server |
| `stress_test.py` | napad na server i izvještaj (`reports/`) |
| `results/server/` | sačuvana mjerenja servera iz izvještaja (MD, CSV, JSON) |
| `experiments.py` | eksperimenti bez servera i grafovi (`results/`) |
| `tests/test_sort.py` | testovi ispravnosti (pytest) |
