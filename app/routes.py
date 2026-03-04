from flask import Blueprint, request, jsonify
from .db import db
from .models import ProvisionLog
from .validators import is_valid_email, is_valid_version
from flask import render_template, redirect, url_for

api = Blueprint("api", __name__)


@api.route("/health", methods=["GET"])
def health_check():
    return jsonify({"status": "API running"}), 200


@api.route("/provision", methods=["POST"])
def provision_site():
    data = request.get_json()

    if not data:
        return jsonify({"error": "Invalid JSON body"}), 400

    username = data.get("username")
    email = data.get("email")
    wordpress_version = data.get("wordpress_version")

    if not username or not email or not wordpress_version:
        return jsonify({"error": "All fields are required"}), 400

    if not is_valid_email(email):
        return jsonify({"error": "Invalid email format"}), 400

    if not is_valid_version(wordpress_version):
        return jsonify({"error": "Invalid WordPress version format"}), 400

    new_log = ProvisionLog(
        username=username,
        email=email,
        wordpress_version=wordpress_version
    )

    db.session.add(new_log)
    db.session.commit()

    return jsonify({
        "message": "Provisioning request logged successfully",
        "request_id": new_log.request_id,
        "timestamp": new_log.created_at
    }), 201


@api.route("/logs", methods=["GET"])
def get_all_logs():
    logs = ProvisionLog.query.order_by(ProvisionLog.created_at.desc()).all()

    result = []
    for log in logs:
        result.append({
            "request_id": log.request_id,
            "username": log.username,
            "email": log.email,
            "wordpress_version": log.wordpress_version,
            "timestamp": log.created_at
        })

    return jsonify(result), 200


@api.route("/logs/<request_id>", methods=["GET"])
def get_single_log(request_id):
    log = ProvisionLog.query.filter_by(request_id=request_id).first()

    if not log:
        return jsonify({"error": "Log not found"}), 404

    return jsonify({
        "request_id": log.request_id,
        "username": log.username,
        "email": log.email,
        "wordpress_version": log.wordpress_version,
        "timestamp": log.created_at
    }), 200


@api.route("/")
def home():
    return render_template("index.html")


@api.route("/provision-form", methods=["POST"])
def provision_form():
    username = request.form.get("username")
    email = request.form.get("email")
    wordpress_version = request.form.get("wordpress_version")

    new_log = ProvisionLog(
        username=username,
        email=email,
        wordpress_version=wordpress_version
    )

    db.session.add(new_log)
    db.session.commit()

    return redirect(url_for("api.logs_view"))


@api.route("/logs-view")
def logs_view():
    logs = ProvisionLog.query.order_by(ProvisionLog.created_at.desc()).all()
    return render_template("logs.html", logs=logs)