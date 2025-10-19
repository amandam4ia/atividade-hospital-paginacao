from django.shortcuts import render, redirect
from django.core.paginator import Paginator
# fazer import de consulta
from .models import Consulta, Paciente
from .forms import PacienteForm


# Create your views here.
def lista_consultas(request):
    # Obtém os parâmetros de filtro da requisição
    nome_paciente = request.GET.get('nome_paciente', '')
    data_inicio = request.GET.get('data_inicio', '')
    data_fim = request.GET.get('data_fim', '')

    # Filtra as consultas com base nos parâmetros fornecidos
    consultas = Consulta.objects.all()

    if nome_paciente:
        consultas = consultas.filter(paciente__nome__icontains=nome_paciente)

    if data_inicio and data_fim:
        consultas = consultas.filter(data_hora__range=[data_inicio, data_fim])
    else:
        if data_inicio:
            consultas = consultas.filter(data_hora__gte=data_inicio)
        if data_fim:
            consultas = consultas.filter(data_hora__lte=data_fim)

    # Ordena por data_hora para evitar Warning de queryset sem ordem
    consultas = consultas.order_by('-data_hora')

    # Paginação: 10 itens por página
    paginator = Paginator(consultas, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    # Compact page range for template
    def compact_range(paginator, current, delta=2):
        total = paginator.num_pages
        if total <= 7:
            return list(range(1, total + 1))
        left = max(2, current - delta)
        right = min(total - 1, current + delta)
        range_list = [1]
        if left > 2:
            range_list.append('...')
        range_list.extend(range(left, right + 1))
        if right < total - 1:
            range_list.append('...')
        range_list.append(total)
        return range_list

    page_range_compact = compact_range(paginator, page_obj.number if page_obj.number else 1)

    return render(request, 'consulta/consulta_list.html', {
        'page_obj': page_obj,
        'nome_paciente': nome_paciente,
        'data_inicio': data_inicio,
        'data_fim': data_fim,
        'page_range': page_range_compact,
    })


def cadastrar_paciente(request):
    if request.method == 'POST':
        form = PacienteForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('listar_pacientes')
    else:
        form = PacienteForm()
    return render(request, 'consulta/cadastrar_paciente.html', {'form': form})


def listar_pacientes(request):
    nome = request.GET.get('nome', '').strip()
    cpf = request.GET.get('cpf', '').strip()
    pacientes = Paciente.objects.all().order_by('nome')  # Ordenar por nome

    if nome:
        pacientes = pacientes.filter(nome__icontains=nome)

    if cpf:
        pacientes = pacientes.filter(cpf__icontains=cpf)

    paginator = Paginator(pacientes, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    total = paginator.count
    start = (page_obj.number - 1) * paginator.per_page + 1 if total > 0 else 0
    end = start + len(page_obj.object_list) - 1 if total > 0 else 0

    context = {
        'pacientes': page_obj.object_list,
        'page_obj': page_obj,
        'paginator': paginator,
        'total': total,
        'start': start,
        'end': end,
        'nome': nome,
        'cpf': cpf,
    }
    return render(request, 'consulta/listar_pacientes.html', context)