import os
from django.shortcuts import render, redirect
from django.core.files.storage import FileSystemStorage
from admindata.models import register, addAdminM, addSliderM, addOfferM, addPhotoM, addCardM
from userdata.models import Contact
from django.conf import settings

# Create your views here.
def registerF(req):
    if req.method == "POST" and req.FILES['uploaded_fileR']:
        name = req.POST['name']
        email = req.POST['email']
        password = req.POST['password']
        uploaded_fileR = req.FILES['uploaded_fileR']
        fs = FileSystemStorage()
        nameF = fs.save(uploaded_fileR.name, uploaded_fileR)
        file_url = fs.url(nameF)

        print(name,email,password,file_url)

        data = register(
            name = name,
            email = email,
            password = password,
            uploaded_fileR = uploaded_fileR,
        )
        data.save()
        print("Data Inserted Successfully...")
        
    return render(req, "register.html")

def loginF(req):
    error_message = None
    if 'submit' in req.POST:
        email = req.POST['email']
        password = req.POST['password']
        print(email,password)
        
        if register.objects.filter(email=email,password=password).exists():
            data = register.objects.get(email=email,password=password)
            
            req.session['id'] = data.id
            req.session['name'] = data.name
            req.session['uploaded_fileR'] = data.uploaded_fileR.name

            print('Login successful')
            return redirect('/dashboard')
        else :
            error_message = "Invalid email or password..."
            print("Invalid data")
    return render(req, "login.html")

def dashboard(req):
    user_name = req.session.get('name')
    img_name = req.session.get('uploaded_fileR')
    return render(req, "dashboard.html", {'user_name': user_name, 'img_name': img_name})
    
def logoutF(req):
    req.session.flush()
    return redirect('/login')

def addAdmin(req):
    user_name = req.session.get('name')
    img_name = req.session.get('uploaded_fileR')
    if req.method == "POST" and req.FILES['uploaded_file']:
        current_user_name = req.session.get('name')

        exampleInputEmail1 = req.POST['exampleInputEmail1']
        exampleInputPassword1 = req.POST['exampleInputPassword1']
        uploaded_file = req.FILES['uploaded_file']

        fs = FileSystemStorage()
        filename = fs.save(uploaded_file.name, uploaded_file)
        file_url = fs.url(filename)

        data = addAdminM(
            exampleInputName1 = current_user_name,
            exampleInputEmail1 = exampleInputEmail1,
            exampleInputPassword1 = exampleInputPassword1,
            uploaded_file = uploaded_file,
        )
        data.save()
        print("Data Inserted Successfully...")

    return render(req, "addAdmin.html",{'user_name':user_name, 'img_name': img_name})


def viewAdmin(req):
    user_name = req.session.get('name')
    img_name = req.session.get('uploaded_fileR')
    current_user_name = req.session.get('name')
    data = addAdminM.objects.filter(exampleInputName1=current_user_name)
    return render(req, "viewAdmin.html", {'user_name':user_name, 'data':data, 'img_name': img_name})

def deletedata(req,id):
    data = addAdminM.objects.get(id=id)
    
    file_path = os.path.join(settings.MEDIA_ROOT, data.uploaded_file.name)
    
    if os.path.exists(file_path):
        os.remove(file_path)

    data.delete()
    return redirect ('/viewadmin')

def editdata(req, id):
    user_name = req.session.get('name')
    img_name = req.session.get('uploaded_fileR')
    data = addAdminM.objects.get(id=id)

    if req.method == 'POST':
        data.exampleInputName1 = req.POST['exampleInputName1']
        data.exampleInputEmail1 = req.POST['exampleInputEmail1']
        data.exampleInputPassword1 = req.POST['exampleInputPassword1']

        if 'uploaded_file' in req.FILES:
            old_file_path = os.path.join(settings.MEDIA_ROOT, data.uploaded_file.name)
            if os.path.exists(old_file_path):
                os.remove(old_file_path)

            uploaded_file = req.FILES['uploaded_file']
            fs = FileSystemStorage()
            filename = fs.save(uploaded_file.name, uploaded_file)
            data.uploaded_file = filename

        data.save()
        return redirect('/viewadmin')

    return render(req, 'addAdmin.html', {'data': data, 'user_name':user_name, 'img_name': img_name})

def editUserF(req, id):
    user = register.objects.get(id=id)

    if req.method == 'POST':
        user.name = req.POST['name']
        user.email = req.POST['email']
        user.password = req.POST['password']

        if 'uploaded_fileR' in req.FILES:
            uploaded_fileR = req.FILES['uploaded_fileR']
            fs = FileSystemStorage()
            filename = fs.save(uploaded_fileR.name, uploaded_fileR)
            user.uploaded_fileR = filename

        user.save()
        return redirect('/viewusers')
    return render(req, 'edituser.html', {'user': user})

def viewUsersF(req):
    users = register.objects.all()
    return render(req, 'viewusers.html', {'users': users})

