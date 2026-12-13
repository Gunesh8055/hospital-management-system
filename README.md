# Hospital Management System (HMS)

A web-based Hospital Management System developed as a BCA DBMS mini project using **Python, Flask, MySQL, HTML, and CSS**. The application demonstrates core database concepts through patient, doctor, and appointment management.

## Features

### Dashboard
- Displays total patient, doctor, and appointment counts.

### Patient Management
- Add, view, update, and delete patient records.
- Store patient name, age, gender, and phone number.

### Doctor Management
- Add, view, update, and delete doctor records.
- Store doctor name, specialization, and phone number.

### Appointment Management
- Book appointments using existing patient and doctor records.
- View appointments with patient and doctor names.
- Update appointment status: Booked, Completed, or Cancelled.
- Delete appointments.

## Technology Stack

| Layer | Technology |
|---|---|
| Frontend | HTML, CSS, Jinja2 templates |
| Backend | Python, Flask |
| Database | MySQL 8.0 |
| Database connector | MySQL Connector/Python |
| Containerization | Docker Compose |
| Development environment | GitHub Codespaces |
| Version control | Git and GitHub |

## Database Concepts Demonstrated

- Primary keys and auto-increment identifiers
- Foreign keys and referential integrity
- One-to-many relationships between patients/doctors and appointments
- CRUD operations: INSERT, SELECT, UPDATE, DELETE
- INNER JOIN queries to retrieve appointment details
- Parameterized SQL queries

## Project Structure

```text
hospital-management-system/
├── app.py
├── database.py
├── compose.yaml
├── requirements.txt
├── .env.example
├── .gitignore
└── templates/
    ├── base.html
    ├── dashboard.html
    ├── patients.html
    ├── doctors.html
    └── appointments.html
```

## Run Locally

### Prerequisites
- Python 3.10 or newer
- Docker and Docker Compose
- Git

### 1. Clone the repository

```bash
git clone https://github.com/Gunesh8055/hospital-management-system.git
cd hospital-management-system
```

### 2. Configure environment variables

Copy the example environment file:

```bash
cp .env.example .env
```

Edit `.env` and set your own MySQL credentials and Flask secret key. The values in `.env.example` are placeholders; do not use them as production secrets.

### 3. Start MySQL

```bash
docker compose up -d
```

### 4. Create and activate a Python virtual environment

Linux / macOS / GitHub Codespaces:

```bash
python3 -m venv venv
source venv/bin/activate
```

Windows PowerShell:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
python app.py
```

Open **http://127.0.0.1:5000** in your browser. In GitHub Codespaces, open forwarded port **5000** from the Ports panel.

## Environment Variables

The application reads configuration from a local `.env` file. Refer to `.env.example` for the required variable names. Keep `.env` private and never commit it.

## Project Scope

This academic project intentionally focuses on three modules: Patients, Doctors, and Appointments. It does not currently include billing, pharmacy, laboratory, inpatient, or insurance management.

## Project Status

The core patient, doctor, and appointment workflows have been implemented and manually tested in the development environment. The application is currently intended for local educational demonstration and is not presented as a production-ready hospital system.

## Author

**Gunesh8055**  
GitHub: [@Gunesh8055](https://github.com/Gunesh8055)

---

Developed for educational purposes as a BCA DBMS mini project.
