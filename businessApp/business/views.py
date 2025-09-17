from django.contrib import messages  
from django.shortcuts import redirect, render,get_object_or_404
from .forms import BusinessManForm,ProductsForm,LoginForm
from django.contrib.auth import authenticate,login,logout
from .models import BusinessMan,Products
from django.contrib.auth.tokens import default_token_generator
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from django.utils.encoding import force_bytes, force_str
from django.template.loader import render_to_string
from django.core.mail import send_mail
from django.conf import settings

def login(request):
    if request.method=="POST":
        form=LoginForm(request.POST)
        if form.is_valid():
            email=form.cleaned_data.get("email")
            password=form.cleaned_data.get("password")
            user=authenticate(request,email=email,password=password)

            try:
                user=BusinessMan.objects.get(email=email)
                if user.password==password:
                    request.session["business_id"]=user.id
                    messages.success(request,"login successfully")
                    return redirect("dashboard")
                else:
                    messages.error(request,"invalid password")
            except BusinessMan.DoesNotExist:
                messages.error(request,"Email does not exist")
        else:
            messages.error(request,"bad request")
    else:
        form=LoginForm()
    return render(request,"login.html",{"form":form})

def logout(request):
    logout(request)
    return redirect("login")

def businessman_register(request):
    if request.method == "POST":
        form = BusinessManForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Registration successful")
            return redirect("login")
        else:
            # Show actual form errors
            messages.error(request, f"Registration failed: {form.errors}")
    else:
        form = BusinessManForm()
    return render(request, "business.html", {"form": form})

            
def dashboard(request):
    business_id = request.session.get("business_id")
    if not business_id:
        return redirect("login")

    user = BusinessMan.objects.get(id=business_id)

    # Initialize forms
    profile_form = BusinessManForm(instance=user, prefix="profile")
    product_form = ProductsForm(prefix="product")

    if request.method == "POST":
        if "profile-submit" in request.POST:
            # Profile update form submitted
            profile_form = BusinessManForm(
                request.POST, request.FILES, instance=user, prefix="profile"
            )
            if profile_form.is_valid():
                profile_form.save()
                messages.success(request, "Profile updated successfully")
            else:
                messages.error(request, f"Profile update failed: {profile_form.errors}")

        elif "product-submit" in request.POST:
            # Product add form submitted
            product_form = ProductsForm(request.POST, request.FILES, prefix="product")
            if product_form.is_valid():
                product = product_form.save(commit=False)
                product.businessman = user
                product.save()
                messages.success(request, "Product added successfully")
                # Reset the form after save
                product_form = ProductsForm(prefix="product")
            else:
                messages.error(request, f"Product addition failed: {product_form.errors}")

    return render(request, "dashboard.html", {
        "user": user,
        "profile_form": profile_form,
        "product_form": product_form,
    })
def products(request):
    business_id=request.session.get("business_id")
    if not business_id:
        return redirect("login")
    businessman=BusinessMan.objects.get(id=business_id)
    if request.method=="POST":
        form=BusinessMan(request.POST,request.FILES)
        if form.is_valid():
            product=form.save(commit=False)
            product.businessman=businessman
            product.save()
            messages.success(request,"product added successfully")
            form=ProductsForm()
        else:
            messages.error(request,"product addition failed")
    else:
        form=ProductsForm()
    return render(request,"dashboard.html",{"form":form})

def business_password_reset(request):
    if request.method == "POST":
        email = request.POST.get("email")
        if BusinessMan.objects.filter(email=email).exists():
            user = BusinessMan.objects.get(email=email)
            token = default_token_generator.make_token(user)
            uid = urlsafe_base64_encode(force_bytes(user.pk))
            reset_link = request.build_absolute_uri(
                f"/accounts/reset/{uid}/{token}/"
            )
            message = render_to_string("registration/password_reset_email.html", {
                "user": user,
                "reset_link": reset_link,
            })
            send_mail(
                subject="Password Reset Request",
                message=message,
                from_email=settings.EMAIL_HOST_USER,
                recipient_list=[email],
                fail_silently=False,
            )
            messages.success(request, "Password reset link sent to your email.")
            return redirect("business_password_reset")
        else:
            messages.error(request, "Email not found in our records.")
    return render(request, "registration/password_reset_form.html")

def update_product(request, pk):
    business_id = request.session.get("business_id")
    if not business_id:
        return redirect("login")

    product = get_object_or_404(Products, pk=pk, businessman_id=business_id)

    if request.method == "POST":
        form = ProductsForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            form.save()
            messages.success(request, "Product updated successfully")
            return redirect("dashboard")
    else:
        form = ProductsForm(instance=product)

    return render(request, "update_product.html", {"form": form, "product": product})
