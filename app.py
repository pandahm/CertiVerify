from flask import Flask, render_template, request, redirect, url_for, flash, send_file
from database import init_db, add_certificate, get_certificates, get_certificate, revoke_certificate, delete_certificate
from io import BytesIO
import qrcode
import uuid
import os
from datetime import date
from reportlab.pdfgen import canvas

app = Flask(__name__)
app.secret_key = "certiverify-college-project"

init_db()

@app.route("/")
def home():
    certificates = get_certificates()
    total = len(certificates)
    valid = sum(1 for c in certificates if c["status"] == "Valid")
    revoked = sum(1 for c in certificates if c["status"] == "Revoked")

    return render_template(
        "index.html",
        certificates=certificates,
        total=total,
        valid=valid,
        revoked=revoked
    )

@app.route("/add", methods=["POST"])
def add():
    data = {
        "certificate_id": "CV-" + uuid.uuid4().hex[:10].upper(),
        "student_name": request.form.get("student_name", "").strip(),
        "usn": request.form.get("usn", "").strip(),
        "email": request.form.get("email", "").strip(),
        "phone": request.form.get("phone", "").strip(),
        "department": request.form.get("department", "").strip(),
        "semester": request.form.get("semester", "").strip(),
        "academic_year": request.form.get("academic_year", "").strip(),
        "course": request.form.get("course", "").strip(),
        "title": request.form.get("title", "").strip(),
        "category": request.form.get("category", "").strip(),
        "description": request.form.get("description", "").strip(),
        "institution": request.form.get("institution", "").strip(),
        "authority": request.form.get("authority", "").strip(),
        "issue_date": request.form.get("issue_date", ""),
        "expiry_date": request.form.get("expiry_date", ""),
        "grade": request.form.get("grade", "").strip(),
        "skills": request.form.get("skills", "").strip(),
        "status": "Valid"
    }

    if not data["student_name"] or not data["usn"] or not data["title"]:
        flash("Please enter student name, USN and certificate title.")
        return redirect(url_for("home"))

    add_certificate(data)
    flash("Certificate created successfully!")
    return redirect(url_for("home"))

@app.route("/verify", methods=["GET", "POST"])
def verify():
    certificate = None
    searched = False

    if request.method == "POST":
        certificate_id = request.form.get("certificate_id", "").strip()
        certificate = get_certificate(certificate_id)
        searched = True

    return render_template(
        "verify.html",
        certificate=certificate,
        searched=searched
    )

@app.route("/qr/<certificate_id>")
def qr_code(certificate_id):
    verify_url = url_for("verify", _external=True)
    qr = qrcode.make(verify_url)
    buffer = BytesIO()
    qr.save(buffer, format="PNG")
    buffer.seek(0)
    return send_file(buffer, mimetype="image/png")

@app.route("/pdf/<certificate_id>")
def download_pdf(certificate_id):
    certificate = get_certificate(certificate_id)
    if not certificate:
        flash("Certificate not found.")
        return redirect(url_for("home"))

    buffer = BytesIO()
    pdf = canvas.Canvas(buffer)
    pdf.setTitle("Certificate")

    pdf.setFont("Helvetica-Bold", 22)
    pdf.drawCentredString(300, 780, "CERTIFICATE")

    pdf.setFont("Helvetica", 12)
    pdf.drawCentredString(300, 740, "This certificate is awarded to")
    pdf.setFont("Helvetica-Bold", 18)
    pdf.drawCentredString(300, 700, certificate["student_name"])

    pdf.setFont("Helvetica", 12)
    pdf.drawCentredString(300, 665, "For successfully completing")
    pdf.setFont("Helvetica-Bold", 16)
    pdf.drawCentredString(300, 635, certificate["title"])

    pdf.setFont("Helvetica", 10)
    pdf.drawString(60, 560, "Certificate ID: " + certificate["certificate_id"])
    pdf.drawString(60, 540, "USN: " + certificate["usn"])
    pdf.drawString(60, 520, "Department: " + certificate["department"])
    pdf.drawString(60, 500, "Institution: " + certificate["institution"])
    pdf.drawString(60, 480, "Issue Date: " + certificate["issue_date"])
    pdf.drawString(60, 460, "Status: " + certificate["status"])

    pdf.showPage()
    pdf.save()
    buffer.seek(0)

    return send_file(
        buffer,
        as_attachment=True,
        download_name=certificate["certificate_id"] + ".pdf",
        mimetype="application/pdf"
    )

@app.route("/revoke/<certificate_id>", methods=["POST"])
def revoke(certificate_id):
    revoke_certificate(certificate_id)
    flash("Certificate revoked.")
    return redirect(url_for("home"))

@app.route("/delete/<certificate_id>", methods=["POST"])
def delete(certificate_id):
    delete_certificate(certificate_id)
    flash("Certificate deleted.")
    return redirect(url_for("home"))

if __name__ == "__main__":
    app.run(debug=True)