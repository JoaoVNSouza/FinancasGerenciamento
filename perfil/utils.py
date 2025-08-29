def calcula_total(lista_objeto, campo):
    """
        Calcula o total dos valores de uma lista de contas.

        Parameters:
            contas (list): Lista de objetos Conta.

        Returns:
            float: Total dos valores das contas.
    """

    total = sum(float(getattr(objeto, campo)) for objeto in lista_objeto)
    total = '{0:_.2f}'.format(total).replace('.', ',').replace('_', '.')
    return total
