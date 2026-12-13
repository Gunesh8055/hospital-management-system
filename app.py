import os
from flask import (
    Flask, render_template, request,
    redirect, url_for, flash
)

from mysql.connector import Error
from database import get_db_connection

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY")


# DASHBOARD

@app.route("/")
def dashboard():
    connection = get_db_connection()

    if connection is None:
        return "Database connection failed", 500

    cursor = connection.cursor(dictionary=True)

    try:
        cursor.execute("SELECT COUNT(*) AS total FROM Patients")
        patients = cursor.fetchone()["total"]

        cursor.execute("SELECT COUNT(*) AS total FROM Doctors")
        doctors = cursor.fetchone()["total"]

        cursor.execute("SELECT COUNT(*) AS total FROM Appointments")
        appointments = cursor.fetchone()["total"]

        return render_template(
            "dashboard.html",
            patients=patients,
            doctors=doctors,
            appointments=appointments
        )

    finally:
        cursor.close()
        connection.close()


# PATIENT MANAGEMENT

@app.route("/patients", methods=["GET", "POST"])
def patients():
    connection = get_db_connection()

    if connection is None:
        return "Database connection failed", 500

    cursor = connection.cursor(dictionary=True)

    try:
        if request.method == "POST":
            name = request.form.get("name", "").strip()
            age = request.form.get("age", "").strip()
            gender = request.form.get("gender", "").strip()
            phone = request.form.get("phone", "").strip()

            if not name:
                flash("Patient name is required.", "error")
            elif age and (not age.isdigit() or not 0 <= int(age) <= 120):
                flash("Enter a valid age between 0 and 120.", "error")
            else:
                try:
                    cursor.execute(
                        """
                        INSERT INTO Patients (Name, Age, Gender, Phone)
                        VALUES (%s, %s, %s, %s)
                        """,
                        (
                            name,
                            int(age) if age else None,
                            gender or None,
                            phone or None
                        )
                    )

                    connection.commit()
                    flash("Patient registered successfully!", "success")
                    return redirect(url_for("patients"))

                except Error as error:
                    connection.rollback()
                    print("Patient insertion error:", error)
                    flash("Unable to register patient.", "error")

        cursor.execute(
            "SELECT * FROM Patients ORDER BY Patient_ID DESC"
        )
        patient_records = cursor.fetchall()

        return render_template(
            "patients.html",
            patients=patient_records,
            selected_patient=None
        )

    finally:
        cursor.close()
        connection.close()


@app.route("/patients/edit/<int:patient_id>", methods=["GET", "POST"])
def edit_patient(patient_id):
    connection = get_db_connection()

    if connection is None:
        return "Database connection failed", 500

    cursor = connection.cursor(dictionary=True)

    try:
        if request.method == "POST":
            name = request.form.get("name", "").strip()
            age = request.form.get("age", "").strip()
            gender = request.form.get("gender", "").strip()
            phone = request.form.get("phone", "").strip()

            if not name:
                flash("Patient name is required.", "error")
            elif age and (not age.isdigit() or not 0 <= int(age) <= 120):
                flash("Enter a valid age between 0 and 120.", "error")
            else:
                try:
                    cursor.execute(
                        """
                        UPDATE Patients
                        SET Name = %s, Age = %s, Gender = %s, Phone = %s
                        WHERE Patient_ID = %s
                        """,
                        (
                            name,
                            int(age) if age else None,
                            gender or None,
                            phone or None,
                            patient_id
                        )
                    )

                    connection.commit()
                    flash("Patient details updated successfully!", "success")
                    return redirect(url_for("patients"))

                except Error as error:
                    connection.rollback()
                    print("Patient update error:", error)
                    flash("Unable to update patient details.", "error")

        cursor.execute(
            "SELECT * FROM Patients WHERE Patient_ID = %s",
            (patient_id,)
        )
        selected_patient = cursor.fetchone()

        if selected_patient is None:
            flash("Patient record not found.", "error")
            return redirect(url_for("patients"))

        cursor.execute(
            "SELECT * FROM Patients ORDER BY Patient_ID DESC"
        )
        patient_records = cursor.fetchall()

        return render_template(
            "patients.html",
            patients=patient_records,
            selected_patient=selected_patient
        )

    finally:
        cursor.close()
        connection.close()


