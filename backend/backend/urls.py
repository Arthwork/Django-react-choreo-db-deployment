"""
URL configuration for backend project.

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
from django.urls import path, include
#
from api.views import CreateUserView
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView



'''Purpose: urls.py within this backend directory 
so notice we moved outside of the app directory 
and we're in that main backend directory inside of here I'm just going to remove all of the
comments so it's a little bit cleaner 
and what we're going to do is configure all of our different URLs so that we
kind of link them up and we can go to the correct routs'''

# edit urls in here

'''these views are are pre-built views
Connecting Our Auth Routes:
25:46
that allow us to obtain our access and refresh tokens and to refresh the token'''


urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/user/register/", CreateUserView.as_view(), name="register"),
    path("api/token/", TokenObtainPairView.as_view(), name="get_token"),
    path("api/token/refresh/", TokenRefreshView.as_view(), name="refresh"),
    path("api-auth/", include("rest_framework.urls")),
    # TEST FOR NOTEMODEL
    path("api/", include("api.urls")),
    #
    #path("api/events/<int:event_id>/analytics/", event_analytics)

]
