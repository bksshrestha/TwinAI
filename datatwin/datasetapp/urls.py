from django.urls import path
from .import views

urlpatterns=[
    path('',views.upload_dataset, name='upload_dataset'),
    path('download/', views.download_synthetic, name='download_synthetic')
]

