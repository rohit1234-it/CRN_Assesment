from django.urls import path,include
from rest_framework.routers import DefaultRouter
from .views import productViewset

router=DefaultRouter()
router.register('products',productViewset)

urlpatterns = [
    path('',include(router.urls))
]
