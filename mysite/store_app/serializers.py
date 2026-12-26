from rest_framework import  serializers
from .models import (UserProfile, Category, SubCategory,
                        Product, ImageProduct, Review,
                            Cart, CartItem, Favorite)
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate


class RegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['username', 'email', 'password', 'first_name', 'last_name',
                  'phone_number']
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = UserProfile.objects.create_user(**validated_data)
        return user



class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(**data)
        if user and user.is_active:
            return user
        raise serializers.ValidationError("Неверные учетные данные")

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }

class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['username', 'status']


class SubCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = SubCategory
        fields = ['id', 'sub_category_name']


class CategorySerializer(serializers.ModelSerializer):
    sub_category = SubCategorySerializer(read_only=True, many=True)
    class Meta:
        model = Category
        fields = ['category_name', 'category_image', 'sub_category']

class CategorySimpleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['category_name', 'category_image']


class ProductListSerializer(serializers.ModelSerializer):
    category = CategorySimpleSerializer()
    owner = UserProfileSerializer()
    get_avg_rating = serializers.SerializerMethodField()
    get_count = serializers.SerializerMethodField()
    class Meta:
        model = Product
        fields =  ['id', 'category', 'product_name_ky', 'product_image',
                    'price', 'owner', 'get_avg_rating', 'get_count']

    def get_avg_rating(self, obj):
        return obj.get_avg_rating()

    def get_count(self, obj):
        return obj.get_count()

class ImageProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = ImageProduct
        fields = ['image']

class ReviewSerializer(serializers.ModelSerializer):
    user = UserProfileSerializer()
    class Meta:
        model = Review
        fields = ['id', 'user', 'text', 'stars', 'image', 'video']

class ProductDetailSerializer(serializers.ModelSerializer):
    category = CategorySerializer()
    owner = UserProfileSerializer()
    images_product = ImageProductSerializer(read_only=True, many=True)
    reviews = ReviewSerializer(read_only=True, many=True)
    get_avg_rating = serializers.SerializerMethodField()
    get_count = serializers.SerializerMethodField()

    class Meta:
        model = Product
        fields =  ['id', 'category', 'product_name_ky', 'product_video', 'product_image', 'images_product', 'get_avg_rating',
                    'get_count', 'price', 'chose_size_sneecers', 'chose_size_clothes', 'description', 'owner', 'reviews']

    def get_avg_rating(self, obj):
        return obj.get_avg_rating()

    def get_count(self, obj):
        return obj.get_count()


class CartItemSimpleSerializer(serializers.ModelSerializer):
    product = ProductListSerializer()
    get_sum_product = serializers.SerializerMethodField()

    class Meta:
        model = CartItem
        fields = ['product', 'quantity', 'get_sum_product']

    def get_sum_product(self, obj):
        return obj.get_sum_product()

class CartItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = CartItem
        fields = ['product', 'quantity']


class CartSerializer(serializers.ModelSerializer):
    user = UserProfileSerializer()
    items = CartItemSimpleSerializer(many=True, read_only=True)
    get_total_sum = serializers.SerializerMethodField()

    class Meta:
        model = Cart
        fields = ['id', 'user', 'items', 'get_total_sum']

    def get_total_sum(self, obj):
        return obj.get_total_sum()

class FavoriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Favorite
        fields = '__all__'










