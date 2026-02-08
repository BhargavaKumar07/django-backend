from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.shortcuts import render
import json
from .models import User

@csrf_exempt
def users_api(request):

    # ✅ HANDLE OPTIONS FIRST
    if request.method == "OPTIONS":
        response = JsonResponse({}, status=200)
        response["Access-Control-Allow-Origin"] = "*"
        response["Access-Control-Allow-Methods"] = "GET, POST, OPTIONS"
        response["Access-Control-Allow-Headers"] = "Content-Type"
        return response

    if request.method == "GET":
        users = User.objects.all().values("id", "name", "email")
        return JsonResponse(list(users), safe=False)

    if request.method == "POST":
        data = json.loads(request.body)
        user = User.objects.create(
            name=data["name"],
            email=data["email"]
        )
        return JsonResponse(
            {"id": user.id, "name": user.name, "email": user.email},
            status=201
        )

    # ✅ SAFETY FALLBACK
    return JsonResponse({"error": "Method not allowed"}, status=405)

def frontend(request):
    return render(request, "frontend.html")