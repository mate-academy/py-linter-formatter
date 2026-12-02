def format_linter_error(error: dict) -> dict:
    return {
        # aquí van las claves nuevas, tomando valores de error
    }


def format_single_linter_file(file_path: str, errors: list) -> dict:
    return {
        # claves con file_path y la lista de errores ya formateados
    }


def format_linter_report(linter_report: dict) -> list:
    result = []
    for file_path, errors in linter_report.items():
        result.append(format_single_linter_file(file_path, errors))
    return result
