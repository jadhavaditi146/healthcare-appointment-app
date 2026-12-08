# HealthCare+ | Doctor Appointment Booking System

A web-based Doctor Appointment Booking System that helps patients explore doctors, request appointments, and look up their appointment history. The application uses **Flask** for server-side routing and form handling, **MySQL** for persistent data storage, and **HTML with Tailwind CSS** for the user interface.

## Project Overview

HealthCare+ brings the main patient-facing clinic workflows into one application:

- Browse doctors and view their specializations.
- Submit an appointment request by providing personal and appointment details.
- View appointment records using an email address or phone number.
- Send a message through the contact form.
- Explore clinic information, services, and working hours.

## Features

### 1. Home page and clinic overview
A landing page introduces the HealthCare+ service and provides navigation to the main sections of the application.

![HealthCare+ homepage](assets/01-homepage.webp)

### 2. Doctors and specialists
Patients can browse the doctor directory and see doctor names and specializations. The home page also highlights selected specialists.

![Specialists preview](assets/02-specialists-preview.webp)

![Doctor directory](assets/04-doctor-directory.webp)

### 3. Services and clinic information
The services section presents the clinic's listed services, emergency contact information, location, and working hours.

![Services and clinic information](assets/03-services-and-clinic-info.webp)

The About page provides the clinic's mission and vision.

![About page](assets/05-about-page.webp)

### 4. Appointment booking
The booking form collects patient details such as name, email, phone number, and age, followed by appointment details such as doctor, date, preferred time, and reason for visit. The submitted request is stored in MySQL.

![Appointment form - personal details](assets/07-appointment-form-personal-details.webp)

![Appointment form - doctor selection](assets/08-appointment-form-doctor-selection.webp)

![Appointment form - appointment details](assets/09-appointment-form-and-assistant.webp)

### 5. Appointment history
Patients can search for their appointment records using the email address or phone number submitted with the booking.

### 6. Contact form
Visitors can send a message through the contact page. Submitted contact details are stored in the database.

![Contact page](assets/06-contact-page.webp)

## Technology Stack

| Layer | Technologies |
|---|---|
| Frontend | HTML, Tailwind CSS |
| Backend | Python, Flask |
| Database | MySQL |
| Database connectivity | MySQL Connector/Python |
| Version control | Git, GitHub |

## Application Architecture

```text
Patient
   |
   v
HTML + Tailwind CSS pages
   |
   v
Flask application (Python)
   |             |
   |             +--> Form handling and server-side routes
   |
   v
MySQL database
   |
   +--> doctors
   +--> appointments
   +--> contacts
```

The browser sends requests to Flask routes. Flask processes submitted form data, communicates with MySQL, and returns the relevant page or confirmation response.

## Database

The application uses a MySQL database named `doctor_appointment`. A starter schema is included at [`database/schema.sql`](database/schema.sql).

### Tables

- **doctors** — stores doctor names and specializations used by the booking form.
- **appointments** — stores patient details, selected doctor, appointment date and time, reason for visit, booking timestamp, and appointment status.
- **contacts** — stores messages submitted through the contact form.

### Create the database

1. Open MySQL Workbench and connect to your local MySQL server.
2. Open `database/schema.sql` from this project package.
3. Execute the script to create the database, tables, and sample doctor records.
4. Ensure the database connection settings in `main.py` match your local MySQL username and password.

> Keep database credentials out of public repositories. Use environment variables or a local configuration file that is excluded from Git.

## Run Locally

### Prerequisites

- Python 3
- MySQL Server and MySQL Workbench
- Git (optional, for cloning the repository)

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd <repository-folder>
```

### 2. Create and activate a virtual environment

**Windows PowerShell**

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

Install the packages required by the project. If a `requirements.txt` file is present in the repository, run:

```powershell
pip install -r requirements.txt
```

If the repository does not contain a dependency file, install the dependencies listed/imported by `main.py` before starting the application.

### 4. Set up MySQL

Run `database/schema.sql` in MySQL Workbench, then verify that the database name and credentials used by `get_db_connection()` in `main.py` match your local MySQL setup.

### 5. Start the Flask application

```powershell
python main.py
```

Open the local address printed by Flask in your browser (commonly `http://127.0.0.1:5000`).

## Project Structure

```text
healthcare-appointment-app/
├── main.py
├── Templates/
├── static/
├── database/
│   └── schema.sql
├── assets/
│   ├── 01-homepage.webp
│   ├── 02-specialists-preview.webp
│   ├── 03-services-and-clinic-info.webp
│   ├── 04-doctor-directory.webp
│   ├── 05-about-page.webp
│   ├── 06-contact-page.webp
│   ├── 07-appointment-form-personal-details.webp
│   ├── 08-appointment-form-doctor-selection.webp
│   └── 09-appointment-form-and-assistant.webp
└── README.md
```

The project may contain additional files or folders depending on the repository version.

## Future Improvements

- Add patient accounts and secure authentication.
- Prevent double-booking by validating doctor availability and enforcing database-level constraints.
- Add appointment cancellation and rescheduling.
- Add automated email or SMS notifications.
- Add an administrative dashboard for managing doctors and appointment requests.

## Author

**Aditi Jadhav**

- GitHub: [jadhavaditi146](https://github.com/jadhavaditi146)
