import json
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from .models import Dealer,Review,CarMake,CarModel
from .forms import RegisterForm,ReviewForm

def home(request):
 state=request.GET.get('state','')
 dealers=Dealer.objects.all().order_by('name')
 if state:dealers=dealers.filter(state=state)
 return render(request,'home.html',{'dealers':dealers,'states':Dealer.objects.values_list('state',flat=True).distinct().order_by('state'),'selected_state':state})
def about(request):return render(request,'about.html')
def contact(request):return render(request,'contact.html')
def register(request):
 form=RegisterForm(request.POST or None)
 if request.method=='POST' and form.is_valid():
  user=form.save();login(request,user);return redirect('home')
 return render(request,'registration/register.html',{'form':form})
def dealer_detail(request,pk):
 dealer=get_object_or_404(Dealer,pk=pk)
 return render(request,'dealer_detail.html',{'dealer':dealer,'reviews':dealer.reviews.select_related('user','car_model')})
@login_required
def add_review(request,pk):
 dealer=get_object_or_404(Dealer,pk=pk)
 form=ReviewForm(request.POST or None)
 if request.method=='POST' and form.is_valid():
  review=form.save(commit=False);review.dealer=dealer;review.user=request.user;review.save()
  return redirect('dealer_detail',pk=pk)
 return render(request,'add_review.html',{'form':form,'dealer':dealer})
def dealer_dict(d):return {'id':d.id,'name':d.name,'state':d.state,'city':d.city,'address':d.address}
def api_dealers(request):return JsonResponse({'dealers':[dealer_dict(d) for d in Dealer.objects.all()]})
def api_dealer(request,pk):return JsonResponse(dealer_dict(get_object_or_404(Dealer,pk=pk)))
def api_dealers_state(request,state):return JsonResponse({'dealers':[dealer_dict(d) for d in Dealer.objects.filter(state__iexact=state)]})
def api_reviews(request,pk):
 get_object_or_404(Dealer,pk=pk)
 return JsonResponse({'reviews':[{'id':r.id,'name':r.user.username,'review':r.text,'purchase':r.purchase,'time':r.created_at.isoformat()} for r in Review.objects.filter(dealer_id=pk).select_related('user')]})
def api_cars(request):return JsonResponse({'makes':[{'id':m.id,'name':m.name} for m in CarMake.objects.all()],'models':[{'id':m.id,'name':m.name,'year':m.year,'make':m.make.name} for m in CarModel.objects.select_related('make')]})

@require_POST
def login_user(request):
    try:
        data = json.loads(request.body)
    except (json.JSONDecodeError, UnicodeDecodeError):
        return JsonResponse(
            {"status": "error", "message": "Invalid JSON"},
            status=400
        )

    username = data.get("userName", "")
    password = data.get("password", "")

    user = authenticate(
        request,
        username=username,
        password=password
    )

    if user is None:
        return JsonResponse(
            {
                "status": "error",
                "message": "Invalid credentials"
            },
            status=401
        )

    login(request, user)

    return JsonResponse({
        "status": "success",
        "userName": user.username
    })

from django.views.decorators.http import require_POST

@require_POST
def logout_user(request):
    logout(request)

    return JsonResponse({
        "userName": ""
    })


@require_POST
def registration(request):
    try:
        data = json.loads(request.body)
    except (ValueError, UnicodeDecodeError):
        return JsonResponse(
            {"error": "Invalid JSON"},
            status=400
        )

    username = str(data.get("userName", "")).strip()
    password = data.get("password", "")
    first_name = str(data.get("firstName", "")).strip()
    last_name = str(data.get("lastName", "")).strip()
    email = str(data.get("email", "")).strip()

    if not all([username, password, first_name, last_name, email]):
        return JsonResponse(
            {"error": "All fields are required"},
            status=400
        )

    if User.objects.filter(username=username).exists():
        return JsonResponse({
            "userName": username,
            "error": "Already Registered"
        }, status=409)

    if len(password) < 8:
        return JsonResponse(
            {"error": "Password must contain at least 8 characters"},
            status=400
        )

    user = User.objects.create_user(
        username=username,
        password=password,
        first_name=first_name,
        last_name=last_name,
        email=email
    )

    login(request, user)

    return JsonResponse({
        "userName": user.username,
        "status": "Authenticated"
    }, status=201)
