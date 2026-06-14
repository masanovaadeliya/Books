from django.urls import path 
from accounts.views import sign_in_view, sign_out_view , sign_up_view

urlpatterns = [
    path('login/', sign_in_view, name='sign_in'),
    path('logout/', sign_out_view, name='sign_out'),
    path('register/', sign_up_view, name='sign_up'),
]


