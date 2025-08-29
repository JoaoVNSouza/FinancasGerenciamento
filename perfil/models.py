from django.db.models import Model, CharField, BooleanField, FloatField, ImageField


# Create your models here.
class Categoria(Model):
    categoria = CharField(max_length=50)
    essencial = BooleanField(default=False)
    valor = FloatField(default=0.0)

    def __str__(self):
        return self.categoria


class Conta(Model):
    banco_choices = (
        ('NU', 'Nubank'),
        ('IT', 'Itau'),
        ('BR', 'Bradesco'),
        ('CA', 'Caixa'),
        ('BB', 'Banco do Brasil'),
        ('OU', 'Outro'),
    )

    tipos_choices = (
        ('pf', 'Pessoa Física'),
        ('pj', 'Pessoa Jurídica'),
    )

    apelido = CharField(max_length=50)
    banco = CharField(max_length=2, choices=banco_choices, default='OU')
    tipo = CharField(max_length=2, choices=tipos_choices, default='pf')
    valor = FloatField(default=0.0)
    icone = ImageField(upload_to='icones')

    def __str__(self):
        return self.apelido
