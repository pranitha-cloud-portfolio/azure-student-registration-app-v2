
import os
import psycopg
from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = os.environ.get("FLASK_SECRET_KEY", "local-development-key")


def get_db_connection():
    return psycopg.connect(
        host=os.environ.get("DB_HOST"),
        dbname=os.environ.get("DB_NAME", "postgres"),
        user=os.environ.get("DB_USER"),
        password=os.environ.get("DB_PASSWORD"),
        port=os.environ.get("DB_PORT", "5432"),
        sslmode=os.environ.get("DB_SSLMODE", "require")
    )


@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":
        full_name = request.form.get("full_name", "").strip()
        email = request.form.get("email", "").strip()
        phone = request.form.get("phone", "").strip()
        course = request.form.get("course", "").strip()
        address = request.form.get("address", "").strip()

        if not all([full_name, email, phone, course]):
            flash("Please fill in all required fields.", "danger")
            return redirect(url_for("home"))

        try:
            with get_db_connection() as connection:
                with connection.cursor() as cursor:
                    cursor.execute(
                        """
                        INSERT INTO students
                        (full_name, email, phone, course, address)
                        VALUES (%s, %s, %s, %s, %s)
                        """,
                        (full_name, email, phone, course, address)
                    )

            flash("Student registered successfully!", "success")

        except psycopg.errors.UniqueViolation:
            flash("This email address is already registered.", "warning")

        except Exception:
            app.logger.exception("Student registration failed")
            flash("Unable to register student. Please try again.", "danger")

        return redirect(url_for("home"))

    try:
        with get_db_connection() as connection:
            with connection.cursor() as cursor:
                cursor.execute(
                    """
                    SELECT student_id, full_name, email,
                           phone, course, address
                    FROM students
                    ORDER BY student_id DESC
                    """
                )
                students = cursor.fetchall()

    except Exception:
        app.logger.exception("Unable to fetch student records")
        students = []
        flash("Unable to load student records.", "danger")

    return render_template("index.html", students=students)


@app.route("/edit/<int:student_id>", methods=["GET", "POST"])
def edit_student(student_id):

    if request.method == "POST":
        full_name = request.form.get("full_name", "").strip()
        email = request.form.get("email", "").strip()
        phone = request.form.get("phone", "").strip()
        course = request.form.get("course", "").strip()
        address = request.form.get("address", "").strip()

        try:
            with get_db_connection() as connection:
                with connection.cursor() as cursor:
                    cursor.execute(
                        """
                        UPDATE students
                        SET full_name = %s,
                            email = %s,
                            phone = %s,
                            course = %s,
                            address = %s
                        WHERE student_id = %s
                        """,
                        (full_name, email, phone, course, address, student_id)
                    )

                    if cursor.rowcount == 0:
                        flash("Student record not found.", "warning")
                    else:
                        flash("Student updated successfully!", "success")

        except psycopg.errors.UniqueViolation:
            flash("This email address is already registered.", "warning")

        except Exception:
            app.logger.exception("Student update failed")
            flash("Unable to update student.", "danger")

        return redirect(url_for("home"))

    with get_db_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(
                """
                SELECT student_id, full_name, email, phone, course, address
                FROM students
                WHERE student_id = %s
                """,
                (student_id,)
            )
            student = cursor.fetchone()

    if student is None:
        flash("Student record not found.", "warning")
        return redirect(url_for("home"))

    return render_template("edit.html", student=student)


@app.route("/delete/<int:student_id>", methods=["POST"])
def delete_student(student_id):

    try:
        with get_db_connection() as connection:
            with connection.cursor() as cursor:
                cursor.execute(
                    "DELETE FROM students WHERE student_id = %s",
                    (student_id,)
                )

                if cursor.rowcount == 0:
                    flash("Student record not found.", "warning")
                else:
                    flash("Student deleted successfully!", "success")

    except Exception:
        app.logger.exception("Student deletion failed")
        flash("Unable to delete student.", "danger")

    return redirect(url_for("home"))

@app.route("/health")
def health():
    return {
        "status": "healthy",
        "application": "Student Registration Application"
    }, 200


@app.route("/db-check")
def db_check():
    try:
        with get_db_connection() as connection:
            with connection.cursor() as cursor:
                cursor.execute("SELECT version()")
                database_version = cursor.fetchone()[0]

        return {
            "status": "connected",
            "database": os.environ.get("DB_NAME", "postgres"),
            "message": "PostgreSQL connection successful",
            "version": database_version
        }, 200

    except Exception:
        app.logger.exception("Database connection failed")
        return {
            "status": "error",
            "message": "Database connection failed. Check application logs."
        }, 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
