# 🏅 Olympic Data Pipeline

End-to-end data engineering project — from raw Wikipedia CSV scraping to an interactive analytics dashboard powered by **DuckDB**, **dbt**, and **Dash**.

---

## Architecture

```
Raw CSV Files (Wikipedia scraping)
        ↓
DuckDB Local Warehouse
        ↓
     dbt Models
Staging → Dimension → Fact
        ↓
  Dash Dashboard (Python)
  Interactive charts & filters
```

---

## 🛠 Stack

| Layer | Tool |
|---|---|
| Storage & Query | DuckDB |
| Transformation | dbt-duckdb |
| Data Quality | dbt tests (schema.yml) |
| Dashboard | Plotly Dash |
| Orchestration | Local / Manual |

---

## 📁 Project Structure

```
olympic_data_project/
├── data/
│   └── olympics.csv              # Raw data scraped from Wikipedia
├── include/olympic_models/
│   ├── dbt_project.yml
│   ├── profiles.yml
│   └── models/
│       ├── schema.yml
│       ├── staging/
│       │   └── stg_medals.sql
│       ├── dim_sport.sql
│       └── fact_medals.sql
├── Dash.py
├── requirements.txt
├── .gitignore
└── README.md
```

---

## 🔄 ETL Flow

### 1. Source
Raw Olympic medals data scraped from Wikipedia and stored as CSV, then loaded into DuckDB.

### 2. Staging — `stg_medals`
- Clean column names
- Cast data types
- Filter null values

### 3. Dimension — `dim_sport`
Create a unique lookup table for sports.

### 4. Fact Table — `fact_medals`
Aggregate medals by country, sport, and year.

### 5. Dashboard
Dash reads directly from DuckDB and renders interactive visualizations.

---

## 🧪 Data Quality Tests

Tests are defined in `schema.yml`.

**Examples:**
- `sport` column must not be null
- `sport_id` must be unique and not null

**Run tests:**
```bash
dbt test --project-dir include/olympic_models --profiles-dir include/olympic_models
```

---

## 📊 dbt Lineage

```
CSV Source
    ↓
stg_medals
    ↓
dim_sport
    ↓
fact_medals
```

---

## 🚀 How to Run

**1. Clone the repository**
```bash
git clone https://github.com/Mahmoud-E-28/olympic_data_project.git
cd olympic_data_project
```

**2. Create a virtual environment**
```bash
python -m venv .venv
source .venv/bin/activate        # On Windows: .venv\Scripts\activate
```

**3. Install dependencies**
```bash
pip install -r requirements.txt
```

**4. Run dbt models**
```bash
dbt run --project-dir include/olympic_models --profiles-dir include/olympic_models
```

**5. Run data quality tests**
```bash
dbt test --project-dir include/olympic_models --profiles-dir include/olympic_models
```

**6. Launch the dashboard**
```bash
python Dash.py
```

Open your browser at **http://127.0.0.1:8050**

---

## 📦 Requirements

```
pandas
requests
beautifulsoup4
duckdb
dbt-core
dbt-duckdb
dash
```

---

## 📝 Notes

- Data source is scraped from Wikipedia using BeautifulSoup and stored as CSV before processing.
- The `.venv` directory is excluded from the repository to keep it lightweight.

---

## 👤 Author

**Mahmoud Ehab**

[![GitHub](https://github.com/Mahmoud-E-28)]
[![LinkedIn](https://www.linkedin.com/in/mahmoud-ehab-data)]

