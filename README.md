# Azure Student Registration Portal

A full-stack Student Registration Web Application built using **Python Flask**, **Azure App Service**, and **Azure Database for PostgreSQL**, with automated CI/CD deployment through **GitHub Actions**.

## Project Overview

This project demonstrates how to develop, deploy, and host a Python web application on Microsoft Azure, integrate it with a managed PostgreSQL database, and automate deployments using GitHub Actions.

The application allows users to:
- Register new students.
- View registered student records.
- Update student information.
- Delete student records.

## Architecture

```text
Developer
   |
   | Git Push
   v
GitHub Repository
   |
   | GitHub Actions
   v
Build and Deployment Pipeline
   |
   v
Azure App Service
(Python Flask Application)
   |
   | PostgreSQL Connection (SSL)
   v
Azure Database for PostgreSQL
(Student Records)
```

## Technology Stack

| Component | Technology |
|---|---|
| Backend | Python Flask |
| Frontend | HTML, CSS, Bootstrap 5 |
| Database | Azure Database for PostgreSQL |
| Database Driver | Psycopg 3 |
| Hosting | Azure App Service (Linux) |
| CI/CD | GitHub Actions |
| Source Control | Git and GitHub |
| Runtime | Python 3.15 |

## Application Features

- Student registration with form validation
- Store student information in PostgreSQL
- Display registered student records
- Update existing student details
- Delete student records
- Success and error notifications
- Database connectivity health-check endpoint
- Automated deployment using GitHub Actions

## Project Structure

```text
azure-student-registration-app-v2/
│
├── app.py
├── requirements.txt
├── .gitignore
│
├── templates/
│   ├── index.html
│   └── edit.html
│
├── static/
│   └── style.css
│
├── .github/
│   └── workflows/
│       └── main_student-reg-webapp.yml
│
└── README.md
```

## Database Design

**Database:** `postgres`

**Table:** `students`

| Column | Data Type |
|---|---|
| student_id | Integer (Primary Key) |
| full_name | VARCHAR(150) |
| email | VARCHAR(150) |
| phone | VARCHAR(20) |
| course | VARCHAR(100) |
| address | TEXT |
| created_at | TIMESTAMP |

## Local Setup and Execution

### Prerequisites

- Python installed
- Git installed
- PostgreSQL database and connection details
- Visual Studio Code (recommended)

### 1. Clone the repository

```bash
git clone https://github.com/pranitha-cloud-portfolio/azure-student-registration-app-v2.git

cd azure-student-registration-app-v2
```

### 2. Create a Python virtual environment

Run in Windows PowerShell:

```powershell
py -m venv venv
```

### 3. Activate the virtual environment

```powershell
.\venv\Scripts\Activate.ps1
```

After successful activation, `(venv)` should appear in your terminal.

### 4. Upgrade pip

```powershell
python -m pip install --upgrade pip
```

### 5. Install project dependencies

```powershell
python -m pip install -r requirements.txt
```

### Alternative: If PowerShell activation fails

You can directly use the Python executable inside the virtual environment without activating it.

```powershell
.\venv\Scripts\python.exe -m pip install --upgrade pip

.\venv\Scripts\python.exe -m pip install -r requirements.txt

.\venv\Scripts\python.exe app.py
```

**Important:** Use `python -m pip` instead of `pip` directly. This ensures that packages are installed using the intended Python interpreter.

### 6. Configure database environment variables

Configure the following environment variables before starting the application.

For Windows PowerShell:

```powershell
$env:DB_HOST="your-postgresql-server-fqdn"
$env:DB_NAME="postgres"
$env:DB_USER="your-database-username"
$env:DB_PASSWORD="your-database-password"
$env:DB_PORT="5432"
$env:DB_SSLMODE="require"
```

Never commit database credentials or `.env` files to GitHub.

### 7. Run the Flask application

```powershell
python app.py
```

Open the application in your browser:

```text
http://127.0.0.1:5000
```

### 8. Test database connectivity

Open:

```text
http://127.0.0.1:5000/db-check
```

Expected result:

```json
{
    "database": "postgres",
    "message": "PostgreSQL connection successful",
    "status": "connected"
}
```

## Azure Deployment

The application was deployed using the following Azure services:

1. Created an Azure Resource Group.
2. Provisioned Azure Database for PostgreSQL Flexible Server.
3. Created the `postgres` database and `students` table.
4. Configured PostgreSQL networking and firewall access.
5. Created an Azure App Service using the Linux Python runtime.
6. Configured database connection settings using App Service environment variables.
7. Connected the GitHub repository to Azure Deployment Center.

## CI/CD Pipeline – GitHub Actions

GitHub Actions automates the application build and deployment process.

### Pipeline Workflow

1. Developer pushes code to the `main` branch.
2. GitHub Actions workflow is triggered.
3. Build job installs the required Python dependencies.
4. Deployment job publishes the application to Azure App Service.
5. The updated application becomes available through the Azure Web App URL.

### Pipeline Stages

```text
Git Push
   |
   v
GitHub Actions Trigger
   |
   v
Build
   |
   v
Deploy
   |
   v
Azure App Service
```

The build and deployment workflow was successfully executed and verified.

## Testing and Validation

The following tests were performed:

- Verified the Flask application locally.
- Tested PostgreSQL connectivity from the local application.
- Verified student registration and database insertion.
- Tested reading student records.
- Tested updating student details.
- Tested deleting student records.
- Verified the deployed application through its Azure Web App URL.
- Confirmed that student records were saved in Azure PostgreSQL.
- Verified successful GitHub Actions build and deployment.

## Key Learning Outcomes

- Developing Python Flask applications.
- Connecting a web application to Azure Database for PostgreSQL.
- Configuring environment variables and database connectivity.
- Hosting Python applications on Azure App Service.
- Managing source code using Git and GitHub.
- Implementing automated CI/CD using GitHub Actions.
- Deploying and validating a complete cloud-hosted application.

## Author

**Pranitha Rudhramoorthy**

Cloud | DevOps | Azure | AWS | Terraform | Kubernetes

GitHub: https://github.com/pranitha-cloud-portfolio
