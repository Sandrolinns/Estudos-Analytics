# Aula de reforço – A estrutura de uma classe Java

Para quem está começando. Duração: cerca de 40 minutos, com pausas para praticar.
Os exemplos usam o código que você já escreveu (`Produto`, `Contador`, `Aluno`).

---

## Parte 1 – O mapa: o que vai onde

Uma classe Java tem **dois níveis**. A maioria dos erros de iniciante é colocar algo no nível errado.

```
public class Produto {                      ← NÍVEL 1: o corpo da classe
                                               aqui só entram DECLARAÇÕES:
    String nome;                               • atributos
    static int totalProdutos;
                                               • construtores
    public Produto(String nome) {              • métodos
        this.nome = nome;                    ← NÍVEL 2: dentro de um método ou construtor
        totalProdutos++;                        aqui entram COMANDOS:
    }                                           • atribuições, chamadas, println, if, for...

    void exibir() {
        System.out.println(nome);            ← NÍVEL 2
    }
}
```

### A regra de ouro

| Onde estou? | O que pode aparecer |
|---|---|
| **Corpo da classe** (fora dos métodos) | atributos, construtores, métodos |
| **Dentro de um método ou construtor** | variáveis locais e comandos |

Os erros que você viu em `Produto.java` (`int numero = 10;` e `aumentaPrimitivo(numero);` soltos na classe) são exatamente a violação dessa regra: **comandos no nível 1**.

---

## Parte 2 – As seis peças

### 1. Classe
O **molde**. Descreve como serão os objetos. `public class Produto { ... }`

### 2. Objeto (instância)
Uma **coisa concreta** criada a partir do molde, com `new`.
`Produto p1 = new Produto(...);` — `p1` é uma instância de `Produto`.
Cada objeto tem os seus próprios valores.

### 3. Atributo (variável de instância)
Um dado que **cada objeto guarda**. Fica no corpo da classe, fora dos métodos, **sem** `static`.
`String nome;` → `p1.nome` e `p2.nome` são independentes.

### 4. Construtor
Um bloco que **roda quando o objeto é criado** (`new`). Duas características:
- tem o **mesmo nome da classe**;
- **não tem tipo de retorno** (nem `void`).

`public Produto(String nome) { this.nome = nome; }`

### 5. Método
Uma **ação** que o objeto sabe fazer. Tem tipo de retorno (`void` se não devolve nada), nome e parênteses.
`void exibir() { ... }`

### 6. `static`
Quer dizer "**pertence à classe**, não a um objeto". Existe **um só**, compartilhado.
- atributo estático: `static int totalProdutos;` → chamado como `Produto.totalProdutos`
- método estático: `static int getTotalProdutos()` → chamado como `Produto.getTotalProdutos()`

---

## Parte 3 – Como reconhecer cada peça

Olhe a linha e pergunte, nesta ordem:

| Pergunta | Se sim, é... |
|---|---|
| Tem `(` e `)` e um `{` depois? | um **método** ou **construtor** |
| Tem o nome da classe e **nenhum tipo** antes do nome? | **construtor** |
| Tem tipo (`void`, `int`, `String`...) antes do nome e parênteses? | **método** |
| Tem `static` antes? | é da **classe** (estático) |
| Não tem parênteses e termina em `;` ou `= valor;`? | **atributo** |

Exemplos:

| Linha | Peça |
|---|---|
| `String nome;` | atributo de instância |
| `static int totalProdutos;` | atributo estático |
| `public Produto(String nome) {` | construtor |
| `void exibirProduto() {` | método de instância |
| `static int getTotalProdutos() {` | método estático |

---

## Parte 4 – Como cada peça é usada

| Peça | Como se usa | Exemplo |
|---|---|---|
| construtor | `new` + nome da classe | `Produto p1 = new Produto("Arroz");` |
| atributo de instância | objeto + ponto | `p1.nome` |
| método de instância | objeto + ponto + `()` | `p1.exibirProduto();` |
| atributo estático | **classe** + ponto | `Produto.totalProdutos` |
| método estático | **classe** + ponto + `()` | `Produto.getTotalProdutos();` |

