# Atividade: Preditor de Churn Bayesiano

Plataforma fictícia: FlixNow (streaming). Objetivo: automatizar o alerta de risco de cancelamento (Churn) com o Teorema de Bayes e uma regra de negócio.

- Script executável: `Atividade_Teorema_de_Bayes.py`
- Critério de negócio: enviar cupom de retenção se a probabilidade final de churn for maior que 25%.

## Dados históricos

| Parâmetro             | Valor | Significado                                                                                      |
| ---------------------- | ----: | ------------------------------------------------------------------------------------------------ |
| P(Churn) = P(H)        |  0.10 | taxa geral de cancelamento (a priori)                                                            |
| P(Evidência \| Churn) |  0.80 | entre os que cancelam, 80% reduziram o uso do app em 50% nos últimos 15 dias (verossimilhança) |
| P(Evidência \| Ativo) |  0.20 | entre os ativos, 20% também reduzem o uso temporariamente (falso positivo)                      |

## 1) Fundamentação

- H = cliente vai cancelar (Churn)
- E = cliente reduziu o uso do app em 50% nos últimos 15 dias

Teorema de Bayes:

```
P(H|E) = P(E|H) · P(H) / P(E)
```

Probabilidade marginal (evidência total):

```
P(E) = P(E|H)·P(H) + P(E|~H)·P(~H)
```

## 2) Implementação em Python

```python
def preditor_churn_bayes(prior_churn, likelihood_menor_uso_churn, likelihood_menor_uso_ativo):
    """
    Calcula a probabilidade posterior de Churn usando o Teorema de Bayes.
    """
    # 1. Probabilidade complementar (clientes que não cancelam)
    prior_ativo = 1.0 - prior_churn

    # 2. Probabilidade Marginal / Total da Evidência P(E)
    prob_marginal_evidencia = (likelihood_menor_uso_churn * prior_churn) + \
                              (likelihood_menor_uso_ativo * prior_ativo)

    # 3. Fórmula de Bayes para a probabilidade posterior P(H|E)
    posterior_churn = (likelihood_menor_uso_churn * prior_churn) / prob_marginal_evidencia

    print("-" * 50)
    print(f"Probabilidade Base (Prior): {prior_churn * 100:.1f}%")
    print(f"Chance do cliente reduzir o uso geral (Marginal): {prob_marginal_evidencia * 100:.1f}%")
    print(f"NOVA Probabilidade de Churn após a evidência (Posterior): {posterior_churn * 100:.1f}%")

    # Tomada de decisão automatizada (regra de negócio: cupom se posterior > 25%)
    if posterior_churn > 0.25:
        print("   AÇÃO: Risco Alto! Disparar cupom de retenção imediatamente.")
    else:
        print("   AÇÃO: Risco Controlado. Manter fluxo normal de e-mails.")
    print("-" * 50)

    return posterior_churn
```

## 3) Cenário padrão

`preditor_churn_bayes(prior_churn=0.10, likelihood_menor_uso_churn=0.80, likelihood_menor_uso_ativo=0.20)`

Cálculo manual:

- P(~H) = 1 - 0.10 = 0.90
- P(E) = 0.80·0.10 + 0.20·0.90 = 0.08 + 0.18 = 0.26
- P(H|E) = 0.08 / 0.26 ≈ 0.3077

Saída do programa:

```
>>> Cenário Padrão (histórico da FlixNow)
--------------------------------------------------
Probabilidade Base (Prior): 10.0%
Chance do cliente reduzir o uso geral (Marginal): 26.0%
NOVA Probabilidade de Churn após a evidência (Posterior): 30.8%
   AÇÃO: Risco Alto! Disparar cupom de retenção imediatamente.
--------------------------------------------------
```

Conclusão: a evidência de menor uso eleva o risco de 10% para ~30.8%, acima do limiar de 25%. O cupom deve ser disparado.

## 4) Cenário A - Mudança de cenário (prior = 0.20)

Um concorrente agressivo entra no mercado e a taxa base de churn sobe para 20%.

`preditor_churn_bayes(prior_churn=0.20, likelihood_menor_uso_churn=0.80, likelihood_menor_uso_ativo=0.20)`

Cálculo manual:

- P(~H) = 1 - 0.20 = 0.80
- P(E) = 0.80·0.20 + 0.20·0.80 = 0.16 + 0.16 = 0.32
- P(H|E) = 0.16 / 0.32 = 0.50

Saída do programa:

```
>>> Cenário A: concorrente agressivo eleva o prior para 20%
--------------------------------------------------
Probabilidade Base (Prior): 20.0%
Chance do cliente reduzir o uso geral (Marginal): 32.0%
NOVA Probabilidade de Churn após a evidência (Posterior): 50.0%
   AÇÃO: Risco Alto! Disparar cupom de retenção imediatamente.
--------------------------------------------------
```

### Impacto do Prior

Dobrar o prior (10% → 20%) dobrou o posterior (30.8% → 50%), mesmo com o cliente exibindo exatamente o mesmo comportamento. Isso evidencia o papel do conhecimento prévio no Bayes:

