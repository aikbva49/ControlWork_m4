from django.urls import path
from . import views

urlpatterns = [
    path('', views.FilmListView.as_view(), name='film_list_view'),
    path('film/<int:pk>/', views.FilmDetailView.as_view(), name='film_detail_view'),
    path('film/<int:film_id>/comment/', views.CommentCreateView.as_view(), name='comment_create_view'),
    path('film/add/', views.FilmCreateView.as_view(), name='film_create_view'),
    path('film/<int:pk>/edit/', views.FilmUpdateView.as_view(), name='film_update_view'),
    path('film/<int:pk>/delete/', views.FilmDeleteView.as_view(), name='film_delete_view'),
    path('vip-booking/', views.VipBookingCreateView.as_view(), name='vip_booking_view'),
    path('register/', views.UserRegisterView.as_view(), name='register_view'),
    path('login/', views.UserLoginView.as_view(), name='login_view'),
    path('logout/', views.UserLogoutView.as_view(), name='logout_view'),
]