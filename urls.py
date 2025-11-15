from django.urls import path
from .views import home,place_order

urlpatterns = [
    path("", home),           # ← Homepage
    path("order/", place_order),
]
