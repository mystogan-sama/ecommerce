from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import CategoryViewSet, ProductViewSet, ProductImageViewSet, AdViewSet, SizeViewSet, ConditionViewSet, \
    ProductVariationViewSet, CustomUserViewSet, UserProfileViewSet, StoreViewSet, login_view

router = DefaultRouter()
router.register(r'categories', CategoryViewSet)
router.register(r'products', ProductViewSet)
router.register(r'images', ProductImageViewSet)
router.register(r'ads', AdViewSet)
router.register(r'sizes', SizeViewSet)
router.register(r'conditions', ConditionViewSet)
router.register(r'variations', ProductVariationViewSet)
router.register(r'users', CustomUserViewSet, basename='user')
router.register(r'profiles', UserProfileViewSet, basename='profile')
router.register(r'stores', StoreViewSet, basename='store')

urlpatterns = [
    path('', include(router.urls)),
    path("login/", login_view, name="login"),
]
