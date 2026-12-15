"""Sortiranje objekata (zapisa) po tekstualnom ili brojnom kljucu.

Algoritmi iz algorithms.py porede elemente samo operatorima <, <=, > i >=,
pa rade za bilo koji tip koji ima totalni poredak. Ovaj modul pravi omotac
SortItem oko jednog objekta: poredi se samo kljuc, a objekat putuje uz njega.

Dva nacina poredjenja tekstualnog kljuca (collation):
  - "unicode": Python poredak po Unicode kodu znaka (brz, ali npr. 'Z' < 'a',
    a 'č' dolazi tek iza 'z');
  - "bs": bosanska abeceda (a b c č ć d dž đ e f g h i j k l lj m n nj o p r s
    š t u v z ž), velika i mala slova su ista, cifre prije slova, ostali znakovi
    prije cifara; kad su dva kljuca jednaka po abecedi, odlucuje Unicode poredak.
"""
from __future__ import annotations

import random
import string
from typing import Any, Callable

# ---------------------------------------------------------------- abeceda

BS_ABECEDA = ["a", "b", "c", "č", "ć", "d", "dž", "đ", "e", "f", "g", "h", "i", "j", "k",
              "l", "lj", "m", "n", "nj", "o", "p", "r", "s", "š", "t", "u", "v", "z", "ž"]
_RANG = {slovo: i for i, slovo in enumerate(BS_ABECEDA)}
_DIGRAFI = ("dž", "lj", "nj")
# Klase znakova: 0 = razmak i interpunkcija/simboli, 1 = cifre, 2 = slova abecede,
# 3 = slova izvan bosanske abecede (q, w, x, y i ostala), poredjana po Unicode kodu.
_SIMBOL, _CIFRA, _SLOVO, _STRANO = 0, 1, 2, 3


def bs_kljuc(tekst: str) -> tuple:
    """Kljuc za poredjenje po bosanskoj abecedi.

    Vraca (niz rangova, originalni tekst). Digrafi dž, lj i nj se citaju kao
    jedno slovo. Ogranicenje: u rijecima kao "nadživjeti" d i ž su dva slova,
    a funkcija ih cita kao digraf (to se ne moze znati bez rjecnika).
    """
    mala = tekst.lower()
    rangovi = []
    i = 0
    while i < len(mala):
        dvoslov = mala[i:i + 2]
        if dvoslov in _DIGRAFI:
            rangovi.append((_SLOVO, _RANG[dvoslov]))
            i += 2
            continue
        znak = mala[i]
        if znak in _RANG:
            rangovi.append((_SLOVO, _RANG[znak]))
        elif znak.isdigit():
            rangovi.append((_CIFRA, ord(znak)))
        elif znak.isalpha():
            rangovi.append((_STRANO, ord(znak)))
        else:
            rangovi.append((_SIMBOL, ord(znak)))
        i += 1
    return (tuple(rangovi), tekst)


COLLATIONS: dict[str, Callable[[Any], Any]] = {
    "unicode": lambda kljuc: kljuc,
    "bs": lambda kljuc: bs_kljuc(kljuc) if isinstance(kljuc, str) else kljuc,
}


# ---------------------------------------------------------------- omotac

class SortItem:
    """Jedan objekat u nizu za sortiranje; poredi se samo po kljucu.

    Kljuc za poredjenje (npr. bs_kljuc) racuna se jednom, pri pravljenju
    omotaca, a ne pri svakom poredjenju.
    """
    __slots__ = ("cmp", "obj")

    def __init__(self, cmp: Any, obj: Any) -> None:
        self.cmp = cmp
        self.obj = obj

    def __lt__(self, other: "SortItem") -> bool:
        return self.cmp < other.cmp

    def __le__(self, other: "SortItem") -> bool:
        return self.cmp <= other.cmp

    def __gt__(self, other: "SortItem") -> bool:
        return self.cmp > other.cmp

    def __ge__(self, other: "SortItem") -> bool:
        return self.cmp >= other.cmp

    def __eq__(self, other: object) -> bool:
        return isinstance(other, SortItem) and self.cmp == other.cmp

    __hash__ = None  # promjenljiv objekat, ne koristi se kao kljuc u dict-u

    def __repr__(self) -> str:
        return f"SortItem({self.obj!r})"


def wrap(objects: list, key: str | None, collation: str = "unicode") -> list[SortItem]:
    """Pretvara listu objekata (dict) ili tekstova u SortItem omotace.

    key = ime polja po kojem se sortira; None znaci da su elementi sami kljucevi.
    """
    to_cmp = COLLATIONS[collation]
    if key is None:
        return [SortItem(to_cmp(x), x) for x in objects]
    return [SortItem(to_cmp(o[key]), o) for o in objects]


