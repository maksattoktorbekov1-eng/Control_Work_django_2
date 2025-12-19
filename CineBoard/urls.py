from django.urls import path
from .views import (FilmListView, FilmCreateView, FilmUpdateView, FilmDeleteView,
                    RegisterView, UserLoginView, UserLogoutView)
urlpatterns = [
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', UserLoginView.as_view(), name='login'),
    path('logout/', UserLogoutView.as_view(), name='logout'),
    path('', FilmListView.as_view(), name='film_list'),
    path('add/', FilmCreateView.as_view(), name='film_add'),
    path('<int:pk>/edit/', FilmUpdateView.as_view(), name='film_edit'),
    path('<int:pk>/delete/', FilmDeleteView.as_view(), name='film_delete'),
]
