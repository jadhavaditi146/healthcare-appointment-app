CREATE DATABASE IF NOT EXISTS doctor_appointment;
USE doctor_appointment;

CREATE TABLE IF NOT EXISTS doctors (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(120) NOT NULL,
    specialization VARCHAR(120) NOT NULL
);

CREATE TABLE IF NOT EXISTS appointments (
    id INT AUTO_INCREMENT PRIMARY KEY,
    full_name VARCHAR(150) NOT NULL,
    email VARCHAR(255) NOT NULL,
    phone VARCHAR(30) NOT NULL,
    age INT NULL,
    doctor_id INT NOT NULL,
    appointment_date DATE NOT NULL,
    appointment_time TIME NOT NULL,
    message TEXT NULL,
    booking_time DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    status VARCHAR(30) NOT NULL DEFAULT 'Pending',
    CONSTRAINT fk_appointments_doctor
        FOREIGN KEY (doctor_id) REFERENCES doctors(id)
);

CREATE TABLE IF NOT EXISTS contacts (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(150) NOT NULL,
    email VARCHAR(255) NOT NULL,
    phone VARCHAR(30) NULL,
    subject VARCHAR(255) NULL,
    message TEXT NOT NULL,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- Sample doctors matching the choices visible in the appointment form.
INSERT INTO doctors (name, specialization)
SELECT 'Dr. Rahul Sharma', 'Cardiologist'
WHERE NOT EXISTS (
    SELECT 1 FROM doctors WHERE name = 'Dr. Rahul Sharma'
);

INSERT INTO doctors (name, specialization)
SELECT 'Dr. Priya Mehta', 'Dermatologist'
WHERE NOT EXISTS (
    SELECT 1 FROM doctors WHERE name = 'Dr. Priya Mehta'
);

INSERT INTO doctors (name, specialization)
SELECT 'Dr. Amit Verma', 'Neurologist'
WHERE NOT EXISTS (
    SELECT 1 FROM doctors WHERE name = 'Dr. Amit Verma'
);

INSERT INTO doctors (name, specialization)
SELECT 'Dr. Sneha Patil', 'Gynecologist'
WHERE NOT EXISTS (
    SELECT 1 FROM doctors WHERE name = 'Dr. Sneha Patil'
);

INSERT INTO doctors (name, specialization)
SELECT 'Dr. Karan Shah', 'Orthopedic'
WHERE NOT EXISTS (
    SELECT 1 FROM doctors WHERE name = 'Dr. Karan Shah'
);