def addSliderF(req):
    user_name = req.session.get('name')
    img_name = req.session.get('uploaded_fileR')
    if req.method == "POST" and req.FILES['slider_file']:
        slider_title = req.POST['slider_title']
        slider_contain = req.POST['slider_contain']
        slider_file = req.FILES['slider_file']
        
        fs = FileSystemStorage()
        nameF = fs.save(slider_file.name, slider_file)
        file_url = fs.url(nameF)

        print(slider_title,slider_contain,file_url)

        data = addSliderM(
            slider_title = slider_title,
            slider_contain = slider_contain,
            slider_file = slider_file,
        )
        data.save()
        print("data submitted...")

    return render(req, "addSlider.html",{'user_name':user_name, 'img_name': img_name})

def viewSliderF(req):
    user_name = req.session.get('name')
    img_name = req.session.get('uploaded_fileR')
    query = req.GET.get('q')
    if query:
        sliderV = addSliderM.objects.filter(slider_title__icontains=query)
    else:
        sliderV = addSliderM.objects.all()
    return render(req, 'viewslider.html', {'sliderV': sliderV, 'user_name':user_name, 'img_name': img_name})

def viewConF(req):
    user_name = req.session.get('name')
    img_name = req.session.get('uploaded_fileR')

    query = req.GET.get('q')
    if query:
        contactV = Contact.objects.filter(contact_n__icontains=query)
    else:
        contactV = Contact.objects.all()
    return render(req, 'viewContact.html', {'contactV': contactV, 'user_name':user_name, 'img_name':img_name})

def editSliderF(req, id):
    user_name = req.session.get('name')
    img_name = req.session.get('uploaded_fileR')
    user1 = addSliderM.objects.get(id=id)

    if req.method == 'POST':
        user1.slider_title = req.POST['slider_title']
        user1.slider_contain = req.POST['slider_contain']

        if 'slider_file' in req.FILES:
            old_file_path = os.path.join(settings.MEDIA_ROOT, user1.slider_file.name)
            if os.path.exists(old_file_path):
                os.remove(old_file_path)

            slider_file = req.FILES['slider_file']
            fs = FileSystemStorage()
            filename = fs.save(slider_file.name, slider_file)
            user1.slider_file = filename

        user1.save()
        return redirect('/viewslider')
    return render(req, 'addSlider.html', {'user1': user1, 'user_name':user_name, 'img_name': img_name})

def deleteSliderF(req,id):
    user1 = addSliderM.objects.get(id=id)
    
    file_path = os.path.join(settings.MEDIA_ROOT, user1.slider_file.name)
    
    if os.path.exists(file_path):
        os.remove(file_path)

    user1.delete()
    return redirect ('/viewslider')

def addOfferF(req):
    user_name = req.session.get('name')
    img_name = req.session.get('uploaded_fileR')
    if req.method == "POST" and req.FILES['offer_file']:
        offer_title = req.POST['offer_title']
        offer_contain = req.POST['offer_contain']
        offer_file = req.FILES['offer_file']
        
        fs = FileSystemStorage()
        nameF = fs.save(offer_file.name, offer_file)
        file_url = fs.url(nameF)

        print(offer_title,offer_contain,file_url)

        data = addOfferM(
            offer_title = offer_title,
            offer_contain = offer_contain,
            offer_file = offer_file,
        )
        data.save()
        print("data submitted...")
    return render(req,"addOffer.html", {'user_name':user_name, 'img_name': img_name})

def viewOfferF(req):
    user_name = req.session.get('name')
    img_name = req.session.get('uploaded_fileR')
    query = req.GET.get('q')
    if query:
        offerV = addOfferM.objects.filter(offer_title__icontains=query)
    else:
        offerV = addOfferM.objects.all()
    return render(req, 'viewOffer.html', {'offerV': offerV, 'user_name':user_name, 'img_name': img_name})

def editOfferF(req, id):
    user_name = req.session.get('name')
    img_name = req.session.get('uploaded_fileR')
    user2 = addOfferM.objects.get(id=id)

    if req.method == 'POST':
        user2.offer_title = req.POST['offer_title']
        user2.offer_contain = req.POST['offer_contain']

        if 'offer_file' in req.FILES:
            old_file_path = os.path.join(settings.MEDIA_ROOT, user2.offer_file.name)
            if os.path.exists(old_file_path):
                os.remove(old_file_path)

            offer_file = req.FILES['offer_file']
            fs = FileSystemStorage()
            filename = fs.save(offer_file.name, offer_file)
            user2.offer_file = filename

        user2.save()
        return redirect('/viewoffer')
    return render(req, 'addOffer.html', {'user2': user2, 'user_name':user_name, 'img_name': img_name})

def deleteOfferF(req,id):
    user2 = addOfferM.objects.get(id=id)
    
    file_path = os.path.join(settings.MEDIA_ROOT, user2.offer_file.name)
    
    if os.path.exists(file_path):
        os.remove(file_path)

    user2.delete()
    return redirect ('/viewoffer')

