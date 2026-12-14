from rest_framework.exceptions import NotFound
from config.exceptions import custom_exception_handler
from rest_framework.test import APITestCase, APIRequestFactory
from rest_framework.request import Request

from config.pagination import StandardResultsSetPagination


class HealthCheckTest(APITestCase):

    def test_health_check(self):
        response = self.client.get('/health')

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data['status'], 'ok')
        self.assertEqual(response.data['database'], 'not_configured')

    def test_openapi_schema(self):
        response = self.client.get('/api/schema/')

        self.assertEqual(response.status_code, 200)

    def test_swagger_documentation(self):
        response = self.client.get('/api/docs/')

        self.assertEqual(response.status_code, 200)


class PaginationTest(APITestCase):

    def setUp(self):
        self.factory = APIRequestFactory()
        self.items = list(range(1, 106))

    def test_default_page_size(self):
        request = Request(self.factory.get('/items/'))

        paginator = StandardResultsSetPagination()
        page = paginator.paginate_queryset(
            self.items, request, view=None
        )

        self.assertEqual(len(page), 20)

    def test_maximum_page_size(self):
        request = Request(
            self.factory.get('/items/?limit=200')
        )

        paginator = StandardResultsSetPagination()
        page = paginator.paginate_queryset(
            self.items, request, view=None
        )

        self.assertEqual(len(page), 100)
class ExceptionHandlerTest(APITestCase):

    def test_not_found_error_format(self):
        exception = NotFound("Resource not found")

        response = custom_exception_handler(exception, {})

        self.assertEqual(response.status_code, 404)
        self.assertEqual(response.data['code'], 'NOT_FOUND')
        self.assertIn(
            'Resource not found',
            response.data['message']
        )