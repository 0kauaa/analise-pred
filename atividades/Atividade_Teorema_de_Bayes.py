def preditor_churn_bayes(prior_churn, likelihood_menor_uso_churn, likelihood_menor_uso_ativo):
    """
    Calcula a probabilidade posterior de Churn usando o Teorema de Bayes.

    H = cliente vai cancelar (Churn)
    E = cliente reduziu o uso do app em 50% nos últimos 15 dias

    Teorema de Bayes:
        P(H|E) = P(E|H) * P(H) / P(E)
        P(E)   = P(E|H)*P(H) + P(E|~H)*P(~H)
    """
    # 1. Probabilidade complementar (clientes que não cancelam)
    prior_ativo = 1.0 - prior_churn

    # 2. Probabilidade Marginal / Total da Evidência P(E)
    prob_marginal_evidencia = (likelihood_menor_uso_churn * prior_churn) + \
                              (likelihood_menor_uso_ativo * prior_ativo)

    # 3. Fórmula de Bayes para a probabilidade posterior P(H|E)
    posterior_churn = (likelihood_menor_uso_churn * prior_churn) / prob_marginal_evidencia

    # Resultados analíticos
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


if __name__ == "__main__":
    print(">>> Cenário Padrão (histórico da FlixNow)")
    preditor_churn_bayes(prior_churn=0.10,
                         likelihood_menor_uso_churn=0.80,
                         likelihood_menor_uso_ativo=0.20)

    print("\n>>> Cenário A: concorrente agressivo eleva o prior para 20%")
    preditor_churn_bayes(prior_churn=0.20,
                         likelihood_menor_uso_churn=0.80,
                         likelihood_menor_uso_ativo=0.20)

    print("\n>>> Cenário B: ruído nos dados, falso sinal sobe para 40%")
    preditor_churn_bayes(prior_churn=0.10,
                         likelihood_menor_uso_churn=0.80,
                         likelihood_menor_uso_ativo=0.40)

    print("\n>>> Cenário C (extra): A + B combinados (prior 20% e ruído 40%)")
    preditor_churn_bayes(prior_churn=0.20,
                         likelihood_menor_uso_churn=0.80,
                         likelihood_menor_uso_ativo=0.40)