### Por que o `main` é `static`
O Java precisa iniciar o programa **antes** de existir qualquer objeto. Por isso o `main` é `static`. Consequência: dentro do `main`, para usar um atributo ou método de instância, é preciso **criar um objeto antes** e chamar por ele (`p1.exibirProduto()`).

### `this`
Dentro de um método ou construtor, `this` significa **"este objeto"**. Serve para distinguir o atributo do parâmetro de mesmo nome:
`this.nome = nome;` → "o atributo `nome` deste objeto recebe o valor do parâmetro `nome`".

---

## Parte 5 – Primitivo × objeto ao passar para um método

| Tipo | O que a variável guarda | O que o método recebe | Resultado |
|---|---|---|---|
| `int`, `double`, `boolean`... | o **valor** | uma **cópia** | o método **não** altera o original |
| objeto (`Produto`, `String`...) | o **endereço** do objeto | uma cópia do **endereço** | o método **altera** o mesmo objeto |

Por isso `aumentaPrimitivo(numero)` deixa `numero` em 10, mas `atualizarPreco(p1, 19.90)` muda o preço de `p1`.

---

## Parte 6 – Exercícios de fixação

Resolva sem olhar acima. Responda com "nível 1" ou "nível 2" e o nome da peça.

**A.** Classifique cada linha de uma classe `Livro`:
```java
String titulo;                       // ?
int paginas;                         // ?
static int totalLivros;              // ?
public Livro(String titulo) {        // ?
    this.titulo = titulo;            // ?
    totalLivros++;                   // ?
}
void exibir() {                      // ?
    System.out.println(titulo);      // ?
}
static int getTotalLivros() {        // ?
```

**B.** Qual linha **não pode** ficar no corpo da classe (nível 1)?
```java
int idade = 30;
System.out.println(idade);
String nome;
```

**C.** O que imprime? (preveja antes de rodar)
```java
Livro a = new Livro("Java");
Livro b = new Livro("Python");
System.out.println(Livro.getTotalLivros());
System.out.println(a.titulo);
```

**D.** Corrija este código, apontando o erro de cada linha:
```java
public class Teste {
    int x = 5;
    System.out.println(x);
    public static void main(String[] args) {
        exibir();
    }
    void exibir() { System.out.println(x); }
}
```

**E.** Escreva, do zero, a classe `Aluno` com: atributo `nome`, atributo estático `totalAlunos`, construtor que recebe o nome e incrementa o total, método `apresentar()` que imprime o nome, e um `main` que cria dois alunos e imprime o total.

---

## Fontes para aprofundar

- Oracle, *The Java Tutorials*, lição "Classes and Objects": https://docs.oracle.com/javase/tutorial/java/javaOO/index.html (em inglês; os exemplos foram escritos para o JDK 8)
  - Construtores: https://docs.oracle.com/javase/tutorial/java/javaOO/constructors.html
  - Membros estáticos: https://docs.oracle.com/javase/tutorial/java/javaOO/classvars.html
  - Criação de objetos: https://docs.oracle.com/javase/tutorial/java/javaOO/objectcreation.html
- Dev.java, *Creating Classes*: https://dev.java/learn/classes-objects/creating-classes/ (em inglês)
- DIO, "Anatomia das Classes em Java: guia para iniciantes": https://www.dio.me/articles/anatomia-das-classes-em-java-guia-para-iniciantes (em português)
- Cursa, "Classes e Objetos: Construtores": https://cursa.app/pt/pagina/classes-e-objetos-construtores (em português)
- UFMG (DCC), slides de POO em Java: https://homepages.dcc.ufmg.br/~figueiredo/disciplinas/aulas/poo-java-objetos_v01.pdf (em português)

As fontes em português são artigos de plataformas de cursos; a documentação da Oracle é a referência mais confiável. Para importar no NotebookLM, copie as URLs acima em "Adicionar fonte".
