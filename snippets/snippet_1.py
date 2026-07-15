# Fase 1: descomposición
prompt_decompose = (
    f"Descompón este problema en subproblemas ordenados de menor "
    f"a mayor dependencia, de modo que cada uno use solo "
    f"resultados previos:\n{enunciado}"
)

# Fase 2: resolución del paso i, con respuestas previas inyectadas
prompt_step_i = (
    f"Subproblema {i} de {n}:\n{subproblema_i}\n"
    f"Resultados previos verificados:\n"
    + "\n".join(f"- {k} → {a_k}" for k in range(1, i))
)