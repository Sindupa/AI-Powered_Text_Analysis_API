
from flask import Blueprint, request, jsonify
import json
import sqlite3

from app.nlp import (
    analyze_sentiment,
    extract_keywords,
    summarize_text
)

from app.database import save_analysis, get_all_analyses


main = Blueprint("main", __name__)


@main.route("/analyze", methods=["POST"])
def analyze():

    # Check JSON request
    if not request.is_json:
        return jsonify({"error": "Content-Type must be application/json"}), 400

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Invalid JSON request"}), 400

    # Validate text
    text = data.get("text")

    if not isinstance(text, str) or not text.strip():
        return jsonify({"error": "Text is required"}), 400

    if len(text) > 5000:
        return jsonify({"error": "Text must not exceed 5000 characters"}), 400

    try:
        # Perform NLP analysis
        sentiment = analyze_sentiment(text)
        keywords = extract_keywords(text)
        summary = summarize_text(text)

        if not summary:
            summary = text

        # Save results in database
        analysis_id = save_analysis(
            text,
            sentiment,
            json.dumps(keywords),
            summary
        )

        # Return response
        return jsonify({
            "id": analysis_id,
            "sentiment": sentiment,
            "keywords": keywords,
            "summary": summary
        }), 200

    except (sqlite3.Error, Exception):
        return jsonify({"error": "Analysis failed. Please try again."}), 500

@main.route("/history", methods=["GET"])
def history():

    try:
        analyses = get_all_analyses()

        # Convert stored keywords from JSON strings to lists
        for analysis in analyses:
            analysis["keywords"] = json.loads(analysis["keywords"])

        return jsonify({
            "total": len(analyses),
            "history": analyses
        }), 200

    except (sqlite3.Error, ValueError):
        return jsonify({
            "error": "Could not retrieve analysis history"
        }), 500

@main.route("/health", methods=["GET"])
def health():

    try:
        # Check database connection
        conn = sqlite3.connect("text_analysis.db")
        conn.execute("SELECT 1")
        conn.close()

        return jsonify({
            "status": "healthy",
            "database": "connected"
        }), 200

    except sqlite3.Error:

        return jsonify({
            "status": "unhealthy",
            "database": "disconnected"
        }), 500