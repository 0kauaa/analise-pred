# Tarefa: revisão de correlação

## Dados

Imagine que foram coletados dados de 3 imóveis:

- X1: área do imóvel (m²)
- X2: quantidade de lâmpadas
- Y: preço final de venda (milhares de R$)

| Imóvel | X1 | X2 | Y |
|---|---:|---:|---:|
| A | 10 | 11 | 20 |
| B | 20 | 24 | 30 |
| C | 30 | 25 | 40 |

## 1) Médias

- Média de X1 = (10 + 20 + 30) / 3 = 20
- Média de X2 = (11 + 24 + 25) / 3 = 20
- Média de Y = (20 + 30 + 40) / 3 = 30

## 2) Desvios padrão

Usando a amostra:

- X1: desvios = [-10, 0, 10]
- X2: desvios = [-9, 4, 5]
- Y: desvios = [-10, 0, 10]

Soma dos quadrados:

- Σ(X1 - X1̄)^2 = 100 + 0 + 100 = 200
- Σ(X2 - X2̄)^2 = 81 + 16 + 25 = 122
- Σ(Y - Ȳ)^2 = 100 + 0 + 100 = 200

Portanto:

- s_X1 = sqrt(200 / (3 - 1)) = sqrt(100) = 10
- s_X2 = sqrt(122 / (3 - 1)) = sqrt(61) ≈ 7.81
- s_Y = sqrt(200 / (3 - 1)) = 10

## 3) Correlação de Pearson

### Correlação entre X1 e Y

r = Σ[(X1 - X1̄)(Y - Ȳ)] / sqrt(Σ(X1 - X1̄)^2 · Σ(Y - Ȳ)^2)

Cálculo do numerador:

- (-10)(-10) + 0·0 + (10)(10) = 100 + 0 + 100 = 200

Então:

r_X1Y = 200 / sqrt(200 · 200) = 200 / 200 = 1

Conclusão: correlação perfeita positiva.

### Correlação entre X1 e X2

r = Σ[(X1 - X1̄)(X2 - X2̄)] / sqrt(Σ(X1 - X1̄)^2 · Σ(X2 - X2̄)^2)

Cálculo do numerador:

- (-10)(-9) + 0·4 + (10)(5) = 90 + 0 + 50 = 140

Então:

r_X1X2 = 140 / sqrt(200 · 122) = 140 / sqrt(24400) ≈ 0.896

Conclusão: correlação alta e positiva.

## 4) Matriz de correlação

A matriz final é:

| Variável | X1 | X2 | Y |
|---|---:|---:|---:|
| X1 | 1.000 | 0.896 | 1.000 |
| X2 | 0.896 | 1.000 | 0.896 |
| Y | 1.000 | 0.896 | 1.000 |

Obs.: os valores faltantes são preenchidos pelas propriedades da matriz de correlação, como simetria e diagonal unitária.

## 5) Decisão de eliminação

Como Y é o que queremos prever, a variável a ser eliminada do modelo é X2.

Motivo:

- X1 tem correlação perfeita com Y (r = 1)
- X2 está altamente correlacionada com X1 (r ≈ 0,896), então é redundante
- manter X2 e X1 juntos aumenta multicolinearidade sem acrescentar informação relevante para a predição, quando X1 já explica bem Y

Conclusão: eliminar X2 e manter X1 como preditor principal.
