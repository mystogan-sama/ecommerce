import cloudinary
from django.contrib.auth import get_user_model, authenticate
from rest_framework import viewsets, status, permissions
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken

from .models import Category, Product, ProductImage, Ad, Size, Condition, ProductVariation, UserProfile, Store
from .serializers import CategorySerializer, ProductSerializer, ProductImageSerializer, AdSerializer, SizeSerializer, \
    ProductVariationSerializer, ConditionSerializer, CustomUserSerializer, UserProfileSerializer, StoreSerializer

@api_view(['POST'])
@permission_classes([AllowAny])
def login_view(request):
    username = request.data.get("username")
    password = request.data.get("password")

    user = authenticate(username=username, password=password)

    if user is not None:
        refresh = RefreshToken.for_user(user)
        return Response({
            "status": "ok",
            "message": "Login berhasil",
            "user_id": user.id,
            "username": user.username,
            "access": str(refresh.access_token),
            "refresh": str(refresh),
        })
    else:
        return Response({
            "status": "error",
            "message": "Username atau password salah"
        }, status=status.HTTP_401_UNAUTHORIZED)

class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer

class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

    def get_queryset(self):
        queryset = Product.objects.all()
        category_id = self.request.query_params.get("category_id")

        if category_id:
            queryset = queryset.filter(category_id=category_id)

        return queryset

class ProductImageViewSet(viewsets.ModelViewSet):
    queryset = ProductImage.objects.all()
    serializer_class = ProductImageSerializer

class AdViewSet(viewsets.ModelViewSet):
    queryset = Ad.objects.all()
    serializer_class = AdSerializer

    def post(self, request):
        file = request.FILES.get('file')
        if not file:
            return Response({"error": "No file uploaded"}, status=status.HTTP_400_BAD_REQUEST)

        try:
            result = cloudinary.uploader.upload(
                file,
                folder="umkm/ecommerce/"
            )
            return Response({
                "url": result["secure_url"],
                "public_id": result["public_id"]
            }, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

class SizeViewSet(viewsets.ModelViewSet):
    queryset = Size.objects.all()
    serializer_class = SizeSerializer


class ConditionViewSet(viewsets.ModelViewSet):
    queryset = Condition.objects.all()
    serializer_class = ConditionSerializer


class ProductVariationViewSet(viewsets.ModelViewSet):
    queryset = ProductVariation.objects.select_related('product', 'size', 'condition').all()
    serializer_class = ProductVariationSerializer

CustomUser = get_user_model()


class CustomUserViewSet(viewsets.ModelViewSet):
    queryset = CustomUser.objects.all()
    serializer_class = CustomUserSerializer
    permission_classes = [permissions.IsAuthenticated]


class UserProfileViewSet(viewsets.ModelViewSet):
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileSerializer

    def get_permissions(self):
        if self.action in ["list", "retrieve"]:
            # semua orang bisa lihat daftar toko & detail toko
            return [permissions.AllowAny()]
        # create, update, delete harus login
        return [permissions.IsAuthenticated()]

    def perform_create(self, serializer):
        # otomatis assign owner ke user login
        serializer.save(owner=self.request.user)

    def get_queryset(self):
        # semua toko bisa dilihat publik
        return UserProfile.objects.all()


class StoreViewSet(viewsets.ModelViewSet):
    queryset = Store.objects.all()
    serializer_class = StoreSerializer

    def get_permissions(self):
        if self.action in ["list", "retrieve"]:
            # semua orang bisa lihat daftar toko & detail toko
            return [permissions.AllowAny()]
        # create, update, delete harus login
        return [permissions.IsAuthenticated()]

    def perform_create(self, serializer):
        # otomatis assign owner ke user login
        serializer.save(owner=self.request.user)

    def get_queryset(self):
        # semua toko bisa dilihat publik
        return Store.objects.all()