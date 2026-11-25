# Trabalho de Algoritmos e Estruturas de Dados

## Descrição

Este projeto tem como objetivo aplicar os conceitos de **algoritmos de ordenação** e **sistemas de recomendação utilizando grafos**, desenvolvidos em Python.

O trabalho está dividido em duas partes, cada uma abordando conceitos estudados em sala de aula.

---

# Parte 1 — Algoritmos de Ordenação

## Objetivo

Escolher uma situação em que diversos valores são cadastrados e precisam ser organizados utilizando diferentes algoritmos de ordenação.

Alguns exemplos de cenários:
- Lista de chamada de uma turma (nomes dos alunos).
- Lista de compras (nomes ou preços dos produtos).
- Temperaturas registradas durante uma semana.
- Valores de vendas durante um mês.

## Funcionalidades

O programa deverá apresentar um menu com as seguintes opções:

| Opção | Descrição |
|---|---|
| **Inserir** | Receber um valor digitado pelo usuário e adicioná-lo a um vetor não ordenado (lista Python). |
| **Mostrar** | Exibir todos os valores cadastrados. |
| **Ordenar com Algoritmo 1** | Ordenar os valores utilizando um algoritmo estudado em sala. |
| **Ordenar com Algoritmo 2** | Ordenar os valores utilizando outro algoritmo estudado em sala. |
| **Sair** | Encerrar a execução do programa. |

### Algoritmos disponíveis

A equipe deverá escolher dois algoritmos diferentes entre:

- Bubble Sort
- Insertion Sort
- Merge Sort
- Quick Sort

**Bônus:** Exibir a quantidade de operações ou iterações realizadas por cada algoritmo durante a ordenação.

---

# Parte 2 — Sistemas de Recomendação

## Objetivo

Desenvolver um sistema de recomendação utilizando **grafos e listas de adjacência**, representando elementos que possuem relações entre si.

Alguns exemplos de cenários:
- Rede social: pessoas conectadas por amizades.
- Spotify: músicas relacionadas por gênero ou características semelhantes.
- Recomendação de produtos: produtos relacionados por categoria ou similaridade.
- Filmes: filmes relacionados por gênero, atores ou temática.

## Funcionalidades

O programa deverá implementar:

### 1. Construção do grafo

- Criar uma lista de adjacência em Python.
- Representar os elementos do cenário escolhido como vértices.
- Representar as relações entre os elementos como arestas.

**Bônus:** Permitir que o usuário adicione novos elementos e conexões ao grafo.

### 2. Visualização do grafo

- Exibir graficamente o grafo utilizando a biblioteca apresentada em sala de aula.

### 3. Sistema de recomendação

- Solicitar ao usuário que digite um elemento existente no grafo.
- Identificar todos os elementos diretamente relacionados a ele.
- Exibir as recomendações encontradas.

**Exemplo:**

Se o elemento A estiver conectado aos elementos B e C, ao pesquisar A, o programa deverá apresentar:

```text
Elemento pesquisado: A

Recomendações:
- B
- C
```

### 4. Algoritmo de busca

Para realizar a identificação das conexões, utilizar como base um dos algoritmos estudados em sala:

- Busca em Largura (BFS).
- Busca em Profundidade (DFS).

A escolha do algoritmo fica a critério da equipe.

---

# Metodologia Avaliativa

## Entrega do código

- **Data:** 02/12/2026.
- **Horário limite:** 22:00.
- **Local:** Portal da disciplina.

O código será avaliado considerando:

- Atendimento aos requisitos solicitados no trabalho.
- Aplicação dos conceitos e algoritmos estudados em sala de aula.
- Organização e funcionamento da implementação.

**Importante:** Apenas um integrante do grupo deverá realizar o envio do trabalho. Os nomes de todos os integrantes devem estar identificados dentro do código.

## Apresentação

A apresentação será realizada no dia **02/12/2026**.

Durante a apresentação, cada equipe deverá:

1. Apresentar os temas escolhidos para as duas partes do trabalho.
2. Demonstrar o funcionamento dos programas.
3. Explicar quais algoritmos de ordenação foram utilizados.
4. Explicar qual algoritmo de busca foi utilizado no sistema de recomendação.

**Não é necessário preparar slides.** O professor passará individualmente em cada grupo para acompanhar a apresentação.