def addPhotoF(req):
    user_name = req.session.get('name')
    img_name = req.session.get('uploaded_fileR')
    if req.method == "POST" and req.FILES['photo_file']:
        photo_title = req.POST['photo_title']
        photo_contain = req.POST['photo_contain']
        photo_file = req.FILES['photo_file']
        
        fs = FileSystemStorage()
        nameF = fs.save(photo_file.name, photo_file)
        file_url = fs.url(nameF)

        print(photo_title,photo_contain,file_url)

        data = addPhotoM(
            photo_title = photo_title,
            photo_contain = photo_contain,
            photo_file = photo_file,
        )
        data.save()
        print("data submitted...")
    return render(req,"addPhoto.html", {'user_name':user_name, 'img_name': img_name})

def viewPhotoF(req):
    user_name = req.session.get('name')
    img_name = req.session.get('uploaded_fileR')
    photoV = addPhotoM.objects.all()
    return render(req, 'viewPhoto.html', {'photoV': photoV, 'user_name':user_name, 'img_name': img_name})

def deletePhotoF(req,id):
    user3 = addPhotoM.objects.get(id=id)
    
    file_path = os.path.join(settings.MEDIA_ROOT, user3.photo_file.name)
    
    if os.path.exists(file_path):
        os.remove(file_path)

    user3.delete()
    return redirect ('/viewphoto')

def editPhotoF(req, id):
    user_name = req.session.get('name')
    img_name = req.session.get('uploaded_fileR')
    user3 = addPhotoM.objects.get(id=id)

    if req.method == 'POST':
        user3.photo_title = req.POST['photo_title']
        user3.photo_contain = req.POST['photo_contain']

        if 'photo_file' in req.FILES:
            old_file_path = os.path.join(settings.MEDIA_ROOT, user3.photo_file.name)
            if os.path.exists(old_file_path):
                os.remove(old_file_path)

            photo_file = req.FILES['photo_file']
            fs = FileSystemStorage()
            filename = fs.save(photo_file.name, photo_file)
            user3.photo_file = filename

        user3.save()
        return redirect('/viewphoto')
    return render(req, 'addPhoto.html', {'user3': user3, 'user_name':user_name, 'img_name': img_name})

def addCardF(req):
    user_name = req.session.get('name')
    img_name = req.session.get('uploaded_fileR')
    if req.method == "POST" and req.FILES['card_file']:
        card_title = req.POST['card_title']
        card_contain = req.POST['card_contain']
        card_file = req.FILES['card_file']
        card_date = req.POST['card_date']
        
        fs = FileSystemStorage()
        nameF = fs.save(card_file.name, card_file)
        file_url = fs.url(nameF)

        print(card_title,card_contain,card_date,file_url)

        data = addCardM(
            card_title = card_title,
            card_contain = card_contain,
            card_file = card_file,
            card_date = card_date,
        )
        data.save()
        print("data submitted...")
    return render(req,"addCard.html", {'user_name':user_name, 'img_name': img_name})

def viewCardF(req):
    user_name = req.session.get('name')
    img_name = req.session.get('uploaded_fileR')
    cardV = addCardM.objects.all()
    return render(req, 'viewCard.html', {'cardV': cardV, 'user_name':user_name, 'img_name': img_name})

def deleteCardF(req,id):
    card = addCardM.objects.get(id=id)
    
    file_path = os.path.join(settings.MEDIA_ROOT, card.card_file.name)
    
    if os.path.exists(file_path):
        os.remove(file_path)

    card.delete()
    return redirect ('/viewcard')


def editCardF(req, id):
    user_name = req.session.get('name')
    img_name = req.session.get('uploaded_fileR')
    card = addCardM.objects.get(id=id)

    if req.method == 'POST':
        card.card_title = req.POST['card_title']
        card.card_contain = req.POST['card_contain']

        if 'card_file' in req.FILES:
            old_file_path = os.path.join(settings.MEDIA_ROOT, card.card_file.name)
            if os.path.exists(old_file_path):
                os.remove(old_file_path)

            card_file = req.FILES['card_file']
            fs = FileSystemStorage()
            filename = fs.save(card_file.name, card_file)
            card.card_file = filename

        card.save()
        return redirect('/viewcard')
    return render(req, 'addCard.html', {'card': card, 'user_name':user_name, 'img_name': img_name})

def viewConF(req):
    user_name = req.session.get('name')
    img_name = req.session.get('uploaded_fileR')

    query = req.GET.get('q')
    if query:
        contactV = Contact.objects.filter(contact_n__icontains=query)
    else:
        contactV = Contact.objects.all()
    return render(req, 'viewContact.html', {'contactV': contactV, 'user_name':user_name, 'img_name':img_name})

def deleteConF(req,id):
    con = Contact.objects.get(id=id)
    con.delete()
    return redirect ('/viewcontact')