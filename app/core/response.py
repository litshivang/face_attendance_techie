from typing import Any, Dict


def success_response(
    message: str = "Success",
    data: Any = None,
    code: int = 200,
) -> Dict:
    return {
        "responseCode": code,
        "responseMessage": message,
        "success": True,
        "data": data,
    }


def error_response(
    message: str = "Error",
    code: int = 400,
    data: Any = None,
) -> Dict:
    return {
        "responseCode": code,
        "responseMessage": message,
        "success": False,
        "data": data,
    }