@app.route("/patients/delete/<int:patient_id>", methods=["POST"])
def delete_patient(patient_id):
    connection = get_db_connection()

    if connection is None:
        return "Database connection failed", 500

    cursor = connection.cursor()

    try:
        cursor.execute(
            "DELETE FROM Patients WHERE Patient_ID = %s",
            (patient_id,)
        )

        if cursor.rowcount > 0:
            connection.commit()
            flash("Patient deleted successfully.", "success")
        else:
            flash("Patient record not found.", "error")

    except Error as error:
        connection.rollback()
        print("Patient deletion error:", error)
        flash(
            "Cannot delete this patient because appointments may be linked to this record.",
            "error"
        )

    finally:
        cursor.close()
        connection.close()

    return redirect(url_for("patients"))


# DOCTOR MANAGEMENT

@app.route("/doctors", methods=["GET", "POST"])
def doctors():
    connection = get_db_connection()

    if connection is None:
        return "Database connection failed", 500

    cursor = connection.cursor(dictionary=True)

    try:
        if request.method == "POST":
            name = request.form.get("name", "").strip()
            specialization = request.form.get("specialization", "").strip()
            phone = request.form.get("phone", "").strip()

            if not name:
                flash("Doctor name is required.", "error")
            else:
                try:
                    cursor.execute(
                        """
                        INSERT INTO Doctors (Name, Specialization, Phone)
                        VALUES (%s, %s, %s)
                        """,
                        (name, specialization or None, phone or None)
                    )

                    connection.commit()
                    flash("Doctor added successfully!", "success")
                    return redirect(url_for("doctors"))

                except Error as error:
                    connection.rollback()
                    print("Doctor insertion error:", error)
                    flash("Unable to add doctor.", "error")

        cursor.execute(
            "SELECT * FROM Doctors ORDER BY Doctor_ID DESC"
        )
        doctor_records = cursor.fetchall()

        return render_template(
            "doctors.html",
            doctors=doctor_records,
            selected_doctor=None
        )

    finally:
        cursor.close()
        connection.close()


@app.route("/doctors/edit/<int:doctor_id>", methods=["GET", "POST"])
def edit_doctor(doctor_id):
    connection = get_db_connection()

    if connection is None:
        return "Database connection failed", 500

    cursor = connection.cursor(dictionary=True)

    try:
        if request.method == "POST":
            name = request.form.get("name", "").strip()
            specialization = request.form.get("specialization", "").strip()
            phone = request.form.get("phone", "").strip()

            if not name:
                flash("Doctor name is required.", "error")
            else:
                try:
                    cursor.execute(
                        """
                        UPDATE Doctors
                        SET Name = %s, Specialization = %s, Phone = %s
                        WHERE Doctor_ID = %s
                        """,
                        (name, specialization or None, phone or None, doctor_id)
                    )

                    connection.commit()
                    flash("Doctor details updated successfully!", "success")
                    return redirect(url_for("doctors"))

                except Error as error:
                    connection.rollback()
                    print("Doctor update error:", error)
                    flash("Unable to update doctor details.", "error")

        cursor.execute(
            "SELECT * FROM Doctors WHERE Doctor_ID = %s",
            (doctor_id,)
        )
        selected_doctor = cursor.fetchone()

        if selected_doctor is None:
            flash("Doctor record not found.", "error")
            return redirect(url_for("doctors"))

        cursor.execute(
            "SELECT * FROM Doctors ORDER BY Doctor_ID DESC"
        )
        doctor_records = cursor.fetchall()

        return render_template(
            "doctors.html",
            doctors=doctor_records,
            selected_doctor=selected_doctor
        )

    finally:
        cursor.close()
        connection.close()


@app.route("/doctors/delete/<int:doctor_id>", methods=["POST"])
def delete_doctor(doctor_id):
    connection = get_db_connection()

    if connection is None:
        return "Database connection failed", 500

    cursor = connection.cursor()

    try:
        cursor.execute(
            "DELETE FROM Doctors WHERE Doctor_ID = %s",
            (doctor_id,)
        )

        if cursor.rowcount > 0:
            connection.commit()
            flash("Doctor deleted successfully.", "success")
        else:
            flash("Doctor record not found.", "error")

    except Error as error:
        connection.rollback()
        print("Doctor deletion error:", error)
        flash(
            "Cannot delete this doctor because appointments may be linked to this record.",
            "error"
        )

    finally:
        cursor.close()
        connection.close()

    return redirect(url_for("doctors"))


