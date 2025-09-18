from django.shortcuts import render,get_object_or_404
from admindata.models import addSliderM, addOfferM, addPhotoM, addCardM
from userdata.models import Contact

# Create your views here.
def indexF(req):
    sliderV = addSliderM.objects.all()
    offerV = addOfferM.objects.all()
    photoV = addPhotoM.objects.all()
    cardV = addCardM.objects.all()
    return render(req, "index.html", {'sliderV': sliderV, 'offerV': offerV, 'photoV': photoV, 'cardV': cardV})

def index2F(req):
    return render(req, "index2.html")

def aboutF(req):
    return render(req, "about.html")

def blogF(req):
    return render(req, "blog.html")

def blog_gridF(req):
    return render(req, "blog-grid.html")

def blog_singleF(req, id):
    cardV = get_object_or_404(addCardM, id=id)
    recent_posts = addCardM.objects.exclude(id=id)
    return render(req, "blog-single.html", {'cardV': cardV, 'recent_posts': recent_posts})

def clientsF(req):
    return render(req, "clients.html")

def contactF(req):
    if req.method == "POST":
        contact_n = req.POST['contact_n']
        contact_e = req.POST['contact_e']
        contact_s = req.POST['contact_s']
        contact_m = req.POST['contact_m']

        print(contact_n, contact_e, contact_s, contact_m)

        data = Contact(
            contact_n = contact_n,
            contact_e = contact_e,
            contact_s = contact_s,
            contact_m = contact_m,
        )
        data.save()
        print("Data Inserted C...")

    return render(req, "contact.html")

def servicesF(req):
    return render(req, "services.html")

def single_projectF(req):
    return render(req, "single-project.html")

def work3F(req):
    return render(req, "work-3columns.html")

def work4F(req):
    return render(req, "work-4columns.html")