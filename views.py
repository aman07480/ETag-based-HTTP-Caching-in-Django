import hashlib
import json
from rest_framework.views import APIView
from rest_framework.response import Response

class ProductView(APIView):
    def get(self, request):
        data = {
            "name": "Laptop",
            "price": 55000,
            "stock": 25
        }

        # Convert data → string → hash
        raw = json.dumps(data, sort_keys=True).encode("utf-8")
        etag = hashlib.md5(raw).hexdigest()

        # Check if client sent ETag
        client_etag = request.headers.get("If-None-Match")

        if client_etag == etag:
            return Response(status=304)

        response = Response(data)
        response["ETag"] = etag
        return response