# APPOINTMENT MANAGEMENT

@app.route("/appointments", methods=["GET", "POST"])
def appointments():
    connection = get_db_connection()

    if connection is None:
        return "Database connection failed", 500

    cursor = connection.cursor(dictionary=True)

    try:
        if request.method == "POST":
            patient_id = request.form.get("patient_id", "").strip()
            doctor_id = request.form.get("doctor_id", "").strip()
            appointment_date = request.form.get("appointment_date", "").strip()

            if not patient_id or not doctor_id or not appointment_date:
                flash("Please complete all appointment fields.", "error")
            else:
                try:
                    cursor.execute(
                        """
                        INSERT INTO Appointments
                            (Patient_ID, Doctor_ID, Date, Status)
                        VALUES (%s, %s, %s, %s)
                        """,
                        (patient_id, doctor_id, appointment_date, "Booked")
                    )

                    connection.commit()
                    flash("Appointment booked successfully!", "success")
                    return redirect(url_for("appointments"))

                except Error as error:
                    connection.rollback()
                    print("Appointment booking error:", error)
                    flash(
                        "Unable to book appointment. Check the selected patient, doctor and date.",
                        "error"
                    )

        cursor.execute(
            "SELECT Patient_ID, Name FROM Patients ORDER BY Name"
        )
        patient_records = cursor.fetchall()

        cursor.execute(
            "SELECT Doctor_ID, Name, Specialization FROM Doctors ORDER BY Name"
        )
        doctor_records = cursor.fetchall()

        cursor.execute(
            """
            SELECT
                A.Appointment_ID,
                A.Patient_ID,
                A.Doctor_ID,
                A.Date,
                A.Status,
                P.Name AS Patient_Name,
                D.Name AS Doctor_Name,
                D.Specialization
            FROM Appointments A
            INNER JOIN Patients P
                ON A.Patient_ID = P.Patient_ID
            INNER JOIN Doctors D
                ON A.Doctor_ID = D.Doctor_ID
            ORDER BY A.Date DESC, A.Appointment_ID DESC
            """
        )
        appointment_records = cursor.fetchall()

        return render_template(
            "appointments.html",
            patients=patient_records,
            doctors=doctor_records,
            appointments=appointment_records
        )

    finally:
        cursor.close()
        connection.close()


@app.route("/appointments/update/<int:appointment_id>", methods=["POST"])
def update_appointment(appointment_id):
    status = request.form.get("status", "").strip()

    allowed_statuses = ["Booked", "Completed", "Cancelled"]

    if status not in allowed_statuses:
        flash("Invalid appointment status.", "error")
        return redirect(url_for("appointments"))

    connection = get_db_connection()

    if connection is None:
        return "Database connection failed", 500

    cursor = connection.cursor()

    try:
        cursor.execute(
            """
            UPDATE Appointments
            SET Status = %s
            WHERE Appointment_ID = %s
            """,
            (status, appointment_id)
        )

        if cursor.rowcount > 0:
            connection.commit()
            flash("Appointment status updated successfully!", "success")
        else:
            flash("Appointment record not found or unchanged.", "error")

    except Error as error:
        connection.rollback()
        print("Appointment update error:", error)
        flash("Unable to update appointment status.", "error")

    finally:
        cursor.close()
        connection.close()

    return redirect(url_for("appointments"))


@app.route("/appointments/delete/<int:appointment_id>", methods=["POST"])
def delete_appointment(appointment_id):
    connection = get_db_connection()

    if connection is None:
        return "Database connection failed", 500

    cursor = connection.cursor()

    try:
        cursor.execute(
            "DELETE FROM Appointments WHERE Appointment_ID = %s",
            (appointment_id,)
        )

        if cursor.rowcount > 0:
            connection.commit()
            flash("Appointment deleted successfully.", "success")
        else:
            flash("Appointment record not found.", "error")

    except Error as error:
        connection.rollback()
        print("Appointment deletion error:", error)
        flash("Unable to delete appointment.", "error")

    finally:
        cursor.close()
        connection.close()

    return redirect(url_for("appointments"))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
