agenda = ["11 98765-4321", "(011) 9 2345-6789", "+55 11 93456 7890",
          "94321-0987", "(21) 99467-8901", "94321-098"]

for anotado in agenda:
    digitos = ""
    for caractere in anotado:
        if caractere.isdigit():
            digitos = digitos + caractere
    if len(digitos) < 9:
        print(f"{anotado:<20} -> incompleto ({len(digitos)} dígitos)")
        continue
    local = digitos[-9:]                  # os 9 do celular em si
    prefixo = digitos[:-9]                # o que vier antes: 011, 55 11...
    if prefixo not in ("", "11", "011", "5511"):
        print(f"{anotado:<20} -> não é DDD 11, conferir à mão")
        continue
    print(f"{anotado:<20} -> +55 11 {local[:5]}-{local[5:]}")
