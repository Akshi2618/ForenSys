# 🩺 ForenSys – Forensic Medical Department Database System

A web-based forensic medical database system designed to support the management of forensic clinical cases, patient records, examinations, evidence, laboratory investigations, postmortem records, and medico-legal court reports.

ForenSys aims to improve the organization, accessibility, and management of forensic medical information through a centralized database system.

## 📌 Project Overview

ForenSys is developed as a university mini project for the **CO2050 – Database Systems** course at the University of Peradeniya.

The system provides a centralized platform for managing forensic medical records and related departmental activities. It supports structured data management, role-based access control, and secure handling of sensitive information.

## ✨ Key Features

- 👤 **Patient Management** – Manage patient information and related records.
- 📂 **Clinical Case Management** – Register and manage forensic clinical cases.
- 🩺 **Medical Examination Management** – Maintain records of medical examinations.
- 📋 **MLEF Management** – Manage Medico-Legal Examination Form records.
- 🔬 **Evidence Management** – Record and manage evidence associated with forensic cases.
- 🧪 **Laboratory Management** – Maintain laboratory investigation records.
- ⚰️ **Postmortem Management** – Manage postmortem examination records.
- ⚖️ **Court Report Management** – Create and manage medico-legal court reports.
- 🔐 **Role-Based Access Control (RBAC)** – Restrict system access based on user roles and permissions.
- 🧑‍💻 **User Management** – Manage system users and their access.
- 📝 **Audit Logging** – Maintain records of relevant system activities.
- 💾 **Database Backup** – Support database backup operations.
- 📊 **Reporting** – Generate reports for relevant forensic medical records.

## 🛠️ Technologies Used

| Component | Technology |
|---|---|
| 🖥️ Backend | Python, Flask |
| 🗄️ Database | MySQL |
| 🎨 Frontend | HTML, CSS, JavaScript |
| 🔌 Database Connectivity | MySQL Connector |
| 🔒 Authentication & Authorization | Role-Based Access Control |
| 🌿 Version Control | Git, GitHub |

## 📁 Project Structure

```text
ForenSys/
│
├── frontend/              # Frontend interface
├── routes/                # Flask application routes
├── role_based_access/     # Role-based access control
├── tests/                 # Test files
├── scratch/               # Development and utility scripts
│
├── app.py                 # Main Flask application
├── config.py              # Application configuration
├── db.py                  # Database connection and query functions
├── schema.sql             # Database schema
├── seed_data.sql          # Initial/sample database data
├── requirements.txt        # Python dependencies
├── .env.example           # Example environment configuration
├── .gitignore             # Git ignored files
└── README.md               # Project documentation
```

## 🚀 Getting Started

Follow these steps to set up and run ForenSys locally.

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/Akshi2618/ForenSys.git
```

Navigate to the project directory:

```bash
cd ForenSys
```

### 2️⃣ Create a Virtual Environment

```bash
python -m venv venv
```

Activate the virtual environment.

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

**Windows Command Prompt:**

```cmd
venv\Scripts\activate
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Configure Environment Variables

Create a `.env` file based on the provided `.env.example` file.

```powershell
Copy-Item .env.example .env
```

Update the environment variables with your local database credentials and application configuration.

⚠️ **Important:** Never upload your actual `.env` file or database passwords to GitHub.

### 5️⃣ Set Up the MySQL Database

1. 🐬 Install and start MySQL Server.
2. 🗄️ Create a MySQL database for ForenSys.
3. 📄 Execute the SQL statements in `schema.sql` to create the required tables and database structures.
4. ⚙️ Configure the database connection details in your environment configuration.
5. 🌱 Execute `seed_data.sql` if initial or sample data is required.

Ensure that the database configuration matches the settings expected by the application.

### 6️⃣ Run the Application

Start the Flask application:

```bash
python app.py
```

🌐 Open your browser and navigate to the local address displayed in the terminal.

## 🔐 Security

ForenSys is designed to handle sensitive forensic medical information. The following security practices should be followed:

- 🔑 Use environment variables to store database credentials and secret keys.
- 🚫 Do not commit `.env` files to the repository.
- 🛡️ Apply role-based access control to protected operations.
- 🔒 Avoid uploading real patient records or confidential forensic data to public repositories.
- 🧪 Use sample or anonymized data for testing and demonstrations.
- ⚙️ Review database permissions and application configuration before deployment.

## 🎓 Academic Project

- **Course:** CO2050 – Database Systems
- **Institution:** University of Peradeniya
- **Project:** ForenSys – Forensic Medical Department Database System

## 🔗 Repository

GitHub: [Akshi2618/ForenSys](https://github.com/Akshi2618/ForenSys)

---

💙 *ForenSys – A centralized database solution for forensic medical record management.*

