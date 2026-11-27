# Projektkontext für Claude Code

Quantitativer Gruppenreport im Modul **Applied Research Methods (ARM)**, ZHAW MSc Real Estate & Facility Management, HS 2026.
Dozent quantitativer Teil: Dr. Mario Gellrich. Gruppe von 3 Personen. Sprache der Notebooks: Deutsch (Schweizer Schreibweise, «ss» statt «ß»).

## Thema und Forschungsfrage

**Kaufen oder Mieten? Bruttorenditen von Eigentumswohnungen in der Schweiz.**

> Welche Objekt- und Lagemerkmale erklären den Kaufpreis pro m² von Eigentumswohnungen – und wo ist die implizite Bruttorendite (Marktmiete ÷ Kaufpreis) am höchsten?

Hypothesen: H1 Kaufpreis/m² nach ÖV-Güteklasse (ANOVA) · H2 Distanz zum nächsten Grosszentrum (Korrelation) · H3 Angebotsart × ÖV-Güteklasse (Chi²) · H4 Bruttorendite nach Gemeindegrösse (ANOVA).

Kreativer Kern: Ein auf Mietinseraten trainiertes Modell schätzt für jede Kaufwohnung die Marktmiete → Bruttorendite pro Objekt.

## Aufbau

| Datei | Inhalt |
|---|---|
| `config.py` | Pfade, `DATABASE_URL`, Parameter (`KANTONE`, `OBJECT_CATEGORIES`, `ZENTREN`). Alle Notebooks: `from config import *` |
| `01_datenerhebung.ipynb` | Flatfox Public-Listing-API (paginiert, Rohseiten als JSON in `data/raw/flatfox/`), geo.admin identify-API (Gemeinde `gde_nr`/`gemname`/`kanton`, ÖV-Güteklasse `klasse_de`), Cache `data/01_geoadmin_cache.csv` |
| `02_datenaufbereitung.ipynb` | Duplikate, Plausibilität, fehlende Werte, neue Variablen, Merge mit BFS Regionalporträts (`data/raw/bfs_regionalportraets_gemeinden.xlsx`, manueller Download) |
| `03_datenbank.ipynb` | PostgreSQL (Docker-Compose-Service, `localhost:5432`, DB `immo`, user/pw `postgres`): Tabellen `gemeinden`, `inserate` mit PK/FK, View `v_gemeinde_rendite` |
| `04_eda_tests_karten.ipynb` | EDA, Hypothesentests mit p-Werten, folium-Karten |
| `05_modellierung.ipynb` | OLS (statsmodels) + Random Forest (sklearn) für Kaufpreis/m² und Miete/m², R²/RMSE/MAE/CV, Renditeschätzung |

Notebooks der Reihe nach ausführen. 04 und 05 lesen die Daten aus der Datenbank.

## Stand (27.11.2026)

- Code wurde nur mit **synthetischen Testdaten** getestet (lief komplett durch). Die echten APIs wurden noch nie abgerufen.
- **Nächster Schritt:** Machbarkeitstest in `01_datenerhebung.ipynb` (Abschnitt 1a). Prüfen:
  - Antwortet `https://flatfox.ch/api/v1/public-listing/`? Funktionieren `limit`/`offset`?
  - Wie viele Inserate total, wie viele `offer_type == "SALE"` mit `object_category == "APARTMENT"`? Ziel: ≥ 300 Kaufwohnungen.
  - **Unbestätigte Annahme:** Kaufpreis steht in `price_display` (bei `price_unit != "monthly"`). Falls nicht, Preislogik in NB 02, Abschnitt 3, anpassen.
  - Antwortet die geo.admin identify-API wie erwartet (`gde_nr`, `gemname`, `kanton`, `klasse_de`)?
- Danach: vollständiger Download (`MAX_PAGES = None`), Abrufdatum notieren.

## Bewertung (max. 16 Punkte) – nichts davon kaputt machen

Mindestanforderungen (8): Web API · Aufbereitung inkl. Open Data · Datenbank · EDA nicht-grafisch + grafisch · Regression/Random Forest · Evaluation (R², RMSE) · korrekte Interpretation · Material auf Moodle.
Zusatzpunkte (5): Kreativität · **PostgreSQL** (nicht SQLite!) + SQL aus Python · Geodaten visualisiert · Chi²/ANOVA/Korrelation mit p-Wert · mehr als ein Modell.
Präsentation (3): Video, 15 Min., frei gesprochen, Anhang mit Screenshots pro erfülltem Kriterium.

Abgabe: So, 17.01.2027.

## Arbeitsregeln

- Rollen: A = NB 01–03 (Daten), B = NB 04 (EDA/Statistik), C = NB 05 (Modellierung). Jede Person arbeitet möglichst nur in ihren Notebooks (weniger Merge-Konflikte).
- Annahmen und Plausibilitätsgrenzen im Notebook als Markdown begründen – sie gehören in die Präsentation.
- Am Ende jedes Notebooks steht «Für den Punkte-Anhang» – aktuell halten.
- API-Anbieter fair behandeln: Pausen zwischen Anfragen, gecachte Ergebnisse wiederverwenden.
- Lokaler Test ohne PostgreSQL: `export DATABASE_URL=sqlite:///data/test.db`
