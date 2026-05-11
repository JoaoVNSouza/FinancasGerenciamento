from django.shortcuts import render, redirect, HttpResponse
from perfil.models import Conta, Categoria
from .models import Valores
from django.contrib import messages
from datetime import datetime, timedelta
from django.template.loader import render_to_string
from django.conf import settings
import os
from io import BytesIO


# Create your views here.
def novo_valor(request):
    if request.method == 'GET':
        contas = Conta.objects.all()
        categorias = Categoria.objects.all()

        return render(request, 'novo_valor.html', context={
            'contas': contas,
            'categorias': categorias
        })

    elif request.method == 'POST':
        valor = request.POST.get('valor')
        categoria = request.POST.get('categoria')
        descricao = request.POST.get('descricao')
        data = request.POST.get('data')
        conta = request.POST.get('conta')
        tipo = request.POST.get('tipo')

        # Buscar a categoria e a conta ou pegar apenas o id.
        valores = Valores(
            valor=valor,
            categoria_id=categoria,
            descricao=descricao,
            data=data,
            conta_id=conta,
            tipo=tipo
        )
        valores.save()

        conta = Conta.objects.get(id=conta)
        if tipo == 'E':
            conta.valor += float(valor)
            conta.save()
            messages.success(request, 'Entrada cadastrada com sucesso!')
        else:
            conta.valor -= float(valor)
            conta.save()
            messages.success(request, 'Saída cadastrada com sucesso!')

        # print(valor, categoria, descricao, data, conta)

        return redirect('novo_valor')


def view_extrato(request):
    if request.method == 'GET':

        contas = Conta.objects.all()
        categorias = Categoria.objects.all()

        # Botão limpar.
        if not request.GET.get('limpar'):

            conta_id = request.GET.get('conta')
            categoria_id = request.GET.get('categoria')
            periodo = request.GET.get('periodo')
            valores = Valores.objects.filter(data__month=datetime.now().month)

            if conta_id and categoria_id and periodo:
                data = datetime.now() - timedelta(days=7)
                # Data tem que ser igual ou maior que a data atual - 7 dias.
                valores = Valores.objects.filter(
                    data__gte=data,
                    conta_id=conta_id,
                    categoria_id=categoria_id
                )

        return render(request, 'view_extrato.html', context={
            'contas': contas,
            'categorias': categorias,
            'valores': valores
        })


def exportar_pdf(request):
    from weasyprint import HTML  # import lazy: GTK runtime só é exigido aqui

    valores = Valores.objects.filter(data__month=datetime.now().month)
    contas = Conta.objects.all()
    categorias = Categoria.objects.all()

    path_template = os.path.join(
        settings.BASE_DIR, 'static/partials/extrato.html')
    path_output = BytesIO()

    template_render = render_to_string(
        path_template, {'valores': valores, 'contas': contas, 'categorias': categorias})
    HTML(string=template_render).write_pdf(path_output)

    path_output.seek(0)

    return FileResponse(path_output, filename="extrato.pdf")
