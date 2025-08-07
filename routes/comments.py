from flask import Blueprint, request, jsonify
from config import get_connection
from utils.auth import check_user
from flasgger import swag_from

comments_bp = Blueprint('comments', __name__)

@comments_bp.route('/comments', methods=['GET'])
@swag_from({
    'tags': ['Comments'],
    'summary': 'Get all comments',
    'description': 'Returns a list of all comments from the view',
    'responses': {
        200: {
            'description': 'List of comments',
            'examples': {
                'application/json': [
                    {
                        "CommentID": 1,
                        "TrailID": 1,
                        "UserID": 2,
                        "CommentText": "Great place!",
                        "CreatedAt": "2025-08-01 12:00:00",
                        "UpdatedAt": None
                    }
                ]
            }
        }
    }
})
def get_comments():
    try:
        db = get_connection()
        if db is None:
            return jsonify({"error": "Database connection failed"}), 500

        cursor = db.cursor()
        cursor.execute("SELECT * FROM CW2.View_Comments")
        rows = cursor.fetchall()

        results = []
        for row in rows:
            results.append({
                "CommentID": row.CommentID,
                "TrailID": row.TrailID,
                "UserID": row.UserID,
                "CommentText": row.CommentText,
                "CreatedAt": str(row.CreatedAt),
                "UpdatedAt": str(row.UpdatedAt) if row.UpdatedAt else None
            })

        return jsonify(results)

    except Exception as e:
        return jsonify({"error": str(e)}), 500


@comments_bp.route('/comments', methods=['POST'])
@swag_from({
    'tags': ['Comments'],
    'summary': 'Post a new comment',
    'parameters': [
        {
            'name': 'body',
            'in': 'body',
            'required': True,
            'schema': {
                'type': 'object',
                'properties': {
                    'email': {'type': 'string'},
                    'password': {'type': 'string'},
                    'trail_id': {'type': 'integer'},
                    'comment': {'type': 'string'}
                },
                'required': ['email', 'password', 'trail_id', 'comment']
            }
        }
    ],
    'responses': {
        201: {'description': 'Comment posted successfully'},
        401: {'description': 'Authentication failed'}
    }
})
def post_comment():
    data = request.json
    user = check_user(data.get('email'), data.get('password'))

    if not user:
        return jsonify({"error": "Authentication failed"}), 401

    try:
        db = get_connection()
        if db is None:
            return jsonify({"error": "Database connection failed"}), 500

        cursor = db.cursor()
        cursor.execute(
            "INSERT INTO CW2.Comments (TrailID, UserID, CommentText, CreatedAt) VALUES (?, ?, ?, GETDATE())",
            (data.get('trail_id'), user['id'], data.get('comment'))
        )
        db.commit()
        return jsonify({"message": "Comment posted successfully"}), 201

    except Exception as e:
        return jsonify({"error": str(e)}), 500


@comments_bp.route('/comments/<int:comment_id>', methods=['PUT'])
@swag_from({
    'tags': ['Comments'],
    'summary': 'Update a comment',
    'parameters': [
        {'name': 'comment_id', 'in': 'path', 'type': 'integer', 'required': True},
        {
            'name': 'body',
            'in': 'body',
            'required': True,
            'schema': {
                'type': 'object',
                'properties': {
                    'email': {'type': 'string'},
                    'password': {'type': 'string'},
                    'new_text': {'type': 'string'}
                },
                'required': ['email', 'password', 'new_text']
            }
        }
    ],
    'responses': {
        200: {'description': 'Comment updated'},
        401: {'description': 'Authentication failed'},
        403: {'description': 'Unauthorized'}
    }
})
def update_comment(comment_id):
    data = request.json
    user = check_user(data.get('email'), data.get('password'))

    if not user:
        return jsonify({"error": "Authentication failed"}), 401

    try:
        db = get_connection()
        if db is None:
            return jsonify({"error": "Database connection failed"}), 500

        cursor = db.cursor()
        cursor.execute("SELECT UserID FROM CW2.Comments WHERE CommentID = ?", (comment_id,))
        owner = cursor.fetchone()
        if not owner or owner[0] != user['id']:
            return jsonify({"error": "Unauthorized"}), 403

        cursor.execute(
            "UPDATE CW2.Comments SET CommentText = ?, UpdatedAt = GETDATE() WHERE CommentID = ?",
            (data.get('new_text'), comment_id)
        )
        db.commit()
        return jsonify({"message": "Comment updated"})

    except Exception as e:
        return jsonify({"error": str(e)}), 500


@comments_bp.route('/comments/<int:comment_id>', methods=['DELETE'])
@swag_from({
    'tags': ['Comments'],
    'summary': 'Delete a comment (admin only)',
    'parameters': [
        {'name': 'comment_id', 'in': 'path', 'type': 'integer', 'required': True},
        {
            'name': 'body',
            'in': 'body',
            'required': True,
            'schema': {
                'type': 'object',
                'properties': {
                    'email': {'type': 'string'},
                    'password': {'type': 'string'}
                },
                'required': ['email', 'password']
            }
        }
    ],
    'responses': {
        200: {'description': 'Comment archived successfully'},
        403: {'description': 'Admin access required'}
    }
})
def delete_comment(comment_id):
    data = request.json
    user = check_user(data.get('email'), data.get('password'))

    if not user or user.get('role') != 'admin':
        return jsonify({"error": "Admin access required"}), 403

    try:
        db = get_connection()
        if db is None:
            return jsonify({"error": "Database connection failed"}), 500

        cursor = db.cursor()
        cursor.execute(
            "INSERT INTO CW2.ArchivedComments (CommentID, ArchivedBy, ArchivedAt) VALUES (?, ?, GETDATE())",
            (comment_id, user['id'])
        )
        cursor.execute("DELETE FROM CW2.Comments WHERE CommentID = ?", (comment_id,))
        db.commit()

        return jsonify({"message": "Comment archived successfully"})

    except Exception as e:
        return jsonify({"error": str(e)}), 500
