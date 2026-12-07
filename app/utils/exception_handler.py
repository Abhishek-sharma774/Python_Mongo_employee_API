from functools import wraps

from fastapi.responses import JSONResponse

from app.core.logger import logger
from app.services.student_services import DuplicateEmailError, NoUpdateDataError
from app.utils.response import error_response


def handle_exceptions(func):

    @wraps(func)
    async def wrapper(*args, **kwargs):
        try:
            return await func(*args, **kwargs)

        except DuplicateEmailError:
            logger.warning("Duplicate email exception handled")

            return JSONResponse(
                status_code=409,
                content=error_response(status_code=409, message="Email already exists"),
            )

        except NoUpdateDataError:
            logger.warning("No update data exception handled")

            return JSONResponse(
                status_code=400,
                content=error_response(
                    status_code=400, message="No fields provided for update"
                ),
            )

        except ValueError:
            logger.warning("Invalid value exception handled")

            return JSONResponse(
                status_code=400,
                content=error_response(status_code=400, message="Invalid input"),
            )

        except Exception:  # noqa: BLE001
            logger.exception("Unexpected error occurred")

            return JSONResponse(
                status_code=500,
                content=error_response(
                    status_code=500, message="Internal server error"
                ),
            )

    return wrapper
