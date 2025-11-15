from django.http import HttpResponse, JsonResponse
from .models import Order
import json

# Create your views here.


def home(request):
    return HttpResponse("Django backend is running!")

def place_order(request):
    if request.method == "POST":
        data = json.loads(request.body)
        Order.objects.create(items=json.dumps(data["items"]))
        return JsonResponse({"message": "Order saved successfully"})
