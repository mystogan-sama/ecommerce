from django.contrib.auth import get_user_model
from rest_framework import serializers
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer

from .models import Category, Product, ProductImage, Ad, Condition, Size, ProductVariation, Store, UserProfile


class CategorySerializer(serializers.ModelSerializer):
    children = serializers.SerializerMethodField()

    class Meta:
        model = Category
        fields = ['id', 'name', 'parent', 'children']

    def get_children(self, obj):
        return CategorySerializer(obj.children.all(), many=True).data

class ProductImageSerializer(serializers.ModelSerializer):
    # Tambahkan ini untuk paksa DRF treat 'image' sebagai file upload
    image = serializers.ImageField()
    product = serializers.PrimaryKeyRelatedField(queryset=Product.objects.all())

    class Meta:
        model = ProductImage
        fields = ['id', 'product', 'image', 'is_primary']

class SizeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Size
        fields = ['id', 'name']


class ConditionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Condition
        fields = ['id', 'name']

class ProductVariationSerializer(serializers.ModelSerializer):
    # supaya lebih enak tampilkan nama size & condition
    size = SizeSerializer(read_only=True)
    condition = ConditionSerializer(read_only=True)

    # untuk input gunakan id
    size_id = serializers.PrimaryKeyRelatedField(
        queryset=Size.objects.all(), source='size', write_only=True, required=False
    )
    condition_id = serializers.PrimaryKeyRelatedField(
        queryset=Condition.objects.all(), source='condition', write_only=True, required=False
    )

    class Meta:
        model = ProductVariation
        fields = ['id', 'product', 'size', 'condition', 'size_id', 'condition_id']

class ProductSerializer(serializers.ModelSerializer):
    images = ProductImageSerializer(many=True, read_only=True)
    variations = ProductVariationSerializer(many=True, read_only=True)
    # kategori tidak bisa write nested, jadi pakai PrimaryKeyRelatedField
    category = serializers.PrimaryKeyRelatedField(queryset=Category.objects.all())

    class Meta:
        model = Product
        fields = ['id', 'name', 'description', 'price', 'stock', 'category', 'is_active', 'created_at', 'images',
            "variations"]

class AdSerializer(serializers.ModelSerializer):
    class Meta:
        model = Ad
        fields = '__all__'

CustomUser = get_user_model()


class CustomUserSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomUser
        fields = [
            "id", "username", "first_name", "last_name", "email",
            "address", "shipping_address", "latitude", "longitude",
            "phone_number", "is_active", "date_joined"
        ]
        read_only_fields = ["id", "is_active", "date_joined"]


class UserProfileSerializer(serializers.ModelSerializer):
    user = CustomUserSerializer(read_only=True)
    user_id = serializers.PrimaryKeyRelatedField(
        queryset=CustomUser.objects.all(),
        source="user",
        write_only=True
    )

    class Meta:
        model = UserProfile
        fields = [
            "id", "user", "user_id", "address", "shipping_address",
            "latitude", "longitude", "phone_number", "date_of_birth",
            "photo", "header"
        ]


class StoreSerializer(serializers.ModelSerializer):
    owner = CustomUserSerializer(read_only=True)
    owner_id = serializers.PrimaryKeyRelatedField(
        queryset=CustomUser.objects.all(),
        source="owner",
        write_only=True
    )
    logo = serializers.ImageField(required=False, allow_null=True)
    header = serializers.ImageField(required=False, allow_null=True)

    class Meta:
        model = Store
        fields = [
            "id", "name", "description", "address",
            "latitude", "longitude", "logo", "header",
            "owner", "owner_id", "created_at"
        ]
        read_only_fields = ["id", "created_at"]

class MyTokenObtainPairSerializer(TokenObtainPairSerializer):
    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)

        # tambahin claim custom
        token['user_id'] = user.id
        if hasattr(user, 'store'):  # misalnya relasi OneToOne ke Store
            token['store_id'] = user.store.id

        return token

