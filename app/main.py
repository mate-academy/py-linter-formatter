def format_linter_error(error: dict) -> dict:
    return {
        key: error[key]
        for key in ("line", "column", "error_code", "message")
    }


def format_single_file_report(file_path: str, errors: list) -> dict:
    return {
        "file_path": file_path,
        "errors": [format_linter_error(error) for error in errors],
    }


def format_linter_report(linter_report: dict) -> list:
    return [
        format_single_file_report(file_path, errors)
        for file_path, errors in linter_report.items()
    ]
