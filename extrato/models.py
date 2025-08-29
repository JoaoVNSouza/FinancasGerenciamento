from django.db.models import Model, FloatField, CharField, DateField, ForeignKey, CASCADE, DO_NOTHING
from perfil.models import Categoria, Conta


# Create your models here.
class Valores(Model):
    choices_tipo = (
        ('E', 'Entrada'),
        ('S', 'Saída')
    )

    valor = FloatField()
    categoria = ForeignKey(Categoria, on_delete=DO_NOTHING)
    descricao = CharField(max_length=100)
    data = DateField()
    conta = ForeignKey(Conta, on_delete=DO_NOTHING)
    tipo = CharField(max_length=1, choices=choices_tipo)

    def __str__(self):
        return self.descricao
