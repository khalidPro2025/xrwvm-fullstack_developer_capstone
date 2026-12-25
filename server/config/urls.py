from django.views.generic import TemplateView
from django.contrib import admin
from django.urls import path
from django.contrib.auth import views as auth_views
from dealers import views
urlpatterns=[path('admin/',admin.site.urls),path('',views.home,name='home'),path('about/',views.about,name='about'),path('contact/',views.contact,name='contact'),path('register/',views.register,name='register'),path('login/',auth_views.LoginView.as_view(template_name='registration/login.html'),name='login'),path('logout/',auth_views.LogoutView.as_view(),name='logout'),path('dealer/<int:pk>/',views.dealer_detail,name='dealer_detail'),path('dealer/<int:pk>/review/',views.add_review,name='add_review'),path('api/dealers/',views.api_dealers,name='api_dealers'),path('api/dealers/<int:pk>/',views.api_dealer,name='api_dealer'),path('api/dealers/state/<str:state>/',views.api_dealers_state,name='api_dealers_state'),path('api/reviews/dealer/<int:pk>/',views.api_reviews,name='api_reviews'),path('api/cars/',views.api_cars,name='api_cars')]

urlpatterns.append(
    path("djangoapp/login", views.login_user, name="api_login")
)

urlpatterns.append(
    path("djangoapp/logout", views.logout_user, name="api_logout")
)


urlpatterns.append(
    path("djangoapp/register",views.registration,name="api_register")
)

urlpatterns.append(
    path("react-register/",TemplateView.as_view(template_name="index.html"),name="react_register")
)
