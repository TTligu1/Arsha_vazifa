from django.shortcuts import render
from myapp.models import Portfolio, Type, Service, TeamMember, Murojaat , Subscribe
from django.db.models import Q
import datetime


# Create your views here.

def home(request):
    if 'subject' in request.POST:
        ismi = request.POST.get('name')
        mail = request.POST.get('email')
        mavzu = request.POST.get('subject')
        xabar = request.POST.get('message')
        vaqt = datetime.datetime.now()
        Murojaat.objects.create(name=ismi,mail=mail, title=mavzu,text=xabar,date=vaqt).save()
    portfolios = Portfolio.objects.all()

    services = Service.objects.filter(is_active=True)

    team_members = TeamMember.objects.filter(is_active=True)


    if 'soz' in request.POST:
        text = str(request.POST.get('soz'))
        text = text.strip()
        qidirish = Q(nomi__startswith = text) | Q(company_name__startswith = text) |\
                   Q(date__startswith = text) | Q(url__startswith = text) |\
                    Q(malumot__startswith = text) | Q(tur__nomi__startswith = text)
        works = Portfolio.objects.filter(qidirish)
        turlar = Type.objects.all()


    else:
        works = Portfolio.objects.all()
        turlar = Type.objects.all()

    context = {
        "portfolios": works,
        "services": services,
        "team_members": team_members,
        "works": works,
        "turlar": turlar,
    }
    return render(request, 'myapp/index.html', context)


def filter_index(malumot, id):
    works = Portfolio.objects.filter(tur_id=id)
    turlar = Type.objects.all()
    return render(malumot, 'myapp/index.html', {'works': works, 'types': turlar})


def portfolio_details(request):
    return render(request, 'myapp/portfolio-details.html')


def single_portfolio(malumot, id):
    work = Portfolio.objects.get(id=id)
    return render(malumot, 'myapp/portfolio-details.html', {'work': work})


def subscribe(malumot):
    if malumot.method == "POST":
        email = malumot.POST.get('email')

        Subscribe.objects.create(email=email).save()

    return render(malumot ,'myapp/index.html')

