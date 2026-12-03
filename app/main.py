def format_linter_error(error: dict) -> dict:
    return {
        "line": error.get("line_number"),
        "column": error.get("column_number"),
        "message": error.get("text"),
        "name": error.get("code"),
        "source": "flake8",
    }


def format_single_linter_file(file_path: str, errors: list) -> dict:
    return {
        "errors": [format_linter_error(error) for error in errors
                   if error["filename"] == file_path],
        "path": file_path,
        "status": "passed"
        if not any([
            error for error in errors
            if error["filename"] == file_path])
        else "failed"}


def format_linter_report(linter_report: dict) -> list:
    return [
        {
            "errors": [{
                "line": error["line_number"],
                "column": error["column_number"],
                "message": error["text"],
                "name": error["code"],
                "source": "flake8",
            } for error in errors],
            "path": k,
            "status": "failed" if errors else "passed",
        } for k, errors in linter_report.items()]
