def format_linter_error(error: dict) -> dict:
    return {"line": error["line_number"],
            "column": error["column_number"],
            "message": error["text"],
            "name": error["code"],
            "source": "flake8"
            }


def format_single_linter_file(file_path: str, errors: list) -> dict:
    return {
        "errors": [format_linter_error(error) for error in errors],
        "path": file_path,
        "status": "failed" if errors else "passed",
    }


def format_linter_report(linter_report: dict) -> list:
    """
    Formats a linter report dictionary into a list of
    formatted file error reports.

    Args:
        linter_report (dict): A dictionary where keys are file paths
        and values are lists of error dictionaries.

    Returns:
        list: A list of dictionaries, each representing the formatted
        linter results for a file.
    """
    return [
        format_single_linter_file(file_path, errors)
        for file_path, errors in linter_report.items()
    ]
