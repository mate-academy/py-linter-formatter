def format_linter_error(error: dict) -> dict:
    statuses = {
        "E": "Error",
        "W": "Warning",
        "F": "Fatal",
        "C": "Convention",
        "R": "Refactor",
    }
    return {
        "line": error["line"],
        "column": error["column"],
        "status": statuses[error["error_code"][0]],
        "error_code": error["error_code"],
        "message": error["message"],
    }


def format_single_linter_file(file_path: str, errors: list) -> dict:
    return {
        "file_path": file_path,
        "errors": [format_linter_error(error) for error in errors],
    }


def format_linter_report(report: dict) -> list:
    return [
        format_single_linter_file(file_path, errors)
        for file_path, errors in report.items()
    ]
