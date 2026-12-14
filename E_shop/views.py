from django.conf import settings
from django.shortcuts import render, redirect
from django.http import HttpResponse
from store_app.models import Product, Categories, Filter_Price, Color, Brand, Contact_us, Order, OrderItem
from django.core.mail import send_mail
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from store_app.cart import Cart
from django.views.decorators.csrf import csrf_exempt
import razorpay

# Razorpay client initialization
client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))


def BASE(request):
    return render(request, 'main/base.html')


def HOME(request):
    product = Product.objects.filter(status='Publish')
    context = {'product': product}
    return render(request, 'main/index.html', context)


def PRODUCT(request):
    product = Product.objects.filter(status='Publish')
    categories = Categories.objects.all()
    filter_price = Filter_Price.objects.all()
    color = Color.objects.all()
    brand = Brand.objects.all()

    CATID = request.GET.get('categories')
    PRICE_FILTER_ID = request.GET.get('filter_price')
    COLORID = request.GET.get('color')
    BRANDID = request.GET.get('brand')
    ATOZID = request.GET.get('ATOZ')
    ZTOAID = request.GET.get('ZTOA')
    PRICE_LOWTOHIGH = request.GET.get('PRICE_LOWTOHIGH')
    PRICE_HIGHTOLOW = request.GET.get('PRICE_HIGHTOLOW')
    NEW_PRODUCT = request.GET.get('NEW_PRODUCT')
    OLD_PRODUCT = request.GET.get('OLD_PRODUCT')

    if CATID:
        product = Product.objects.filter(categories=CATID, status='Publish')
    elif PRICE_FILTER_ID:
        product = Product.objects.filter(filter_price=PRICE_FILTER_ID, status='Publish')
    elif COLORID:
        product = Product.objects.filter(color=COLORID, status='Publish')
    elif BRANDID:
        product = Product.objects.filter(brand=BRANDID, status='Publish')
    elif ATOZID:
        product = Product.objects.filter(status='Publish').order_by('name')
    elif ZTOAID:
        product = Product.objects.filter(status='Publish').order_by('-name')
    elif PRICE_LOWTOHIGH:
        product = Product.objects.filter(status='Publish').order_by('price')
    elif PRICE_HIGHTOLOW:
        product = Product.objects.filter(status='Publish').order_by('-price')
    elif NEW_PRODUCT:
        product = Product.objects.filter(status='Publish', condition='New').order_by('-id')
    elif OLD_PRODUCT:
        product = Product.objects.filter(status='Publish', condition='Old').order_by('-id')

    context = {
        'product': product,
        'categories': categories,
        'filter_price': filter_price,
        'color': color,
        'brand': brand
    }
    return render(request, 'Main/product.html', context)


def SEARCH(request):
    query = request.GET.get('query')
    product = Product.objects.filter(name__icontains=query)
    return render(request, 'Main/search.html', {'product': product})


def PRODUCT_DETAIL_PAGE(request, id):
    prod = Product.objects.filter(id=id).first()
    return render(request, 'Main/product_single.html', {'prod': prod})


