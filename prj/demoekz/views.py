from django.shortcuts import render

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