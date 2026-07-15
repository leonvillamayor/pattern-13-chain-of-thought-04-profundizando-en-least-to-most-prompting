def solve_ltm(problema, subproblemas):
    respuestas = {}
    for i, sp in enumerate(subproblemas, start=1):
        prompt = f"""
        Subproblema {i} de {len(subproblemas)}:
        {sp}

        Respuestas ya calculadas (trátalas como hechos):
        {chr(10).join(f"R{k}: {respuestas[k]}" for k in sorted(respuestas))}

        Devuelve solo el valor de R{i} y, si ayuda,
        una línea de justificación.
        """
        respuestas[i] = llm(prompt)
    return respuestas