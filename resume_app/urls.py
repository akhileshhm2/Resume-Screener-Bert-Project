from django.urls import path
from . import views

urlpatterns = [
    path("signup/", views.signup, name="signup"),
    path("signin/", views.signin, name="signin"),
    path("", views.home, name="home"),  
    path("report/",views.report,name='report'),
    # path("upload/",views.upload,name='upload'),
    path("about/",views.about,name='about'),
    path("contact/",views.contact,name="contact"),
    path("upload2/",views.upload2,name='upload2'),
    # path('view/<int:file_id>/', views.view_file, name='view_file'),
    path('analyze_view/', views.analyze_view, name='analyze_view'),
    path("shortlist/", views.shortlist_view, name="shortlist"),
    path('login/google/',views.google_login,name='google_login'),
    path('logout/', views.logout_view, name='logout'),
    path('delete/<int:id>/', views.delete_candidate, name='delete_candidate'),



]
