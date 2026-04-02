from django.contrib import admin
from django.urls import path
from reports import views as reports_views
from feedback import views as feedback_views
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', reports_views.home, name='home'),
    path('reports/', reports_views.submit_report, name='submit_report'),
    path('report/', reports_views.report_list, name='report_list'),
    path('feedback/', feedback_views.feedback_list, name='feedback_list'), 
    path('feedback/', feedback_views.feedback, name='feedback'),
]