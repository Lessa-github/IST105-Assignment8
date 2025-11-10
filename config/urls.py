"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from network import views # 1. Import our views from the 'network' app

urlpatterns = [
    path('admin/', admin.site.urls),

    # 2. Connect the root URL (/) to our 'index_view'
    path('', views.index_view, name='index'),

    # 3. Connect the '/leases/' URL to our 'lease_viewer_view'
    path('leases/', views.lease_viewer_view, name='lease_viewer'),
]
