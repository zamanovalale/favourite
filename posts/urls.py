from django.urls import path
from . import views
from .views import like_post
from .views import favourite_post


urlpatterns = [
    path('tags/', views.tags_list, name='tags_list'),
    path('post/<int:pk>/like/', like_post, name='like_post'),
    path('post/<int:pk>/favourite/', favourite_post, name='favourite_post'),

]
