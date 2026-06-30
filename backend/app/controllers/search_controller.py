from flask import jsonify, request
from flask_jwt_extended import jwt_required, get_jwt_identity
from config.database import db

from models.paste import Paste 


class SearchController:

    @staticmethod
    def search():
        
        query = request.args.get('q') or request.args.get('g') or ""

        pastes = Paste.query.filter_by(visibility="public").all()
        result = []

        for paste in pastes:
            
            if query.lower() in paste.title.lower() or query.lower() in paste.content.lower():
                result.append(paste.to_dict())

        return jsonify(result), 200


    
    @staticmethod 
    def search_by_tag():
        
        query = request.args.get('g')
        pastes = Paste.query.all()
        result = []

        for paste in pastes:

            if query.lower() in paste.title.lower():

                result.append({
                    "id": paste.id,
                    "title": paste.title
                })

        return jsonify(
            result
        ), 200



    @staticmethod
    def search_by_syntax():
        syntax = request.args.get("q") or request.args.get("syntax") or ""
        pastes = Paste.query.filter(Paste.syntax.ilike(f"%{syntax}%"), Paste.visibility == "public").all()
        return jsonify([paste.to_dict() for paste in pastes]), 200
