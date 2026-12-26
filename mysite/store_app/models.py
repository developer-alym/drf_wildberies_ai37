from django.contrib.auth.models import AbstractUser
from django.db import models
from phonenumber_field.modelfields import PhoneNumberField


STATUS_USER_CHOICES = (
    ('gold', 'gold'),
    ('silver', 'silver'),
    ('bronze', 'bronze'),
    ('simple', 'simple')
)



class UserProfile(AbstractUser):
    profile_picture = models.ImageField(upload_to='profile_pictures/', null=True, blank= True)
    phone_number = PhoneNumberField(region='KG', default='+996')
    status = models.CharField(max_length=6, choices=STATUS_USER_CHOICES, default='simple')

    def __str__(self):
        return self.username

class Category(models.Model):
    category_name = models.CharField(max_length=32, unique=True)
    category_image = models.ImageField(upload_to='category_images/')

    def __str__(self):
        return self.category_name


class SubCategory(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='sub_category')
    sub_category_name = models.CharField(max_length=32)

    def __str__(self) -> str:
        return f'{self.category}: {self.sub_category_name}'

class Product(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    sub_category = models.ForeignKey(SubCategory, on_delete=models.CASCADE)
    product_name = models.CharField(max_length=32)
    product_image = models.ImageField(upload_to='product_images/')
    product_video = models.FileField(upload_to='product_videos/')
    price = models.PositiveIntegerField(default=0)
    SNEECERS_SIZE_CHOICES = (
        ('35', '35'),
        ('36', '36'),
        ('37', '37'),
        ('38', '38'),
        ('39', '39'),
        ('40', '40'),
        ('41', '41'),
        ('42', '42'),
        ('43', '43')
    )
    chose_size_sneecers = models.CharField(max_length=2, choices=SNEECERS_SIZE_CHOICES, null=True, blank=True)
    CLOTHEZ_SIZE_CHOICES = (
        ('M', 'M'),
        ('L', 'L'),
        ('XL', 'XL'),
        ('XXL', 'XXL'),
        ('3XL', '3XL')
    )
    chose_size_clothes = models.CharField(max_length=3, choices=CLOTHEZ_SIZE_CHOICES, null=True, blank=True)
    description = models.TextField(null=True, blank=True)
    owner = models.ForeignKey(UserProfile, on_delete=models.CASCADE)

    def __str__(self):
        return self.product_name


    def get_avg_rating(self):
        reviews = self.reviews.all()
        if reviews.exists():
            return round(sum([i.stars for i in reviews]) / reviews.count(), 1)
        return 0

    def get_count(self):
        reviews = self.reviews.all()
        if reviews.exists():
            return reviews.count()
        return 0


class ImageProduct(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='images_product')
    image = models.ImageField(upload_to='images_product/')


class Review(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='reviews')
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    text = models.TextField(null=True, blank=True)
    stars = models.PositiveSmallIntegerField(choices=[(i, str(i)) for i in range(1, 6)], null=True, blank=True)
    image = models.ImageField(upload_to='review_images/', null=True, blank=True)
    video = models.FileField(upload_to='review_videos/', null=True, blank=True)
    def __str__(self) -> str:
        return f'{self.user}: {self.product}'

class Cart(models.Model):
    user = models.OneToOneField(UserProfile, on_delete=models.CASCADE)

    def get_total_sum(self):
        items = self.items.all()
        all_sum = sum([i.get_sum_product() for i in items])
        discount = 0.0

        if self.user.status == 'gold':
            discount = 0.70
        elif self.user.status == 'silver':
            discount = 0.50
        elif self.user.status == 'bronze':
            discount = 0.25
        else:
            discount = 0.0

        finally_sum = all_sum * (1 - discount)
        return f'all sum: {all_sum}, discount: {round(100 * discount)}%, finally sum: {finally_sum}'


class CartItem(models.Model):
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveSmallIntegerField(default=1)

    def get_sum_product(self):
        return self.quantity * self.product.price


class Favorite(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    like = models.BooleanField(default=False)





















