# Healthcare Operational Analytics & ETL Pipeline

This project is an end-to-end data analytics pipeline evaluating **110,521 patient appointments** to identify scheduling bottlenecks and operational drivers behind patient no-shows.

![Executive Dashboard](screenshots/hospital_operations_dashboard_screenshot.png)

## Business Problem
Missed medical appointments leave clinic rooms idle, reduce provider utilization, and delay patient care. This project transforms raw appointment logs into a normalized relational database to answer two core operational questions:
1. How strongly does scheduling lead time (wait days between booking and visit) impact attendance?
2. Are no-shows driven by repeat offenders or first-time visitors?

## Data Reference:
* Main Data Source: Medical Appointment No Shows From Kaggle.com, https://www.kaggle.com/joniarroba/noshowappointments. License: CC BY-NC-SA 4.0, https://creativecommons.org/licenses/by-nc-sa/4.0/.
* Medical appointment no shows documentation (that shows a data format and basic dataset structural information): https://rkabacoff.github.io/qacr/reference/appointments.html
* 


## Dataset Overview
* **Source:** Public anonymized healthcare dataset (*Medical Appointment No-Shows*, Kaggle) covering outpatient clinic encounters in Brazil.
* **Volume & Granularity:** **110,527 raw records** (cleaned to **110,521 valid encounters** across **62,298 unique patients**), where each row represents a single scheduled medical appointment.
* **Key Fields Used:**
  * `PatientId` & `AppointmentID`: Unique identifiers normalized into dimension and fact tables.
  * `ScheduledDay` & `AppointmentDay`: Timestamps used to engineer `lead_time_days` (wait time between booking and visit).
  * `Age` & `Gender`: Patient demographic attributes.
  * `Hipertension`, `Diabetes`, `SMS_received`: Binary clinical and operational flags.
  * `No-show`: Target attendance status converted to a binary indicator (`1` = No-Show, `0` = Attended).
* **Data Hygiene & Filtering:** Removed 6 anomalous records containing negative ages (`< 0`), impossible ages (`> 115`), or negative lead times where the appointment date preceded the scheduling date.
* **Partial Column Name Explanation:**
  * `ScheduledDay`: the day when a patient requests or books an appointment with a doctor. It is the date when an appointment is set up, which is usually before the showing up day.
  * `AppointmentDay`: the actual date when a patient goes to a clinic or hospital to see a doctor.
  * `Scholarship`: integer. 0=FALSE, 1=TRUE. This `Scholarship` variable is a literal English translation of the Portuguese word Bolsa. Rather than referring to educational grants, it indicates whether a patient is enrolled in Brazil's [Bolsa Família](https://en.wikipedia.org/wiki/Bolsa_Fam%C3%ADlia) program.Scholarship. It is a social welfare program providing financial aid to poor Brazilian families, showing whether the patient's family is enrolled in [Bolsa Família](https://en.wikipedia.org/wiki/Bolsa_Fam%C3%ADlia), a Brazilian government social welfare program that provides financial aid to low-income families.
  * `Handcap`: integer. `0`=FALSE, `1`=TRUE. Handcap is likely a misspelling or shortened column name for `Handicap`, often referring to whether a person has a disability or functional limitation.
  * `SMS_received`: integer. `0`=FALSE, `1`=TRUE. If it is true, then it means 1 or more messages sent to the patient.
  * `No_show`: factor. `Yes`means no-show, `No` means showed up.

## Project Structure
```text
healthcare-etl-pipeline/
├── data/
│   ├── raw/                  # Raw source CSV (ignored in Git)
│   └── processed/            # Cleaned data, aggregated KPIs, and Excel workbook
├── screenshots/              # Dashboard preview images
├── scripts/                  # Modular Python ETL & analytics pipeline
│   ├── 01_inspect_data.py
│   ├── 02_clean_data.py
│   ├── 03_load_db.py
│   └── 04_run_sql_analytics.py
├── sql/                      # Standalone DDL schema & analytical SQL queries
│   ├── 01_create_schema.sql
│   └── 02_analytical_queries.sql
└── README.md
```

## Architecture & Tech Stack
* **Python & Pandas:** Automated ingestion, data hygiene, outlier removal, and feature engineering (`lead_time_days`).
* **SQLite & Relational Modeling:** Normalized star-schema design (`dim_patient` and `fact_appointment`) enforcing primary/foreign key integrity.
* **Intermediate SQL:** Multi-table `JOIN`s, `CASE WHEN` cohort binning, Common Table Expressions (CTEs), and `ROW_NUMBER()` Window Functions.
* **Microsoft Excel:** Executive KPI dashboard displaying attendance metrics and lead-time risk trends.
* **Common Git commit messages:** To keep project history clear, recently learned how to use the [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/) formats and the commit type comments from [The Art of Writing Meaningful Git Commit Messages](https://medium.com/@iambonitheuri/the-art-of-writing-meaningful-git-commit-messages-a56887a4cb49).


## Key Findings
* **The 14-Day Lead-Time Cliff:** Same-day appointments maintain a **4.7%** no-show rate, whereas bookings scheduled 15+ days in advance jump to **32.7%** (**7.0x** higher risk).
* **Flat Repeat-Visit Risk:** Window function sequencing shows no-show rates remain steady (~19.5%–21.4%) from a patient's 1st visit through their 4th+ visit, confirming wait time—not repeat patient behavior—is the primary driver.
* **Operational Recommendation:** Implement automated SMS reminders at Day 7 and Day 2 for bookings scheduled >14 days out, and apply targeted overbooking buffers for long-lead slots.

## How to Run
1. Download the Medical Appointment No-Shows dataset (https://www.kaggle.com/datasets/joniarroba/noshowappointments), rename it to `appointments.csv` and save it inside `/healthcare-etl-pipeline/data/raw` (and update the file paths if needed).
2. Execute the pipeline sequentially from the `scripts/` folder:
	`python3 01_inspect_data.py`
	`python3 02_clean_data.py`
	`python3 03_load_db.py`
	`python3 04_run_sql_analytics.py`


