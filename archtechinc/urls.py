
from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from archwebapp.views import home, about, project, contact,signup,signin,secure,signout


urlpatterns = [
path('admin/', admin.site.urls),
path('', home, name="home"),
path('about', about, name="about"),
path('project', project, name="project"),
path('contact',contact, name="contact"),
path('signup',signup, name='signup'),
path('signin',signin, name='signin'),
path('signout',signout, name='signout'),
path('secure',secure,name='secure')
   
]
# Serve static and media files only in development
if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
