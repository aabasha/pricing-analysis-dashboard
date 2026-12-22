# Pricing Analysis Dashboard

A Python-based pricing analysis dashboard built with Streamlit, Pandas, and PostgreSQL.

This project explores how Python applications can support shipment profitability analysis, pricing scenario evaluation, and data-driven pricing decisions.

It was developed as a learning and demonstration project to explore the technical implementation of a business-oriented pricing analysis application.

> **Project Disclaimer**
>
> This is a demonstration project, not a production application. The dataset contains illustrative values and assumptions created for demonstration purposes. It does not contain actual company, customer, or commercial pricing data. The business rules and calculations have not been validated against a real pricing operation.

---

## 1. Features

### Overview Dashboard
- Revenue, cost, profit, and profit margin KPIs.
- Country-level financial summaries.
- Interactive charts and data visualizations.
- Aggregated shipment performance analysis.

### Shipment Analysis
- Shipment-level data exploration.
- Filtering by country, weight, and profitability.
- Dynamic KPIs based on selected filters.
- Shipment profitability indicators.

### Pricing Scenarios
- Simulate selling-price adjustments.
- Evaluate the impact of shipment-volume changes.
- Compare projected revenue and profit against baseline results.
- Create and compare multiple pricing scenarios.
- Calculate the volume threshold required to maintain a target profit.

### Data Management
- CSV file upload.
- Data preview and validation.
- Detection of duplicate shipment IDs.
- Identification of records already stored in the database.
- Import of new shipment records into PostgreSQL.

---

## 2. Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.14 | Application and business logic |
| Streamlit | Interactive dashboard and user interface |
| Pandas | Data processing and analysis |
| PostgreSQL 18 | Relational database |
| SQLAlchemy | Database connectivity and ORM |
| Psycopg 3 | PostgreSQL database driver |
| Plotly | Interactive data visualizations |
| Docker | Application and database containerization |
| Pytest | Automated testing |
| uv | Python dependency and environment management |

---

## 3. Project Structure

```text
pricing-analysis-dashboard/
│
├── app.py
│
├── app_pages/
│   ├── overview.py
│   ├── shipment_analysis.py
│   ├── pricing_scenarios.py
│   └── data_management.py
│
├── services/
│   ├── __init__.py
│   ├── data_processor.py
│   ├── pricing_engine.py
│   ├── data_validator.py
│   └── resources.py
│
├── database/
│   ├── connection.py
│   ├── models.py
│   ├── repository.py
│   ├── init_db.py
│   └── import_data.py
│
├── ui/
│   └── charts.py
│
├── data/
│   └── shipments_01.csv
│
├── tests/
│
├── .streamlit/
├── pyproject.toml
├── uv.lock
├── Dockerfile
└── .dockerignore
```

### Architectural Responsibilities

- **app.py:** Application entry point and page navigation.
- **app_pages/:** Streamlit pages responsible for user interaction and visualization.
- **services/:** Business logic, data processing, validation, and pricing calculations.
- **database/:** Database models, connection management, repository operations, and initialization.
- **ui/:** Reusable visualization components.
- **tests/:** Automated tests for application logic.

---

## 4. Application Architecture

The application follows a layered structure to separate presentation, business logic, and data access responsibilities.

### Presentation Layer
Streamlit pages handle user interaction, filters, KPIs, and visualizations.

### Business Logic Layer
Service modules handle data processing, validation, and pricing calculations independently of the user interface.

### Data Access Layer
SQLAlchemy models and repository functions handle database queries, data imports, and persistence operations.

### Database Layer
PostgreSQL stores shipment records and country reference information.

This separation makes the pricing calculations easier to maintain and test without coupling them directly to Streamlit components.

---

## 5. Pricing Analysis and Scenario Modeling

The application calculates several financial and operational metrics:

- Total Revenue
- Total Cost
- Total Profit
- Profit Margin

The pricing scenario simulator allows users to evaluate the impact of changes in selling prices and shipment volumes.

Users can adjust scenario parameters and compare projected results against the original baseline.

### Scenario Modeling Approach

The current implementation focuses on what-if scenario analysis rather than demand forecasting.

It evaluates the financial impact of assumed price and volume changes without claiming to predict actual customer demand or market behavior.

For example, users can investigate how a selling-price increase combined with a reduction in shipment volume affects projected profitability.

The model is illustrative and would require validation against actual business data and pricing rules before being used for operational decisions.

---

## 6. Database Design

The application uses PostgreSQL for persistent data storage and SQLAlchemy for database interaction.

### Database Tables

**countries**

Stores country reference information.

| Column | Description |
|---|---|
| id | Primary key |
| country_code | Country identifier |
| country_name | Country name |

**shipments**

Stores shipment information.

| Column | Description |
|---|---|
| shipment_id | Shipment identifier |
| country_id | Foreign key referencing countries |
| weight | Shipment weight |
| cost | Shipment cost |
| selling_price | Selling price |
| quantity | Shipment quantity |

The relationship between the two tables is implemented using a foreign key from `shipments.country_id` to `countries.id`.

### Database Access

The database connection is managed through SQLAlchemy.

The repository layer centralizes database operations, including:

