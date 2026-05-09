from django.contrib import admin
from django.urls import path
from series import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.landing, name='landing'),
    path('ma-liste/', views.home, name='home'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('register/', views.register_view, name='register'),
    path('series/', views.serie_list, name='serie_list'),
    path('series/ajouter/', views.serie_add, name='serie_add'),
    path('series/<int:pk>/', views.serie_detail, name='serie_detail'),
    path('series/<int:pk>/modifier/', views.serie_edit, name='serie_edit'),
    path('series/<int:pk>/supprimer/', views.serie_delete, name='serie_delete'),
    path('series/<int:serie_pk>/suivre/', views.progression_add, name='progression_add'),
    path('progression/<int:pk>/modifier/', views.progression_edit, name='progression_edit'),
    path('progression/<int:pk>/supprimer/', views.progression_delete, name='progression_delete'),
]
