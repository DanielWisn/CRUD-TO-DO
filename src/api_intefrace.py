from flask import jsonify, request, Response
from flask.views import MethodView
from http import HTTPStatus
from abc import ABC

class BaseAPI(MethodView, ABC):
    def __init__(self, controller):
        self.controller = controller

    def get(self) -> Response:
        data = self.controller.get()
        if data == ValueError:
            return jsonify(), HTTPStatus.BAD_REQUEST
        return data, HTTPStatus.OK

    def post(self) -> Response:
        data = request.json
        if self.controller.add(data) == ValueError:
            return jsonify(), HTTPStatus.BAD_REQUEST
        return jsonify(), HTTPStatus.ACCEPTED

    def patch(self, item_id: int) -> Response:
        data = request.json
        if self.controller.edit(data, item_id) == ValueError:
            return jsonify(), HTTPStatus.BAD_REQUEST
        return jsonify(), HTTPStatus.ACCEPTED

    def delete(self, item_id: int) -> Response:
        if self.controller.delete(item_id) == ValueError:
            return jsonify(), HTTPStatus.BAD_REQUEST
        return jsonify(), HTTPStatus.ACCEPTED
