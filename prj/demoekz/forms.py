from django.forms import ModelForm

from demoekz.models import Partner, PartnerProduct


class RequestForm(ModelForm):
    class Meta:
        model = PartnerProduct  # лучше бы я назвал таблицу заявкой, но уже пофик
        fields = ["partner", "product", "quantity"]


class PartnerForm(ModelForm):
    class Meta:
        model = Partner
        fields = [
            "type",
            "name",
            "director",
            "email",
            "phone",
            "address",
            "rating",
        ]
