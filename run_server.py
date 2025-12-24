from wsgiref.simple_server import make_server
from server_app import app
import logging

logging.basicConfig(filename='server.log', level=logging.INFO,
                    format='%(asctime)s %(levelname)s %(message)s')

def run():
    host = '127.0.0.1'
    port = 5000
    logging.info(f'Starting WSGI server on {host}:{port}')
    httpd = make_server(host, port, app)
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        logging.info('Server stopped by KeyboardInterrupt')

if __name__ == '__main__':
    run()
