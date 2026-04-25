from django.shortcuts import render,redirect ,get_object_or_404
from django.contrib import auth
from . import views
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from .forms import Product_Form
from django.contrib import messages
from .models import ecommerce,Category, Sub_Category
from datetime import datetime
from django.core.paginator import Paginator, PageNotAnInteger, EmptyPage
def show_all(request):
    products = ecommerce.objects.all()
    page_num = request.GET.get('page')  # Creating the Total Page
    paginator = Paginator(products, 2)  # Setting total number of products in a page : 3

    try:
        products = paginator.page(page_num)  #
    except PageNotAnInteger:
        products = paginator.page(1)
    except EmptyPage:
        products = paginator.page(paginator.num_pages)
    context = {
        'products': products
    }
    return render(request,'showall.html',context)
def prod_details(request,pk):
    product = ecommerce.objects.get(id=pk)
    context = {
        'product': product
    }
    return render(request,'product_details.html',context)


def add_product(request):
    form=Product_Form()
    if request.method == 'POST':
        form = Product_Form(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            return redirect('show_all')
    return render(request, 'add_forms.html', {'form': form})

def update_doctor(request,pk):
    doctor = ecommerce.objects.get(id=pk)
    form=Product_Form(instance=doctor)
    if request.method=='POST':
        form=Product_Form(request.POST,request.FILES,instance=doctor)
        if form.is_valid():
            form.save()
            return redirect('show_all')
    return render(request,'update_details.html',{'form':form})

def delete_doctor(request,pk):
    doctor = ecommerce.objects.get(id=pk)
    doctor.delete()
    return redirect('show_all')

def product_list(request):
    products = ecommerce.objects.all()
    categories = Category.objects.all()
    subcategories = Sub_Category.objects.all()
    return render(request, 'product_list.html', {'products': products,'categories': categories,
                                    'subcategories': subcategories})


@login_required(login_url='accounts/login')
def product_delete(request, id):
    product = get_object_or_404(ecommerce, id=id)

    if request.method == "POST":
        product.delete()
        return redirect('product_list')

    return redirect('product_list')


@login_required(login_url='accounts/login')
def edit_product(request, pk):
    product = get_object_or_404(ecommerce, id=pk)

    if request.method == 'POST':
        form = Product_Form(request.POST, request.FILES, instance=product)
        if form.is_valid():
            form.save()

    return redirect('product_list')



@login_required(login_url='accounts/login')
def product_details_json(request, id):
    try:
        product = ecommerce.objects.get(id=id)
        data = {
            'id': product.id,
            'product_name': product.product_name,
            'brand_manufacturer': product.brand_manufacturer,
            'product_short_description': product.product_short_description,
            'product_full_description': product.product_full_description,
            'product_type': product.product_type,
            'model_number': product.model_number,
            'category': product.category.name if product.category else None,
            'sub_category': product.sub_category.name if product.sub_category else None,
            'sku': product.sku,
            'barcode_qr_code': product.barcode_qr_code,
            'base_price_mrp': str(product.base_price_mrp) if product.base_price_mrp else None,
            'selling_price': str(product.selling_price) if product.selling_price else None,
            'discount_type': product.discount_type,
            'discount_value': str(product.discount_value) if product.discount_value else None,
            'final_price': str(product.final_price) if product.final_price else None,
            'cost_price': str(product.cost_price) if product.cost_price else None,
            'profit_margin': str(product.profit_margin) if product.profit_margin else None,
            'tax_category': product.tax_category,
            'tax_percentage': str(product.tax_percentage) if product.tax_percentage else None,
            'tax_inclusive_exclusive': product.tax_inclusive_exclusive,
            'image': product.image.url if product.image else None,
            'qr_image': product.qr_image.url if product.qr_image else None,
            'document_pdf': product.document_pdf.url if product.document_pdf else None,
            'document_doc': product.document_doc.url if product.document_doc else None,
        }
        return JsonResponse(data)
    except ecommerce.DoesNotExist:
        return JsonResponse({'error': 'Product not found'}, status=404)

@login_required(login_url='accounts/login')
def add_products(request):
    if request.method == 'POST':
        try:
            # Create a new ecommerce instance
            product = ecommerce()

            # Map form fields to model fields
            product.product_name = request.POST.get('product_name')
            product.product_short_description = request.POST.get('product_short_description')
            product.product_full_description = request.POST.get('product_full_description')
            category_id = request.POST.get('category')
            sub_category_id = request.POST.get('sub_category')

            if category_id:
                product.category = Category.objects.get(id=category_id)

            if sub_category_id:
                product.sub_category = Sub_Category.objects.get(id=sub_category_id)
            # Handle image uploads
            if 'image' in request.FILES:
                product.image = request.FILES['image']
            if 'qr_image' in request.FILES:
                product.qr_image = request.FILES['qr_image']

            product.product_type = request.POST.get('product_type')
            product.brand_manufacturer = request.POST.get('brand_manufacturer')
            product.model_number = request.POST.get('model_number')
            product.sku = request.POST.get('sku') or '0'
            product.barcode_qr_code = request.POST.get('barcode_qr_code') or ''

            # Pricing fields
            product.base_price_mrp = request.POST.get('base_price_mrp') or 0
            product.selling_price = request.POST.get('selling_price') or 0
            product.discount_type = request.POST.get('discount_type')
            product.discount_value = request.POST.get('discount_value') or 0
            product.final_price = request.POST.get('final_price') or 0

            # Tax fields
            product.tax_category = request.POST.get('tax_category')
            product.tax_percentage = request.POST.get('tax_percentage') or 0
            product.tax_inclusive_exclusive = request.POST.get('tax_inclusive_exclusive')

            # Cost and profit
            product.cost_price = request.POST.get('cost_price') or 0
            product.profit_margin = request.POST.get('profit_margin') or 0

            # Document uploads
            if 'document_pdf' in request.FILES:
                product.document_pdf = request.FILES['document_pdf']
            if 'document_doc' in request.FILES:
                product.document_doc = request.FILES['document_doc']

            # Save to database
            product.save()
            messages.success(request, 'Product added successfully!')

            # Redirect to product list page
            return redirect('product_list')  # Change to your product list URL name

        except Exception as e:
            messages.error(request, f'Error adding product: {str(e)}')
            return redirect('product_list')  # Redirect even on error

    # If not POST, render the add product page
    return render(request, 'add_product.html')

@login_required(login_url='accounts/login')
def searchBar(request):
    if request.method == 'GET':  # get = Get => True
        query = request.GET.get('query')  # query = 999, ABC, ABC99, ABC99$#$#
        if query:  # True
            products = ecommerce.objects.filter(product_name__icontains=query)  # 999 = 4 records found
            return render(request, 'searchbar.html', {"products": products})
        else:
            print("No Products Found to show in the Database")
            return render(request, 'searchbar.html', {})

