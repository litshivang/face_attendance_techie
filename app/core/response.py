from typing import Any, Dict, Tuple

def make_response(
    code: int,
    message: str,
    status: int,
    flag: bool,
    data: Any = None,
) -> Tuple[Dict[str, Any], int]:
    return {
        "code": code,
        "message": message,
        "status": status,
        "flag": flag,
        "data": data,
    }, status