- Retrieving shipment records.
- Joining shipment records with country information.
- Importing new shipment records.
- Detecting existing shipment IDs.
- Managing database transactions through SQLAlchemy sessions.

The application uses Psycopg 3 as its PostgreSQL driver.

---

## 7. Data Processing and Validation

Pandas is used to process shipment data and calculate financial metrics.

The data validation service checks uploaded CSV files for:

- Required columns.
- Missing values.
- Numeric data types.
- Valid weight, cost, selling-price, and quantity values.
- Empty shipment IDs and country values.
- Duplicate shipment identifiers.

Before importing data, the application checks existing shipment IDs in PostgreSQL to avoid importing records that already exist.

The import operation uses the database repository layer to persist new records.

---

## 8. Caching Strategy

Streamlit caching is used to reduce unnecessary database operations and improve application responsiveness.

Two caching mechanisms are implemented:

### `st.cache_resource`

Used to reuse the SQLAlchemy database engine rather than creating a new engine on every application rerun.

### `st.cache_data`

Used to cache shipment data retrieved from PostgreSQL.

The shipment data cache has a time-to-live of 60 seconds and is explicitly invalidated after a successful data import to ensure that the application reflects newly imported records.

---

## 9. Docker Deployment

The application and PostgreSQL database run in separate Docker containers.

This separates the application runtime from the database service.

### Container Architecture

| Component | Container | Image |
|---|---|---|
| Application | pricing-dashboard-app | pricing-dashboard:latest |
| Database | pricing-dashboard-db | postgres:18 |

### Application Container

The application image is built using a Dockerfile based on `python:3.14-slim`.

The Dockerfile:

1. Sets the application working directory.
2. Installs uv.
3. Copies the project dependency files.
4. Installs dependencies using the existing lock file.
5. Copies the application source code.
6. Exposes the Streamlit application port.
7. Starts the Streamlit server.

Build the application image:

```bash
docker build -t pricing-dashboard:latest .
```

Run the application container:

```bash
docker run -d \
  --name pricing-dashboard-app \
  -p 4321:8501 \
  -e DATABASE_URL="postgresql+psycopg://username:password@host.docker.internal:5433/pricing_db" \
  pricing-dashboard:latest
```

The application is accessible at:

```text
http://localhost:4321
```

### PostgreSQL Container

The database runs separately using the official PostgreSQL 18 Docker image.

The demonstration configuration uses:

| Setting | Value |
|---|---|
| Database engine | PostgreSQL 18 |
| Database name | pricing_db |
| Host port | 5433 |
| Container port | 5432 |
| Database user | Configured through environment variables |
| Persistent storage | Docker named volume |

A named Docker volume, `pricing-dashboard-postgres-data`, is used to persist database records independently of the database container lifecycle.

This means removing and recreating the database container does not automatically remove the stored database data, provided the volume is retained.

### Database Connectivity

The application connects to PostgreSQL using the `DATABASE_URL` environment variable.

Because the application runs inside a separate Docker container, `localhost` would refer to the application container itself.

For the current Windows Docker setup, `host.docker.internal` is used to reach PostgreSQL through the host machine.

The database must be running and initialized before the application can retrieve shipment data.

### Container Management

Useful commands:

```bash
# List running containers
docker ps

# View application logs
docker logs pricing-dashboard-app

# View database logs
docker logs pricing-dashboard-db

# Stop the application
docker stop pricing-dashboard-app

# Start the application
docker start pricing-dashboard-app
```

---

## 10. Running Locally Without Docker

### Prerequisites

- Python 3.14 or later.
- PostgreSQL.
- uv.

### Clone the Repository

```bash
git clone <repository-url>
cd pricing-analysis-dashboard
```

### Install Dependencies

```bash
uv sync
```

### Configure Database Connection

Set the `DATABASE_URL` environment variable:

```text
postgresql+psycopg://username:password@localhost:5432/pricing_db
```

Make sure PostgreSQL is running and the required database and tables have been initialized.

### Run the Application

```bash
uv run streamlit run app.py
```

The application will be available at:

```text
http://localhost:8501
```

---

## 11. Running Tests

The project uses Pytest for automated testing.

Run the test suite:

```bash
uv run pytest
```

The tests cover selected business logic and pricing calculations.

---

## 12. Limitations and Future Improvements

The project is intentionally limited in scope and is not production-ready.

Potential improvements include:

- Integration with validated business and pricing data sources.
- Authentication and role-based access control.
- More comprehensive unit, integration, and end-to-end testing.
- Database migration management.
- Database backup and recovery procedures.
- More advanced pricing models incorporating demand forecasting and price elasticity.
- Production logging, monitoring, and error tracking.
- CI/CD automation.
- Docker Compose orchestration for managing application and database services together.
- Performance evaluation with larger datasets and concurrent users.

---

## 13. Project Objective

The objective of this project was to explore how Python, Pandas, Streamlit, and relational databases can be combined to build practical business applications for pricing analysis.

It also provided an opportunity to investigate the relationship between software engineering and business concepts such as shipment profitability, pricing scenarios, financial KPIs, and operational decision-making.

The implementation represents a working technical demonstration and a foundation for further development based on validated business requirements.