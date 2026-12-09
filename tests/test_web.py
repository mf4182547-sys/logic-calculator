import io
import json
import unittest

from logic_calculator.web import application


def call_wsgi(method='GET', path='/', body=b'', content_type=''):
    environ = {
        'REQUEST_METHOD': method,
        'PATH_INFO': path,
        'CONTENT_TYPE': content_type,
        'CONTENT_LENGTH': str(len(body)),
        'wsgi.input': io.BytesIO(body),
    }
    captured = {}

    def start_response(status, headers):
        captured['status'] = status
        captured['headers'] = dict(headers)

    output = b''.join(application(environ, start_response))
    return captured, output


class WSGITests(unittest.TestCase):
    def test_homepage_served(self):
        response, body = call_wsgi()
        self.assertEqual(response['status'], '200 OK')
        self.assertIn(b'Logic Calculator', body)

    def test_health_endpoint(self):
        response, body = call_wsgi(path='/api/health')
        self.assertEqual(response['status'], '200 OK')
        self.assertEqual(json.loads(body), {'status': 'ok'})

    def test_calculation_endpoint(self):
        body = json.dumps({'expression': 'P ^ Q'}).encode()
        response, payload = call_wsgi('POST', '/api/evaluate', body, 'application/json')
        data = json.loads(payload)
        self.assertEqual(response['status'], '200 OK')
        self.assertEqual(data['status'], 'success')
        self.assertEqual(len(data['table_data']), 4)

    def test_invalid_expression_is_bad_request(self):
        body = json.dumps({'expression': 'P$Q'}).encode()
        response, payload = call_wsgi('POST', '/api/evaluate', body, 'application/json')
        self.assertEqual(response['status'], '400 Bad Request')
        self.assertEqual(json.loads(payload)['status'], 'error')

    def test_invalid_json_is_bad_request(self):
        response, _ = call_wsgi('POST', '/api/evaluate', b'{bad json', 'application/json')
        self.assertEqual(response['status'], '400 Bad Request')

    def test_wrong_content_type(self):
        response, _ = call_wsgi('POST', '/api/evaluate', b'{}', 'text/plain')
        self.assertEqual(response['status'], '415 Unsupported Media Type')

    def test_unknown_route(self):
        response, _ = call_wsgi(path='/missing')
        self.assertEqual(response['status'], '404 Not Found')

    def test_oversized_request(self):
        body = b' ' * 8193
        response, _ = call_wsgi('POST', '/api/evaluate', body, 'application/json')
        self.assertEqual(response['status'], '413 Payload Too Large')


if __name__ == '__main__':
    unittest.main()
