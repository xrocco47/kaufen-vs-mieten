# Kaufen oder Mieten? Bruttorenditen von Eigentumswohnungen in der Schweiz

ZHAW · MSc Real Estate & Facility Management · Applied Research Methods (HS 2026) · Quantitativer Gruppenreport
Gruppe: _Nummer und Namen eintragen_

## Forschungsfrage

> Welche Objekt- und Lagemerkmale erklären den Kaufpreis pro m² von Eigentumswohnungen –
> und wo ist die implizite Bruttorendite (Marktmiete ÷ Kaufpreis) am höchsten?

**Hypothesen:** H1 Kaufpreis/m² unterscheidet sich nach ÖV-Güteklasse (ANOVA) · H2 Kaufpreis/m² sinkt mit
der Distanz zum Zentrum (Korrelation) · H3 Angebotsart und ÖV-Güteklasse hängen zusammen (Chi²) ·
H4 Bruttorendite unterscheidet sich nach Gemeindegrösse (ANOVA)

## Ablauf (Notebooks der Reihe nach ausführen)

| Notebook | Inhalt | Kriterien |
|---|---|---|
| `01_datenerhebung.ipynb` | Flatfox-API (Inserate), geo.admin-API (Gemeinde, Kanton, ÖV-Güteklasse), BFS-Regionalporträts | M1, Z1 |
| `02_datenaufbereitung.ipynb` | Duplikate, Plausibilität, fehlende Werte, neue Variablen, Merge mit BFS-Daten | M2, Z1 |
| `03_datenbank.ipynb` | PostgreSQL: Tabellen mit PK/FK, SQL-Abfragen, View | M3, Z2 |
| `04_eda_tests_karten.ipynb` | EDA nicht-grafisch und grafisch, ANOVA/Korrelation/Chi², Karten | M4, Z3, Z4 |
| `05_modellierung.ipynb` | Regression vs. Random Forest (Kaufpreis und Miete), Evaluation, Renditeschätzung pro Objekt | M5–M7, Z1, Z5 |

M = Mindestanforderung, Z = Zusatzpunkt (Nummerierung wie in der Aufgabenstellung)

## Setup im GitHub Codespace

1. **Eine Person** lädt diesen Ordner in ihren Fork von `mario-gellrich-zhaw/project_template_arm` (ersetzt die Template-Dateien) und lädt die anderen beiden als Collaborators ein.
2. Jede Person erstellt **einen neuen Codespace** (wegen des PostgreSQL-Containers; bestehende Codespaces: «Rebuild Container»).
3. Beim Start werden die Pakete aus `requirements.txt` installiert und PostgreSQL läuft unter `localhost:5432` (DB `immo`, User/Passwort `postgres`).
4. Manueller Download: BFS-Tabelle «Regionalporträts: Kennzahlen aller Gemeinden» → `data/raw/bfs_regionalportraets_gemeinden.xlsx`.
5. In `01_datenerhebung.ipynb` zuerst den **Machbarkeitstest** ausführen, dann `MAX_PAGES = None` setzen.

**Wichtig:** Die Datenbank liegt im Codespace jeder Person separat. Gemeinsam versioniert werden die CSV-Dateien in `data/`. Nach `git pull` einfach Notebook 03 neu ausführen.

## Zusammenarbeit (Git)

Jede Person arbeitet hauptsächlich in «ihrem» Notebook → kaum Merge-Konflikte.
Oft committen und synchronisieren; bei Problemen `Pull (Rebase)` verwenden (siehe Anleitung des Dozenten).

## Ordnerstruktur

```
├── .devcontainer/          Codespace-Konfiguration (Python 3.11 + PostgreSQL 16)
├── data/
│   ├── raw/                Rohdaten (Flatfox-JSON-Seiten, BFS-Excel)
│   └── 0X_*.csv            Zwischenergebnisse der Notebooks
├── figures/                Abbildungen und Karten für die Präsentation
├── config.py               Pfade, Datenbankverbindung, Projekt-Parameter
├── 01_…05_*.ipynb          Analyse-Notebooks
└── requirements.txt
```

## Datenquellen

- Flatfox AG: Public Listing API, https://flatfox.ch/api/v1/public-listing/ (Abrufdatum in Notebook 01)
- Bundesamt für Raumentwicklung ARE: ÖV-Güteklassen, via api3.geo.admin.ch
- swisstopo: swissBOUNDARIES3D Gemeindegrenzen, via api3.geo.admin.ch
- Bundesamt für Statistik BFS: Regionalporträts – Kennzahlen aller Gemeinden

## Abgabe (jede Person auf Moodle, bis So, 17.01.2027)

- `video_recording_group_XX.mp4` (15 Min., Dateigrösse beachten)
- `materials_group_XX.zip` (dieser Ordner inkl. `data/`)
- `presentation_group_XX.pdf` (inkl. Anhang mit erfüllten Kriterien, Screenshots und Code-Snippets)
