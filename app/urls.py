from django.urls import path
from app import views

urlpatterns=[
    path('', views.landing),
    path('list/', views.user_list),
    path('Add/', views.AddUser),
    path('Edit/<int:id>', views.EditUser),
    path('Delete/<int:eid>', views.DeleteUser),
    path('View/<int:eid>', views.ViewUser),

]