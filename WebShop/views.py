from django import forms
from django.shortcuts import get_object_or_404, redirect, render
from WebShop.models import Order, Product
# Create your views here.


class OrderForm(forms.Form):
    product = forms.ModelChoiceField(
        queryset=Product.objects.filter(is_available=True),
        required=False,
        empty_label='Выберите товар',
        label='Товар',
        widget=forms.Select(attrs={'class': 'form-select'}),
    )
    delivery_address = forms.CharField(
        max_length=255,
        label='Адрес доставки',
        widget=forms.TextInput(attrs={'class': 'form-control'}),
    )


def catalog(request):
    products = Product.objects.all()
    return render(request, 'catalog.html', {'products': products})

def orders(request):
    orders = Order.objects.all()
    return render(request, 'orders.html', {'orders': orders})


def order_create(request, product_id=None):
    selected_product = None
    if product_id is not None:
        selected_product = get_object_or_404(
            Product, id=product_id, is_available=True
        )

    form = OrderForm(
        request.POST or None,
        initial={'product': selected_product},
    )
    if request.method == 'POST' and form.is_valid():
        Order.objects.create(
            product=form.cleaned_data['product'],
            delivery_address=form.cleaned_data['delivery_address'],
        )
        return redirect('orders')

    return render(
        request,
        'order_create.html',
        {'form': form, 'selected_product': selected_product},
    )

def product_detail(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    return render(request, 'product_detail.html', {'product': product})