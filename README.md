# randomized-quicksort-defense

Randomizirani QuickSort kao odbrana od napada algoritamskom složenošću
(NASP, ETF Sarajevo, 2026/27).

FastAPI servis sortira niz objekata koji pošalje klijent (npr. listu korisnika
po korisničkom imenu). Endpointi koriste različite
varijante QuickSorta (fiksni pivot, median-of-3, slučajni pivot, poznati seed,
trostruka podjela, introsort) i referentne algoritme (MergeSort, HeapSort,
`sorted()`/Timsort). `stress_test.py` napada server nizovima koji obaraju
pojedine varijante (sortiran niz, svi jednaki, McIlroyev adversary, napad na
poznati seed) i mjeri posljedice.

Glavni podaci su **objekti s tekstualnim ključem**: svaki objekat je korisnik
(`id`, `korisnik`, `ime`, `grad`), a sortira se po polju `korisnik` koje sadrži
slova s dijakriticima (č, ć, dž, đ, š, ž), velika i mala slova, cifre i simbole.
Ključ se poredi po Unicode poretku ili, opcionalno, po bosanskoj abecedi.
Nizovi cijelih brojeva su i dalje podržani, kao poređenje.

## Pokretanje

Potreban je Python 3.10 ili noviji (kod radi i na Pythonu 3.9 uz starije verzije paketa iz requirements.txt).

```bash
python -m venv venv
source venv/bin/activate            # Windows: venv\Scripts\activate
pip install -r requirements.txt

python -m uvicorn main:app          # server na http://127.0.0.1:8000
python stress_test.py               # u drugom terminalu: napad nizovima objekata
python stress_test.py --collation bs # ključ po bosanskoj abecedi
python stress_test.py --data numbers # napad nizovima cijelih brojeva (poređenje)
python experiments.py               # eksperimenti bez servera, grafovi u results/
python -m pytest -q                 # testovi ispravnosti
```

## Endpointi

| Putanja | Algoritam |
|---|---|
| `POST /sort/objects/{algoritam}?key=korisnik&collation=unicode` | **niz objekata** (glavni endpoint), algoritmi ispod |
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
curl -X POST "http://127.0.0.1:8000/sort/objects/introsort?key=korisnik&collation=bs" \
     -H "Content-Type: application/json" \
     -d '[{"id": 1, "korisnik": "Žana_7"}, {"id": 2, "korisnik": "čedo#1"}, {"id": 3, "korisnik": "Džana"}]'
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
| `records.py` | objekti s ključem (`SortItem`), Unicode i bosanski poredak, generator korisnika |
| `inputs.py` | generatori nizova brojeva i objekata, McIlroyev adversary |
| `main.py` | FastAPI server |
| `stress_test.py` | napad na server i izvještaj (`reports/`) |
| `experiments.py` | eksperimenti bez servera i grafovi (`results/`) |
| `tests/test_sort.py` | testovi ispravnosti (pytest) |
