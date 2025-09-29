from sympy import Add, Derivative, Poly, S, Symbol

# def replace_dummy_variables(expr, base_vars, sub_var):
#     a = expr.expand().as_terms()[1]
#     tot_vars = []
#     for t in a:
#         if hasattr(t, "variables"):
#             tot_vars += list(t.variables)
#     tot_vars = set(tot_vars)
#     to_remove = [x for x in tot_vars if x not in base_vars]
#     subs = [(t, sub_var) for t in ]


def _generate_dreps(expr, min_order=2):
    # ## replace all derivatives of order larger than min_order
    reps = {}
    i = 0
    for term in expr.atoms(Derivative):
        if len(term.variables) >= min_order:
            reps[term] = Symbol(f"dummy_{i}")
            i += 1
    return reps, {item: key for key, item in reps.items()}


def all_coeffs(expr, *x):
    # https://stackoverflow.com/a/60552819/9530017
    collected = Poly(expr, *x).as_expr()
    i, d = collected.as_independent(*x, as_Add=True)
    rv = dict(i.as_independent(*x, as_Mul=True)[::-1] for i in Add.make_args(d))
    if i:
        assert 1 not in rv
        rv.update({S.One: i})
    return rv


def linearize(
    expr,
    parameters,
    orders,
    par_orders=None,
    group_order=2,
    add_subs=None,
    add_collect=None,
):
    # -----> orders should be generated automatically from len(parameters) and group_order
    reps, reps_inv = _generate_dreps(expr)
    term = expr.subs(reps)
    #
    if par_orders is None:
        par_orders = [group_order + 1] * len(parameters)
    for par, order in zip(parameters, par_orders):
        term = term.series(x=par, n=order).removeO()
    term = term.expand()
    #
    for order in orders:
        term = (term + order).removeO()
    #
    if add_subs is not None:
        term = term.subs(add_subs)
    #
    term = term.expand()
    for par in parameters:
        term = term.collect(par)
    if add_collect is not None:
        for to_col in add_collect:
            term = term.collect(to_col)
    #
    term = term.subs(reps_inv)
    return term
