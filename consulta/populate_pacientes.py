from .models import Paciente

def populate_pacientes():
    """Popula o banco de dados com 100 pacientes aleatórios."""
    pacientes = []
    for i in range(1, 101):
        pacientes.append(Paciente(
            nome=f"Paciente {i}",
            data_nascimento="1990-01-01",
            cpf=f"{i:03d}.{i:03d}.{i:03d}-00",
            telefone=f"(11) 9{i:04d}-{i:04d}",
            endereco=f"Rua {i}, Bairro {i}",
            email=f"paciente{i}@email.com",
        ))

    Paciente.objects.bulk_create(pacientes)
    print("100 pacientes criados com sucesso!")

# Exemplo de execução
if __name__ == "__main__":
    populate_pacientes()