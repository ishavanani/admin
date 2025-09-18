"""
URL configuration for firstproject project.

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
from admindata.views import registerF, loginF, dashboard, logoutF, addAdmin, viewAdmin, deletedata, editdata, editUserF, viewUsersF, addSliderF, viewSliderF, editSliderF, deleteSliderF, addOfferF, viewOfferF, editOfferF, deleteOfferF, addPhotoF, viewPhotoF, deletePhotoF, editPhotoF, addCardF, viewCardF,deleteCardF,editCardF, viewConF, deleteConF
from userdata.views import indexF, index2F, aboutF, blogF, blog_gridF, blog_singleF, clientsF, contactF, servicesF, single_projectF, work3F, work4F

from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('register/',registerF, name='register'),
    path('login/',loginF, name='login'),
    path('dashboard/',dashboard, name='dashboard'),
    path('logout/',logoutF, name='logout'),
    path('addadmin/',addAdmin, name='addAdmin'),
    path('viewadmin/',viewAdmin, name='viewAdmin'),
    path('del/<int:id>/', deletedata),
    path('edit/<int:id>/', editdata),
    path('edituser/<int:id>/', editUserF, name='edituser'),
    path('viewusers/', viewUsersF, name='viewusers'),
    path('addslider/', addSliderF, name='addSlider'),
    path('viewslider/', viewSliderF, name='viewSlider'),
    path('editslider/<int:id>/', editSliderF, name='editSlider'),
    path('deleteslider/<int:id>/', deleteSliderF, name='deleteslider'),
    path('addoffer/', addOfferF, name='addOffer'),
    path('viewoffer/', viewOfferF, name='viewOffer'),
    path('editoffer/<int:id>/', editOfferF, name='editOffer'),
    path('deleteoffer/<int:id>/', deleteOfferF, name='deleteoffer'),
    path('addphoto/', addPhotoF, name='addPhoto'),
    path('viewphoto/', viewPhotoF, name='viewPhoto'),
    path('deletephoto/<int:id>/', deletePhotoF, name='deletephoto'),
    path('editphoto/<int:id>/', editPhotoF, name='editPhoto'),
    path('addcard/', addCardF, name='addCard'),
    path('viewcard/', viewCardF, name='viewCard'),
    path('deletecard/<int:id>/', deleteCardF, name='deleteCard'),
    path('editcard/<int:id>/', editCardF, name='editCard'),
    path('viewcontact/', viewConF, name='viewCon'),
    path('deletecontact/<int:id>/', deleteConF, name='deleteCon'),


    path('index/', indexF, name='indexF'),
    path('index2/', index2F, name='index2F'),
    path('about/', aboutF, name='aboutF'),
    path('blog/', blogF, name='blogF'),
    path('blog-grid/', blog_gridF, name='blog_gridF'),
    path('blog-single/<int:id>/', blog_singleF, name='blog_singleF'),
    path('clients/', clientsF, name='clientsF'),
    path('contact/', contactF, name='contactF'),
    path('services/', servicesF, name='servicesF'),
    path('single-project/', single_projectF, name='single_projectF'),
    path('work3/', work3F, name='work3F'),
    path('work4/', work4F, name='work4F'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
