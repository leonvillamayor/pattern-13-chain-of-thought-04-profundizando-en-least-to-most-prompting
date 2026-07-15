def solve(problem, model, k=1, use_ltm=False, use_tot=False):
    # 1) Prueba con razonador nativo
    native_answer = reasoning_model(problem, thinking_budget=8000)
    if native_answer.confidence > 0.85 and is_consistent_across_seeds(problem, n=3):
        return native_answer  # columna 4 gana

    # 2) ¿Modelo local o pequeño? → LtM externo
    if use_ltm and model.is_small():
        return least_to_most(problem, model, threshold=0.8)

    # 3) ¿Problema no-secuencial? → ToT con beam K=3-5
    if use_tot:
        return tree_of_thoughts(problem, model, beam_k=3, diversity=0.85)

    # 4) Fallback honesto
    return native_answer