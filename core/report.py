def generate_markdown_report(repo_url, all_results):
    """
    Generate markdown report for code review results.
    """

    report = f"# AI Code Review Report\n\n"
    report += f"Repository: {repo_url}\n\n"

    for file_path, review_results in all_results:

        file_name = file_path.split("\\")[-1]

        report += f"## File: {file_name}\n\n"

        for item in review_results:
            report += f"**Issue:** {item.get('issue')}\n\n"
            report += f"**Severity:** {item.get('severity')}\n\n"
            report += f"**Confidence:** {item.get('confidence')}\n\n"
            report += f"**Suggestion:** {item.get('suggestion')}\n\n"
            report += "---\n\n"

    return report