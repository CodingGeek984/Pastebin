from flask import jsonify

def success_response(data=None, message="Success", status_code=200):
    res = {"success": True, "message": message}
    if data is not None:
        res["data"] = data
    return jsonify(res), status_code

def error_response(message="Error", status_code=400):
    return jsonify({"success": False, "message": message}), status_code
