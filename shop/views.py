from django.shortcuts import render, redirect, get_object_or_404
from .models import Product, Category
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.contrib.auth.views import LoginView
from django.contrib.auth.decorators import login_required

from django.contrib.auth import logout
from django.shortcuts import redirect
from django.core.paginator import Paginator
from .models import Product, Category, Comment

from django.core.paginator import Paginator

def logout_user(request):
    logout(request)
    return redirect('home')
def home(request):
    category_name = request.GET.get('category')
    search = request.GET.get('search')

    products = Product.objects.all()

    if search:
        products = products.filter(title__icontains=search)

    if category_name:
        products = products.filter(category__name=category_name)

    paginator = Paginator(products, 3)

    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'page_obj': page_obj,
    }

    return render(request, 'shop/home.html', context)

def product_detail(request, pk):

    product = get_object_or_404(Product, id=pk)

    if request.method == "POST":

        text = request.POST.get('text')

        if text and request.user.is_authenticated:

            Comment.objects.create(
                product=product,
                author=request.user,
                text=text
            )

    context = {
        'product': product
    }

    return render(
        request,
        'shop/product_detail.html',
        context
    )
@login_required
def create_comment(request, pk):

    product = get_object_or_404(Product, id=pk)

    if request.method == "POST":

        text = request.POST.get('text')

        Comment.objects.create(
            author=request.user,
            product=product,
            text=text
            )

    return redirect('product_detail',pk=product.id)
@login_required
def create_product(request):
    categories = Category.objects.all()

    if request.method == "POST":
        title = request.POST.get("title")
        price = request.POST.get("price")
        description = request.POST.get("description")
        image = request.FILES.get("image")
        category_id = request.POST.get("category")

        category = Category.objects.get(id=category_id)

        Product.objects.create(
            title=title,
            price=price,
            description=description,
            productImage=image,
            category=category,
            author=request.user
        )

        return redirect("home")

    return render(
        request,
        "shop/create_product.html",
        {"categories": categories}
    )

@login_required
def update_product(request, pk):

    product = get_object_or_404(Product, id=pk)

    if product.author != request.user:
        return redirect('home')

    product = Product.objects.get(id=pk)

    if product.author == request.user:
        return redirect('home')
    categories = Category.objects.all()

    if request.method == 'POST':

        product.name = request.POST.get('name')
        product.price = request.POST.get('price')
        product.description = request.POST.get('description')

        category_id = request.POST.get('category')
        product.category = Category.objects.get(id=category_id)

        if request.FILES.get('image'):
            product.productImage = request.FILES.get('image')

        product.save()

        return redirect('/')


    return render(request, 'shop/update_product.html', {
        'product': product,
        'categories': categories
    })
@login_required
def delete_product(request, pk):
    product = Product.objects.get(id=pk)

    if product.author == request.user:
        return redirect('home')

    if request.method == 'POST':
        product.delete()
        return redirect('home')
    return render(request, 'shop/delete_product.html', {
        'product': product
    })
    product.delete()
    return redirect('/')

def register(request):
    form = UserCreationForm()

    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')

    return render(request, 'shop/register.html', {
        'form': form
        })

@login_required
def delete_comment(request, pk):
    comment = get_object_or_404(Comment, id=pk)

    if comment.author == request.user:
        return redirect('home')

    product_id = comment.product.id
    comment.delete()
    return redirect('product_detail', pk=product_id)
@login_required
def update_comment(request, pk):

    comment = get_object_or_404(Comment, id=pk)

    if comment.author != request.user:
        return redirect('home')

    if request.method == "POST":

        comment.text = request.POST.get('text')
        comment.save()

        return redirect(
            'product_detail',
            pk=comment.product.id
        )

    return render(
        request,
        'shop/update_comment.html',
        {
            'comment': comment
        }
    )
@login_required
def like_product(request, pk):

    product = get_object_or_404(Product,id=pk)

    if request.user in product.likes.all():
        product.likes.add(request.user)
    else:
        product.likes.add(request.user)

    return redirect('product_detail',pk=pk)
@login_required
def profile(request):
    products = Product.objects.filter(
        author=request.user
    )

    return render(
        request,
        'shop/profile.html',
        {
            'products': products
        }
    )

