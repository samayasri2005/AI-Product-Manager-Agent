import io
import json
from typing import Any

from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas


def export_json(report: dict[str, Any]) -> bytes:
    return json.dumps(report, indent=2).encode("utf-8")


def export_markdown(report: dict[str, Any]) -> str:
    lines = [f"# Startup Builder Report: {report['idea']}", ""]
    section_titles = {
        "market_research": "Market Research",
        "prd": "PRD",
        "features": "Features",
        "architecture": "Architecture",
        "database": "Database",
        "apis": "APIs",
        "ai_design": "AI Design",
        "security": "Security",
        "costs": "Costs",
        "roadmap": "Roadmap",
        "project_structure": "Project Folder Structure",
        "deployment_strategy": "Deployment Strategy",
    }
    for key, title in section_titles.items():
        lines.extend([f"## {title}", "", "```json", json.dumps(report[key], indent=2), "```", ""])
    return "\n".join(lines)


def export_pdf(report: dict[str, Any]) -> bytes:
    buffer = io.BytesIO()
    pdf = canvas.Canvas(buffer, pagesize=letter)
    width, height = letter
    y = height - 48
    pdf.setFont("Helvetica-Bold", 14)
    pdf.drawString(40, y, f"Startup Builder Report: {report['idea'][:80]}")
    y -= 30
    pdf.setFont("Helvetica", 9)
    for line in export_markdown(report).splitlines():
        if y < 50:
            pdf.showPage()
            pdf.setFont("Helvetica", 9)
            y = height - 48
        pdf.drawString(40, y, line[:115])
        y -= 12
    pdf.save()
    return buffer.getvalue()