def unwrap(items: list[SortItem]) -> list:
    return [item.obj for item in items]


def reference_sort(objects: list, key: str | None, collation: str = "unicode") -> list:
    """Ocekivani poredak kljuceva (za provjeru ispravnosti): ugradjeni sorted()."""
    to_cmp = COLLATIONS[collation]
    keys = objects if key is None else [o[key] for o in objects]
    return sorted(keys, key=to_cmp)


# ---------------------------------------------------------------- generatori objekata
#
# Glavni skup podataka je stvarni (dataset.py, data/realni_skup.csv): nazivi rijeci,
# imena, programa, lokalizacija i biblioteka, npr. {"id": 3, "naziv": "c++filt",
# "kategorija": "program"}. Sortira se po polju "naziv" (KLJUC).
# Pomocni, generisani skup su korisnicka imena sa slovima č, ć, dž, đ, š, ž,
# ciframa i simbolima, npr. {"id": 17, "naziv": "Ž@kić_77", "ime": "Đula Hodžić", "grad": "Bihać"}.

KLJUC = "naziv"
IMENA = ["Alma", "Zijad", "Faruk", "Đula", "Ćamil", "Šejla", "Žana", "Čedo", "Džana", "Ljubica",
         "Njegoš", "Emina", "Lejla", "Mirza", "Selma", "Adnan", "Dino", "Amra", "Haris", "Iva"]
PREZIMENA = ["Hodžić", "Begić", "Šabić", "Čolić", "Ćatić", "Đurić", "Žunić", "Ljubović", "Njemčević",
             "Karahodža", "Avdagić", "Doglod", "Janjoš", "Delić", "Mujić", "Zec", "Bećirević", "Omanović"]
GRADOVI = ["Sarajevo", "Zenica", "Tuzla", "Mostar", "Bihać", "Čapljina", "Živinice", "Šamac",
           "Ljubuški", "Njivice", "Goražde", "Visoko", "Brčko", "Kiseljak", "Ðakovo"]
SLOVA = "abcčćdđefghijklmnoprsštuvzž"
SIMBOLI = "_-.#@!$%&+="


def random_username(rng: random.Random) -> str:
    """Korisnicko ime: 4–12 znakova, mijesaju se slova (s dijakriticima), cifre i simboli."""
    length = rng.randint(4, 12)
    chars = []
    for _ in range(length):
        r = rng.random()
        if r < 0.55:
            c = rng.choice(SLOVA)
            chars.append(c.upper() if rng.random() < 0.3 else c)
        elif r < 0.75:
            chars.append(rng.choice(string.digits))
        elif r < 0.9:
            chars.append(rng.choice(SIMBOLI))
        else:
            chars.append(rng.choice(["dž", "lj", "nj", "Dž", "Lj", "Nj"]))
    return "".join(chars)


def distinct_usernames(n: int, rng: random.Random) -> list[str]:
    seen: set[str] = set()
    out: list[str] = []
    while len(out) < n:
        u = random_username(rng)
        if u not in seen:
            seen.add(u)
            out.append(u)
    return out


def make_records(usernames: list[str], rng: random.Random) -> list[dict]:
    return [{"id": i, KLJUC: u,
             "ime": f"{rng.choice(IMENA)} {rng.choice(PREZIMENA)}",
             "grad": rng.choice(GRADOVI)} for i, u in enumerate(usernames)]


def real_keys(n: int, rng: random.Random) -> list[str]:
    """n razlicitih stvarnih naziva iz data/realni_skup.csv (slucajan uzorak)."""
    from dataset import load
    names = [r["naziv"] for r in load()]
    if n > len(names):
        raise ValueError(f"Skup ima samo {len(names)} razlicitih naziva.")
    return rng.sample(names, n)


def make_real_records(keys: list[str]) -> list[dict]:
    from dataset import load
    category = {r["naziv"]: r["kategorija"] for r in load()}
    return [{"id": i, KLJUC: k, "kategorija": category.get(k, "")} for i, k in enumerate(keys)]


def ranks_to_records(ranks: list[int], rng: random.Random, collation: str = "unicode") -> list[dict]:
    """Pretvara permutaciju rangova (0..n-1, kao iz McIlroyevog napada) u objekte.

    Najmanji rang dobija najmanje korisnicko ime itd., pa niz objekata ima
    potpuno isti relativni poredak kao napadacki niz brojeva.
    """
    pool = sorted(distinct_usernames(len(ranks), rng), key=COLLATIONS[collation])
    return make_records([pool[r] for r in ranks], rng)
