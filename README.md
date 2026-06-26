# MI2 analiza - Generativni AI i softverska arhitektura

Sekundarna analiza sirovih mikropodataka **Stack Overflow Developer Survey 2025**
(49.123 ispitanika) za istraživački projekat iz predmeta Metodologija istraživanja 2.

Analiza ispituje dvije hipoteze: (H1) da li je kritičan odnos prema AI izlazu
vezan za ulogu i iskustvo, i (H2) kako stepen integracije AI opada sa porastom
arhitektonsko-sistemske složenosti zadatka. Dodatno se analiziraju AI agenti i
situacije u kojima developeri zadržavaju ljudsku procjenu, te se nalazi porede sa
primarnom anketom iz prethodnog istraživanja (n=26).

## Install

Potreban je Python 3.11+ i [Poetry](https://python-poetry.org/):

```bash
poetry install
```

## Data

Skup podataka (~140 MB) se **ne čuva** u repozitorijumu.
Analiza očekuje fajl `data/survey_results_public.csv` (ime mora biti tačno
takvo; putanja je definisana u `src/mi2analysis/paths.py`).

Najlakši način da se dataset preuzme nakon kloniranja:

```bash
poetry run mi2 download
```

Ovo preuzima dataset preko `kagglehub` i smješta `survey_results_public.csv`
i `survey_results_schema.csv` u `data/` pod očekivanim imenima.

Ručno preuzimanje (alternativa) i tačni linkovi izvora opisani su u
[`data/README.md`](data/README.md). Ukratko, dataset je
**Stack Overflow Developer Survey 2025** i dostupan je na
https://survey.stackoverflow.co/ i na
https://www.kaggle.com/datasets/edoardogalli/stack-overflow-annual-developer-survey-2025.

## Run

Svaka komanda učita podatke, izračuna rezultate i upiše grafike u
`results/figures/` i tabele u `results/tables/`:

```bash
poetry run mi2 all                 # sve analize odjednom
poetry run mi2 descriptive-stats   # profil uzorka (grafici 1–8)
poetry run mi2 h1                  # H1: povjerenje po ulozi i iskustvu
poetry run mi2 h2                  # H2: integracija po složenosti zadatka
poetry run mi2 agentic             # AI agenti i zadržavanje ljudske procjene
poetry run mi2 compare             # poređenje sa MI1 anketom (n=26)
```

Tokom izvršavanja ispisuju se logovi o napretku (učitavanje podataka, pokretanje svake analize, ključni rezultati). Za detaljnije (debug) logove dodaj `-v`, npr. `poetry run mi2 -v all`.

Sve dostupne komande i opcije: `poetry run mi2 --help`.

## Develop

```bash
poetry run pytest           # testovi
poetry run ruff check .     # lint
poetry run black --check .  # formatiranje
poetry run mypy src         # provjera tipova
```

## Layout

```
src/mi2analysis/
├── data.py          # preuzimanje i priprema podataka (izvedene kolone)
├── labels.py        # crnogorske labele i mapiranja skala za grafike
├── plotting.py      # matplotlib stil + čuvanje grafika i tabela
├── descriptive.py   # deskriptivna analiza globalnog uzorka (grafici 1–8)
├── roles.py         # H1: povjerenje po ulozi i iskustvu (Kruskal-Wallis, Spearman)
├── tasks.py         # H2: integracija AI po složenosti zadatka
├── agents.py        # AI agenti i zadržavanje ljudske procjene
├── comparison.py    # poređenje sa primarnom MI1 anketom
└── cli/             # Typer komandni interfejs
tests/unit/          # jedinični testovi (rade na sintetičkom uzorku)
data/                # sirovi dataset (preuzima se, van git-a)
results/             # generisani grafici i tabele
```
