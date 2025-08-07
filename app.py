from flask import Flask
from flasgger import Swagger
from routes.comments import comments_bp

app = Flask(__name__)

# Initialize Swagger UI
swagger = Swagger(app)

# Register the comments blueprint
app.register_blueprint(comments_bp)

if __name__ == '__main__':
    app.run(debug=True)
