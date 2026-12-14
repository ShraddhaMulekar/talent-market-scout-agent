from pathlib import Path


def save_market_report(report):

    # Create the reports folder
    output_folder = Path("reports")
    output_folder.mkdir(exist_ok=True)

    # Save report as JSON
    json_content = report.model_dump_json(indent=4)

    json_path = output_folder / "market_report.json"
    json_path.write_text(json_content, encoding="utf-8")

    # Prepare Markdown content
    markdown_content = f"# Talent Market Report\n\n"

    markdown_content += f"## Summary\n{report.summary}\n\n"

    markdown_content += "## Market Insights\n"
    for insight in report.insights:
        markdown_content += (
            f"- {insight.insight} "
            f"(Confidence: {insight.confidence})\n"
        )

    markdown_content += "\n## Recommendations\n"
    for recommendation in report.recommendations:
        markdown_content += f"- {recommendation}\n"

    markdown_content += f"\n## Market Outlook\n{report.outlook}\n\n"
    markdown_content += f"**Reason:** {report.outlook_reason}\n"

    markdown_content += "\n## Run Notes\n"

    for note in report.run_notes:
        markdown_content += f"- {note}\n"

    # Save report as Markdown
    markdown_path = output_folder / "market_report.md"
    markdown_path.write_text(markdown_content, encoding="utf-8")

    return {
        "json_file": str(json_path),
        "markdown_file": str(markdown_path)
    }