def CONTACT_PAGE(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message = request.POST.get('message')
        contact = Contact_us(name=name, email=email, subject=subject, message=message)
        contact.save()
    return render(request, 'Main/contact.html')


def HandleRegister(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        email = request.POST.get('email')
        pass1 = request.POST.get('pass1')
        customer = User.objects.create_user(username, email, pass1)
        customer.first_name = first_name
        customer.last_name = last_name
        customer.save()
        return redirect('register')
    return render(request, 'Registration/auth.html')


def HandleLogin(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            return redirect('login')
    return render(request, 'Registration/auth.html')


def HandleLogout(request):
    logout(request)
    return redirect('home')


@login_required(login_url="/login/")
def cart_add(request, id):
    cart = Cart(request)
    product = Product.objects.get(id=id)
    cart.add(product=product)
    return redirect("home")


@login_required(login_url="/login/")
def item_clear(request, id):
    cart = Cart(request)
    product = Product.objects.get(id=id)
    cart.remove(product)
    return redirect("cart_detail")


@login_required(login_url="/login/")
def item_increment(request, id):
    cart = Cart(request)
    product = Product.objects.get(id=id)
    cart.add(product=product)
    return redirect("cart_detail")


@login_required(login_url="/login/")
def item_decrement(request, id):
    cart = Cart(request)
    product = Product.objects.get(id=id)
    cart.decrement(product=product)
    return redirect("cart_detail")


@login_required(login_url="/login/")
def cart_clear(request):
    cart = Cart(request)
    cart.clear()
    return redirect("cart_detail")


@login_required(login_url="/login/")
def cart_detail(request):
    cart = request.session.get('cart', {})
    cart_total_amount = sum(int(cart[i]['price']) * cart[i]['quantity'] for i in cart)

    context = {
        'cart': cart,
        'cart_total_amount': cart_total_amount
    }
    return render(request, 'Cart/cart_details.html', context)


# Checkout with Razorpay Key
def Check_out(request):
    cart = request.session.get('cart', {})
    cart_total_amount = sum(
        int(cart[i]['price']) * cart[i]['quantity'] for i in cart
    )

    if cart_total_amount <= 0:
        return HttpResponse("Cart is empty or invalid total.", status=400)

    try:
        payment = client.order.create({
            "amount": int(cart_total_amount * 100),
            "currency": "INR",
            "payment_capture": 1
        })

        order_id = payment.get('id')

        if not order_id:
            print("⚠️ Razorpay order creation failed:", payment)
            return HttpResponse("Failed to create Razorpay order.", status=500)

        print("✅ Razorpay order created:", payment)

        context = {
            'cart_total_amount': cart_total_amount,
            'order_id': order_id,
            'payment': payment,
            'razorpay_key': settings.RAZORPAY_KEY_ID,
        }
        return render(request, 'Cart/checkout.html', context)

    except Exception as e:
        print("❌ Razorpay error:", str(e))
        return HttpResponse("Error while creating Razorpay order.", status=500)


# Place Order to handle COD and Online Payments
def PLACE_ORDER(request):
    if request.method == "POST":
        uid = request.session.get('_auth_user_id')
        user = User.objects.get(id=uid)
        cart = request.session.get('cart')
        firstname = request.POST.get('firstname')
        lastname = request.POST.get('lastname')
        country = request.POST.get('country')
        address = request.POST.get('address')
        city = request.POST.get('city')
        state = request.POST.get('state')
        postcode = request.POST.get('postcode')
        phone = request.POST.get('phone')
        email = request.POST.get('email')
        order_id = request.POST.get('order_id')
        amount = request.POST.get('amount')
        payment_method = request.POST.get('payment_method')  # new line

        # Handle payment type
        if payment_method == 'cod':
            paid = False
            payment_status = "Pending (COD)"
        else:
            paid = True
            payment_status = "Paid (Online)"

        order = Order(
            user=user,
            firstname=firstname,
            lastname=lastname,
            country=country,
            address=address,
            city=city,
            state=state,
            postcode=postcode,
            phone=phone,
            email=email,
            payment_id=order_id,
            amount=amount,
            paid=paid
        )
        order.save()

        for i in cart:
            total = int(cart[i]['price']) * cart[i]['quantity']
            item = OrderItem(
                user=user,
                order=order,
                product=cart[i]['name'],
                image=cart[i]['image'],
                quantity=cart[i]['quantity'],
                price=cart[i]['price'],
                total=total
            )
            item.save()
    return render(request, 'Cart/placeorder.html', {'order_id': order_id})


@csrf_exempt
def success(request):
    if request.method == "POST":
        a = request.POST
        order_id = ""
        for key, val in a.items():
            if key == 'razorpay_order_id':
                order_id = val
                break
        user = Order.objects.filter(payment_id=order_id).first()
        user.paid = True
        user.save()
    return render(request, 'Cart/thank_you.html')


def Your_Order(request):
    uid = request.session.get('_auth_user_id')
    user = User.objects.get(id=uid)
    order = OrderItem.objects.filter(user=user)
    return render(request, 'Main/your_order.html', {'order': order})


def ABOUT(request):
    return render(request, 'Main/about.html')