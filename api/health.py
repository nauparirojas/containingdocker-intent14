from django.db import connection
from django.db.utils import OperationalError
from django.http import JsonResponse


def health_check(request):
    try:
        connection.ensure_connection()
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1;")
            cursor.fetchone()
        return JsonResponse({"status": "ok", "database": "connected"}, status=200)
    except OperationalError as exc:
        return JsonResponse(
            {"status": "error", "database": "unreachable", "detail": str(exc)},
            status=503,
        )