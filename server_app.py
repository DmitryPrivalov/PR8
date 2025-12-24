from flask import Flask, jsonify, abort, Response, request
from models import SessionLocal, Example

app = Flask(__name__)


@app.route('/examples', methods=['GET'])
def list_examples():
    session = SessionLocal()
    items = session.query(Example).all()
    session.close()
    return jsonify([{'id': i.id, 'title': i.title, 'description': i.description} for i in items])


@app.route('/', methods=['GET'])
def index():
    html = """
    <html>
      <head><title>Project DB</title></head>
      <body>
        <h1>Проект: Подключение к БД</h1>
        <p>Список примеров: <a href="/examples">/examples</a></p>
      </body>
    </html>
    """
    return Response(html, mimetype='text/html')


@app.route('/examples/<int:item_id>', methods=['GET'])
def get_example(item_id):
    session = SessionLocal()
    item = session.get(Example, item_id)
    session.close()
    if item is None:
        abort(404)
    return jsonify({'id': item.id, 'title': item.title, 'description': item.description})


@app.route('/examples', methods=['POST'])
def create_example():
    data = request.get_json() or {}
    title = data.get('title')
    if not title:
        abort(400, 'Field "title" is required')
    session = SessionLocal()
    ex = Example(title=title, description=data.get('description'))
    session.add(ex)
    session.commit()
    session.refresh(ex)
    res = {'id': ex.id, 'title': ex.title, 'description': ex.description}
    session.close()
    return jsonify(res), 201


@app.route('/examples/<int:item_id>', methods=['PUT'])
def update_example(item_id):
    data = request.get_json() or {}
    session = SessionLocal()
    item = session.get(Example, item_id)
    if item is None:
        session.close()
        abort(404)
    if 'title' in data and data['title']:
        item.title = data['title']
    if 'description' in data:
        item.description = data['description']
    session.add(item)
    session.commit()
    res = {'id': item.id, 'title': item.title, 'description': item.description}
    session.close()
    return jsonify(res)


@app.route('/examples/<int:item_id>', methods=['DELETE'])
def delete_example(item_id):
    session = SessionLocal()
    item = session.get(Example, item_id)
    if item is None:
        session.close()
        abort(404)
    session.delete(item)
    session.commit()
    session.close()
    return ('', 204)


@app.route('/openapi.json', methods=['GET'])
def openapi_spec():
    spec = {
        "openapi": "3.0.0",
        "info": {"title": "Project DB API", "version": "1.0"},
        "paths": {},
        "components": {"schemas": {"Example": {"type": "object", "properties": {"id": {"type": "integer"}, "title": {"type": "string"}, "description": {"type": "string"}}}}}
    }

    # /examples
    spec['paths']['/examples'] = {
        'get': {
            'summary': 'List examples',
            'responses': {'200': {'description': 'OK'}}
        },
        'post': {
            'summary': 'Create example',
            'requestBody': {
                'content': {
                    'application/json': {
                        'schema': {
                            'type': 'object',
                            'properties': {
                                'title': {'type': 'string'},
                                'description': {'type': 'string'}
                            },
                            'required': ['title']
                        }
                    }
                }
            },
            'responses': {'201': {'description': 'Created'}}
        }
    }

    # /examples/{id}
    spec['paths']['/examples/{id}'] = {
        'get': {
            'summary': 'Get example',
            'parameters': [{'name': 'id', 'in': 'path', 'required': True, 'schema': {'type': 'integer'}}],
            'responses': {'200': {'description': 'OK'}, '404': {'description': 'Not found'}}
        },
        'put': {
            'summary': 'Update example',
            'parameters': [{'name': 'id', 'in': 'path', 'required': True, 'schema': {'type': 'integer'}}],
            'requestBody': {
                'content': {
                    'application/json': {
                        'schema': {
                            'type': 'object',
                            'properties': {
                                'title': {'type': 'string'},
                                'description': {'type': 'string'}
                            }
                        }
                    }
                }
            },
            'responses': {'200': {'description': 'Updated'}}
        },
        'delete': {
            'summary': 'Delete example',
            'parameters': [{'name': 'id', 'in': 'path', 'required': True, 'schema': {'type': 'integer'}}],
            'responses': {'204': {'description': 'Deleted'}}
        }
    }

    return jsonify(spec)


@app.route('/docs', methods=['GET'])
def swagger_ui():
    html = '''
    <!doctype html>
    <html>
      <head>
        <title>Swagger UI</title>
        <link rel="stylesheet" href="https://unpkg.com/swagger-ui-dist@4/swagger-ui.css">
      </head>
      <body>
        <div id="swagger-ui"></div>
        <script src="https://unpkg.com/swagger-ui-dist@4/swagger-ui-bundle.js"></script>
        <script>
          const ui = SwaggerUIBundle({
            url: '/openapi.json',
            dom_id: '#swagger-ui',
          });
        </script>
      </body>
    </html>
    '''
    return Response(html, mimetype='text/html')


if __name__ == '__main__':
    app.run(debug=True)
