from django.core.management.base import BaseCommand
from consulta.models import Paciente
import random
from datetime import date, timedelta

NOMES = [
    'Ana', 'Bruno', 'Carlos', 'Daniela', 'Eduardo', 'Fernanda', 'Gabriel', 'Helena', 'Igor', 'Juliana',
    'Lucas', 'Mariana', 'Nicolas', 'Olivia', 'Paulo', 'Quésia', 'Rafael', 'Sofia', 'Tiago', 'Vitória'
]
SOBRENOMES = [
    'Silva', 'Souza', 'Oliveira', 'Santos', 'Pereira', 'Lima', 'Carvalho', 'Ferreira', 'Almeida', 'Costa',
    'Martins', 'Rocha', 'Barbosa', 'Ramos', 'Teixeira', 'Gomes', 'Mendes', 'Araujo', 'Moura', 'Batista'
]

def gerar_nome():
    return f"{random.choice(NOMES)} {random.choice(SOBRENOMES)}"

def gerar_data_nascimento():
    base_date = date(1980, 1, 1)
    random_days = random.randint(0, 365 * 40)  # Gera uma data aleatória nos últimos 40 anos
    return base_date + timedelta(days=random_days)

class Command(BaseCommand):
    help = 'Popula o banco com 100 pacientes de teste.'

    def handle(self, *args, **kwargs):
        Paciente.objects.all().delete()  # Remove todos os pacientes existentes
        criados = 0
        for i in range(1, 101):
            nome = gerar_nome()
            data_nascimento = gerar_data_nascimento()
            Paciente.objects.create(
                nome=nome,
                data_nascimento=data_nascimento,
                cpf=f"000.000.000-{i:02d}",
                telefone=f"(11) 9{random.randint(1000, 9999)}-{random.randint(1000, 9999)}",
                endereco=f"Rua Exemplo {i}",
                email=f"{nome.lower().replace(' ','.')}@teste.com",
            )
            criados += 1
        self.stdout.write(self.style.SUCCESS(f'{criados} pacientes criados com sucesso!'))
