from shop_app.database.models import (UserProfile, Category, SubCategory, Product,
                                      ProductImage, Review)
from sqladmin import ModelView


class UserProfileAdmin(ModelView, model=UserProfile):
    column_list = [UserProfile.first_name, UserProfile.last_name, UserProfile.username,
                   UserProfile.email, UserProfile.age, UserProfile.phone_number]



class CategoryAdmin(ModelView, model=Category):
    column_list = [Category.id, Category.category_name]



class SubCategoryAdmin(ModelView, model=SubCategory):
    column_list = [SubCategory.id, SubCategory.subcategory_name, SubCategory.category_id]



class ProductAdmin(ModelView, model=Product):
    column_list = [Product.id, Product.subcategory_id, Product.product_name,
                   Product.price,]



class ProductImageAdmin(ModelView, model=ProductImage):
    column_list = [ProductImage.id, ProductImage.product_id]


class ReviewAdmin(ModelView, model=Review):
    column_list = [Review.id, Review.user_id, Review.product_id,]