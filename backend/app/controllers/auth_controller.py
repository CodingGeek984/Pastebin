from flask import Flask, jsonify, json, request 
from models.user import User 
from database.db import db
from utils.password_helper import hash_password, verify_password
from utils.jwt_helper import generate_token
from flask_jwt_extended import jwt_required, get_jwt_identity

class AuthController:
    @staticmethod
    def register():
        data = request.json 

        username = data.get("username")
        email = data.get("email")
        password = data.get("password")
        role = data.get("role", "user")
        is_banned = data.get("is_banned", False)

        if not username or not email or not password:
            return jsonify({
                "message": "All fields are required"
            }), 400
        else:
            if User.query.filter_by(email=email).first() or User.query.filter_by(username=username).first():
                return jsonify({"message": "User already exists"}), 400
                
            hashed_pw = hash_password(password)
            user = User(
                username=username,
                email=email,
                password=hashed_pw,
                role=role,
                is_banned=is_banned
            )
            db.session.add(user)
            db.session.commit()
            return jsonify({"message": "User registered successfully"}), 201

    @staticmethod
    def login():
        data = request.json 

        email = data.get("email")
        password = data.get("password")

        if not email or not password:
            return jsonify({
                "message": "all fields are required"
            }), 400

        user = User.query.filter_by(email=email).first()
        if not user or not verify_password(password, user.password):
            return jsonify({"message": "Invalid email or password"}), 401

        token = generate_token(identity=user.id, additional_claims={"role": user.role})

        return jsonify({
            "message": "Login successful",
            "token": token,
            "user": user.to_dict()
        }), 200

    @staticmethod
    @jwt_required()
    def me():
        current_user_id = int(get_jwt_identity())
        user = User.query.get(current_user_id)
        if not user:
            return jsonify({"message": "User not found"}), 404
            
        return jsonify({
            "user": user.to_dict()
        }), 200
