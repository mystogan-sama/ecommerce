from rest_framework import serializers
from .models import Category, Product, ProductImage, Ad

class CategorySerializer(serializers.ModelSerializer):
    children = serializers.SerializerMethodField()

    class Meta:
        model = Category
        fields = ['id', 'name', 'parent_id', 'children']

    def get_children(self, obj):
        return CategorySerializer(obj.children.all(), many=True).data

class ProductImageSerializer(serializers.ModelSerializer):
    # Tambahkan ini untuk paksa DRF treat 'image' sebagai file upload
    image = serializers.ImageField()
    product = serializers.PrimaryKeyRelatedField(queryset=Product.objects.all())

    class Meta:
        model = ProductImage
        fields = ['id', 'product', 'image', 'is_primary']

class ProductSerializer(serializers.ModelSerializer):
    images = ProductImageSerializer(many=True, read_only=True)
    # kategori tidak bisa write nested, jadi pakai PrimaryKeyRelatedField
    category = serializers.PrimaryKeyRelatedField(queryset=Category.objects.all())

    class Meta:
        model = Product
        fields = ['id', 'name', 'description', 'price', 'stock', 'category', 'is_active', 'created_at', 'images']

class AdSerializer(serializers.ModelSerializer):
    class Meta:
        model = Ad
        fields = '__all__'
