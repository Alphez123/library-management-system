from rest_framework.views import exception_handler


def custom_exception_handler(exc, context):
    response = exception_handler(exc, context)

    if response is not None:
        error_codes = {
            400: "BAD_REQUEST",
            401: "UNAUTHORIZED",
            403: "FORBIDDEN",
            404: "NOT_FOUND",
            405: "METHOD_NOT_ALLOWED",
            409: "CONFLICT",
            503: "SERVICE_UNAVAILABLE",
        }

        error_code = error_codes.get(
            response.status_code,
            "SERVER_ERROR" if response.status_code >= 500 else "API_ERROR"
        )

        response.data = {
            "code": error_code,
            "message": str(response.data),
        }

    return response