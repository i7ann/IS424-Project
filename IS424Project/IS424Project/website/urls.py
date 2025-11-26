from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("login/", views.login_page, name="login"),
    path("signup/", views.signup_page, name="signup"),
    path("products/", views.products_page, name="products"),
    path("logout/", views.logout_view, name="logout"),
    path("cart/", views.cart_page, name="cart"),
    path("<int:product_id>", views.product_details, name="product"),
    path("order/", views.order_page, name="order")
]