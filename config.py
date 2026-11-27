"""Gemeinsame Einstellungen für alle Notebooks.

Alle Notebooks machen `from config import *` – so sind Pfade, Datenbank
und Projekt-Parameter an genau einer Stelle definiert.
"""
import os
from pathlib import Path

# ---------------------------------------------------------------- Pfade
ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
RAW = DATA / "raw"
RAW_FLATFOX = RAW / "flatfox"
FIGURES = ROOT / "figures"
for p in (DATA, RAW, RAW_FLATFOX, FIGURES):
    p.mkdir(parents=True, exist_ok=True)

# Zwischenergebnisse (werden mit abgegeben -> materials_group_XX.zip)
FILE_LISTINGS_RAW = DATA / "01_flatfox_listings_raw.csv"
FILE_GEO_CACHE = DATA / "01_geoadmin_cache.csv"
FILE_BFS_RAW = RAW / "bfs_regionalportraets_gemeinden.xlsx"   # manueller Download
FILE_GEMEINDEN = DATA / "02_gemeinden_bfs.csv"
FILE_LISTINGS_CLEAN = DATA / "02_listings_clean.csv"
FILE_PREDICTIONS = DATA / "05_rendite_kaufobjekte.csv"

# ------------------------------------------------------------ Datenbank
# Im Codespace läuft PostgreSQL als eigener Container (siehe .devcontainer).
# Für einen lokalen Test ohne PostgreSQL kann man DATABASE_URL auf SQLite setzen:
#   export DATABASE_URL=sqlite:///data/test.db
DATABASE_URL = os.environ.get(
    "DATABASE_URL", "postgresql+psycopg2://postgres:postgres@localhost:5432/immo"
)

# ----------------------------------------------------- Projekt-Parameter
# Untersuchungsgebiet: Kantone (Kürzel wie im geo.admin-Feld `kanton`).
# None = ganze Schweiz. Für genug Kaufinserate eher grosszügig wählen.
KANTONE = None   # z.B. ["ZH", "AG", "SZ", "ZG", "TG", "SG", "LU"]

OBJECT_CATEGORIES = ["APARTMENT"]      # nur Wohnungen (keine Häuser/Gewerbe)
RANDOM_STATE = 42                      # Reproduzierbarkeit (Train/Test-Split, RF)

# Grosszentren für die Variable "Distanz zum nächsten Zentrum" (Bahnhof, WGS84)
ZENTREN = {
    "Zürich":     (47.3779, 8.5403),
    "Genf":       (46.2104, 6.1424),
    "Basel":      (47.5476, 7.5897),
    "Bern":       (46.9490, 7.4391),
    "Lausanne":   (46.5168, 6.6291),
    "Winterthur": (47.5000, 8.7236),
    "Luzern":     (47.0502, 8.3102),
    "St. Gallen": (47.4233, 9.3700),
    "Lugano":     (46.0055, 8.9468),
    "Biel":       (47.1327, 7.2425),
}


def get_engine():
    """SQLAlchemy-Engine für die Projektdatenbank."""
    from sqlalchemy import create_engine
    return create_engine(DATABASE_URL)
