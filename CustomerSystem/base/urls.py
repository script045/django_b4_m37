from django.urls import path
from . import views

urlpatterns = [ 

    path('users/register/', views.registerUser, name='register'),
    path('users/login/', views.MyTokenObtainPairView.as_view(), name='token_obtain_pair'),

    path('products/', views.getProducts, name='products'),

    path('orders/', views.GetOrders, name='get-orders'),
    
    # Get single order detail
    path('orders/<int:pk>/', views.GetOrderDetail, name='order-detail'),
    
    # Get all orders for a specific customer
    path('customers/<int:pk>/orders/', views.GetCustomerOrders, name='customer-orders'),
    
    # Create new order for customer
    path('customers/<int:pk>/orders/create/', views.CreateOrder, name='create-order'),
    
    # Update order
    path('orders/<int:pk>/update/', views.UpdateOrder, name='update-order'),
    
    # Delete order
    path('orders/<int:pk>/delete/', views.DeleteOrder, name='delete-order'),

]