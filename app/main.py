def format_linter_error(error: dict) -> dict:
    return {
        "line": error["line_number"],
        "column": error["column_number"],
        "message": error["text"],
        "name": error["code"],
        "source": "flake8",
    }


def format_single_linter_file(file_path: str, errors: list) -> dict:
    errors_ = [format_linter_error(error) for error in errors]
    return {
        "errors": errors_, "path": file_path,
        "status": "failed",
    }


def format_linter_report(linter_report: dict) -> list:
    return [format_single_linter_file(k, v) for k, v in linter_report.items() if
        v is not None]
