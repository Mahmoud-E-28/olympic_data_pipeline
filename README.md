# 🏅 Olympic Data Pipeline

End-to-end data engineering project — from raw Wikipedia scraping to an interactive analytics dashboard powered by **DuckDB**, **dbt**, and **Dash**.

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
            ↓
    Airflow (Orchestration)
```

---

## 🛠 Stack

| Layer           | Tool           |
|-----------------|----------------|
| Storage & Query | DuckDB         |
| Transformation  | dbt-duckdb     |
| Data Quality    | dbt tests      |
| Dashboard       | Plotly Dash    |
| Orchestration   | Apache Airflow |

---

## 📁 Project Structure

```
olympic_data_project/
├── data/
│   └── olympics.csv
├── include/olympic_models/
│   ├── dbt_project.yml
│   ├── profiles.yml
│   └── models/
│       ├── schema.yml
│       ├── staging/
│       │   └── stg_medals.sql
│       ├── dim_sport.sql
│       └── fact_medals.sql
├── dags/
│   └── olympic_pipeline_dag.py
├── Dash.py
├── requirements.txt
├── .gitignore
└── README.md
```

---

## 🔄 ETL Flow

| Step          | Description                                             |
|---------------|---------------------------------------------------------|
| **Extract**   | Scrape Wikipedia tables using `requests` + `BeautifulSoup` |
| **Load**      | Store raw CSV → load into DuckDB                        |
| **Stage**     | `stg_medals` — clean names, cast types, filter nulls    |
| **Dimension** | `dim_sport` — unique sport lookup table                 |
| **Fact**      | `fact_medals` — aggregate by country, sport, year       |
| **Serve**     | Dash reads directly from DuckDB                         |

---

## 🌱 Seeds

```bash
dbt seed --project-dir include/olympic_models \
         --profiles-dir include/olympic_models
```

![Seeds](./screenshots/seeds.png)

---

## 📐 Data Modeling

Star schema design for efficient analytical queries.

![Data Modeling](./screenshots/modeling.png)

---

## ▶️ dbt Run

```bash
dbt run --project-dir include/olympic_models \
        --profiles-dir include/olympic_models
```

![dbt Run](./screenshots/run.png)

---

## 🧪 dbt Tests

| Test        | Column     | Rule                  |
|-------------|------------|-----------------------|
| `not_null`  | `sport`    | Must have a value     |
| `unique`    | `sport_id` | No duplicates allowed |
| `not_null`  | `sport_id` | Must have a value     |

```bash
dbt test --project-dir include/olympic_models \
         --profiles-dir include/olympic_models
```

![dbt Tests](./screenshots/test.png)

---

## 🕸 dbt Lineage Graph

```bash
dbt docs generate --project-dir include/olympic_models \
                  --profiles-dir include/olympic_models

dbt docs serve
```

![Lineage Graph](./screenshots/lineage_graph.png)

---

## 📊 Dashboard

Interactive Plotly Dash app connected directly to DuckDB.

**Features:**
- 🥇 Medal counts by country
- 🏊 Filter by sport
- 📅 Filter by year
- 📈 Trend charts over time

```bash
python Dash.py
```

Open **http://127.0.0.1:8050** in your browser.

![Dashboard](./screenshots/dashboard.png)

---

## 🌀 Orchestration with Airflow

The pipeline is orchestrated end-to-end using Apache Airflow.

**DAG Tasks:**

```
scrape_data → load_to_duckdb → dbt_seed → dbt_run → dbt_test → launch_dashboard
```

![Airflow DAG](./screenshots/airflow.png)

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

**4. Run dbt seeds**
```bash
dbt seed --project-dir include/olympic_models \
         --profiles-dir include/olympic_models
```

**5. Run dbt models**
```bash
dbt run --project-dir include/olympic_models \
        --profiles-dir include/olympic_models
```

**6. Run data quality tests**
```bash
dbt test --project-dir include/olympic_models \
         --profiles-dir include/olympic_models
```

**7. Launch the dashboard**
```bash
python Dash.py
```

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
plotly
apache-airflow
```

---

## 👤 Author

**Mahmoud Ehab**

  * [LinkedIn](https://www.linkedin.com/in/mahmoud-ehab-data)
  * [GitHub](https://github.com/Mahmoud-E-28)
