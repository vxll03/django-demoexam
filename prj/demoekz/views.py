from django.shortcuts import redirect, render
from demoekz.forms import PartnerForm, RequestForm
from demoekz.models import Partner, PartnerProduct, Product

# Тут мы пишем нашу основную логику , ща вс покажу

# Создаем функцию которая будет получать данные из БД
def list(request): # request обязательно!!!!
    # буду делать максимально просто, без сложных запросов
    partners = Partner.objects.all()
    result = []
    for partner in partners:
        partner_products = PartnerProduct.objects.filter(partner=partner)
        prices = [pproduct.quantity * pproduct.product.min_price for pproduct in partner_products] # вот так получили ценники реально 
        result.append({'partner': partner, 'price': round(sum(prices), 2)})
    return render(request, 'list.html', {'partners': result})


def create(request):
    if request.method == 'POST':
        partner_form = PartnerForm(request.POST)

        if partner_form.is_valid():
            partner_form.save()
            return redirect('list')
            
    else:
        partner_form = PartnerForm(request.POST)

    return render(request, 'create.html', {'partner_form': partner_form})


def update(request, pk=None): # здесь нам нужно будет первичный ключ указать
    partner = Partner.objects.filter(pk=pk)
    print(partner)
    if len(partner) == 0:
        return redirect('list') # проверка на существование

    if request.method == 'POST':
        partner_form = PartnerForm(request.POST, instance=partner.first(), prefix='partner')
        if partner_form.is_valid():
            partner_form.save()
            return redirect('list') # редирект по имени (name) из urls.py
    else:
        partner_form = PartnerForm(instance=partner.first(), prefix='partner')

    return render(request, 'update.html', {'partner_form': partner_form})


def products(request):
    products = Product.objects.all() # похоже на 2 модуль, но легче гораздо
    
    return render(request, 'products.html', {'products': products})