- a evidência E é o mesmo sinal, mas a interpretação depende da "saúde" da base de clientes;
- com um prior mais alto, P(E|H)·P(H) pesa mais no numerador e o peso relativo do falso positivo P(E|~H)·P(~H) cai;
- consequência de negócio: em mercados mais competitivos, o mesmo comportamento de uso justifica uma intervenção de retenção muito mais agressiva. O modelo de churn não é estático: precisa do prior recalibrado conforme o contexto.

## 5) Cenário B - Ruído nos dados (falso positivo = 0.40)

Os clientes ativos também reduzem o uso por cansaço natural, elevando o falso sinal para 40%.

`preditor_churn_bayes(prior_churn=0.10, likelihood_menor_uso_churn=0.80, likelihood_menor_uso_ativo=0.40)`

Cálculo manual:

- P(~H) = 1 - 0.10 = 0.90
- P(E) = 0.80·0.10 + 0.40·0.90 = 0.08 + 0.36 = 0.44
- P(H|E) = 0.08 / 0.44 ≈ 0.1818

Saída do programa:

```
>>> Cenário B: ruído nos dados, falso sinal sobe para 40%
--------------------------------------------------
Probabilidade Base (Prior): 10.0%
Chance do cliente reduzir o uso geral (Marginal): 44.0%
NOVA Probabilidade de Churn após a evidência (Posterior): 18.2%
   AÇÃO: Risco Controlado. Manter fluxo normal de e-mails.
--------------------------------------------------
```

### O comportamento ainda justifica o cupom?

Não. Com mais ruído, reduzir o uso deixou de ser um bom discriminador de churn:

- o posterior caiu de 30.8% para ~18.2% (abaixo do limiar de 25%), então a regra de negócio manda manter o fluxo normal de e-mails;
- intuição: P(E|Churn) = 0.80 vs P(E|Ativo) = 0.40 antes era uma razão de verossimilhança de 4:1 (sinal forte); agora é 2:1 (sinal fraco), então cada redução de uso diz muito menos sobre o cliente;
- disparar cupons nesse cenário custaria caro: 44% de toda a base exibiria o "sinal", mas a maioria não cancelaria, gerando desconto desperdiçado em falsos positivos.

## 6) Cenário C (extra) - A + B combinados

E se o concorrente entrar (prior = 0.20) e o ruído também subir (falso positivo = 0.40)?

Cálculo manual:

- P(E) = 0.80·0.20 + 0.40·0.80 = 0.16 + 0.32 = 0.48
- P(H|E) = 0.16 / 0.48 ≈ 0.3333

Saída do programa:

```
>>> Cenário C (extra): A + B combinados (prior 20% e ruído 40%)
--------------------------------------------------
Probabilidade Base (Prior): 20.0%
Chance do cliente reduzir o uso geral (Marginal): 48.0%
NOVA Probabilidade de Churn após a evidência (Posterior): 33.3%
   AÇÃO: Risco Alto! Disparar cupom de retenção imediatamente.
--------------------------------------------------
```

Aqui o prior alto compensa o ruído: o risco volta a ficar acima de 25% e o cupom volta a ser justificado.

## 7) Resumo comparativo

| Cenário        | Prior churn | P(E \| Ativo) | P(E) marginal | Posterior | Ação       |
| --------------- | ----------: | ------------: | ------------: | --------: | ------------ |
| Padrão         |         10% |           20% |           26% |     30.8% | Enviar cupom |
| A (concorrente) |         20% |           20% |           32% |     50.0% | Enviar cupom |
| B (ruído)      |         10% |           40% |           44% |     18.2% | Não enviar  |
| C (A+B)         |         20% |           40% |           48% |     33.3% | Enviar cupom |

## 8) Conclusões

1. A atividade mostrou, na prática, como o Teorema de Bayes combina o conhecimento prévio (prior) com a evidência observada (verossimilhança) para produzir uma probabilidade posterior revisada, transformando um simples sinal comportamental em uma probabilidade acionável para o negócio. Ficou claro que o prior tem um peso enorme no resultado: o mesmo comportamento do cliente elevou o risco para 30.8% num contexto tranquilo, mas para 50.0% quando um concorrente agressivo elevou a taxa base de churn, o que indica que o mesmo comportamento pode indicar risco moderado ou crítico dependendo do contexto do mercado. Por outro lado, o Cenário B demonstrou que a qualidade da evidência importa tanto quanto a sua presença: quando a taxa de falso positivo subiu para 40%, o sinal perdeu poder de discriminação (a razão de verossimilhança caiu de 4:1 para 2:1) e o posterior despencou para 18.2%, tornando a ação automática cara demais, já que descontos seriam disparados em massa para clientes que não iriam cancelar. Em resumo, um preditor bayesiano é barato, interpretável e auditável, e funciona bem como primeira camada de um sistema de retenção; a recomendação prática para a FlixNow é recalibrar o prior periodicamente conforme o cenário competitivo e monitorar continuamente a taxa de falso positivo da evidência, garantindo que a regra dos 25% continue separando bem os clientes de verdadeiro risco daqueles que apenas reduzem o uso pela rotina.
