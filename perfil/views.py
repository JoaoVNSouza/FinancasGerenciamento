from django.shortcuts import render, redirect
from .models import Categoria, Conta
from django.contrib import messages
from .utils import calcula_total
import pyautogui as pag
from extrato.models import Valores


# Create your views here.
def home(request):
    contas = Conta.objects.all()
    categorias = Categoria.objects.all()
    valores_saida = Valores.objects.filter(tipo='S')
    valores_entrada = Valores.objects.filter(tipo='E')

    total_saidas = sum(float(valor.valor) for valor in valores_saida)
    total_entradas = sum(float(valor.valor) for valor in valores_entrada)

    return render(request, 'home.html', context={
        'contas': contas,
        'categorias': categorias,
        'total': calcula_total(contas, 'valor'),
        'total_saidas': '{:_.2f}'.format(total_saidas).replace('.', ',').replace('_', '.'),
        'total_entradas': '{:_.2f}'.format(total_entradas).replace('.', ',').replace('_', '.'),
    })


def gerenciar(request):

    # Listar contas.
    contas = Conta.objects.all()
    categorias = Categoria.objects.all()

    if request.method == 'GET':

        return render(request, 'gerenciar.html', context={
            'contas': contas,
            'categorias': categorias,
            'total': calcula_total(contas, 'valor')
        })

    elif request.method == 'POST':

        # Criar Conta.
        if 'apelido' in request.POST:
            apelido = request.POST.get('apelido')
            banco = request.POST.get('banco')
            tipo = request.POST.get('tipo')
            valor = request.POST.get('valor')
            icone = request.FILES.get('icone')

            # print(apelido, banco, tipo, valor, imagem)

            if apelido and banco and tipo and valor and icone:
                # Verificar se a conta já existe.
                conta = Conta.objects.filter(apelido=apelido).first()

                if conta:
                    messages.error(
                        request, 'Já existe uma conta com esse apelido.')
                else:
                    conta = Conta(
                        apelido=apelido,
                        banco=banco,
                        tipo=tipo,
                        valor=valor,
                        icone=icone
                    )
                    conta.save()
                    messages.success(request, 'Conta criada com sucesso!')
            else:
                messages.error(
                    request, 'Preencha todos os campos obrigatórios.')

        # Nova Categoria de gasto.
        if 'categoria' in request.POST:
            categoria = request.POST.get('categoria')
            essencial = request.POST.get('essencial') == 'on'
            valor = request.POST.get('valor')

            if not categoria:
                messages.error(request, 'Preencha o campo categoria.')
            else:
                # Verificar se a categoria já existe.
                categoria_existente = Categoria.objects.filter(
                    categoria=categoria).first()
                if categoria_existente:
                    messages.error(request, 'Categoria já existe.')
                else:
                    nova_categoria = Categoria(
                        categoria=categoria,
                        essencial=essencial
                    )
                    nova_categoria.save()
                    messages.success(request, 'Categoria criada com sucesso!')
            print(categoria, essencial, valor)

        return redirect('gerenciar')


def deletar_conta(request, id):
    try:
        conta = Conta.objects.get(id=id)
        conta.delete()
        messages.success(request, 'Conta deletada com sucesso!')
    except Conta.DoesNotExist:
        messages.error(request, 'Conta não encontrada.')
    finally:
        return redirect('gerenciar')


def update_categoria(request, id):
    try:
        categoria = Categoria.objects.get(id=id)
        categoria.essencial = not categoria.essencial
        categoria.save()
        messages.success(request, 'Categoria atualizada com sucesso!')

    except Categoria.DoesNotExist:
        messages.error(request, 'Categoria não encontrada.')

    finally:
        return redirect('gerenciar')
