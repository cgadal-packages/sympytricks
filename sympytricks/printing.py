from IPython.display import display
from sympy import (
    Derivative,
    Function,
    Symbol,
    evaluate,
    init_printing,
    latex,
)

init_printing(use_unicode=True, long_frac_ratio=1)


# %% displaying dunctions


def _replace_name(name, var_list):
    if "_{" not in name:
        new_name = name + "_{" + "".join(var_list) + "}"
    else:
        new_name = new_name = name.replace("}", "," + "".join(var_list) + "}", 1)
    return new_name


def shorten_deriv(expr):
    """
    This function replaces partial derivative notation by index notation, and also removes function arguments.

    Parameters
    ----------
    expr :
        Roughly any kind of Sympy object ?
    """
    # Assuming that symbols and functions with greek letters are defined like this
    # omega = Function('\\omega')(t, x)
    functions = expr.atoms(Function)
    reps = {}

    for fun in functions:
        # Consider the case that some functions won't have the name
        # attribute e.g. Abs of an elementary function
        try:
            reps[fun] = Symbol(fun.name)  # Otherwise functions with greek symbols aren't replaced
        except AttributeError:
            continue

    dreps = [
        (
            deriv,
            Symbol(_replace_name(deriv.expr.subs(reps).name, [par.name for par in deriv.variables])),
        )
        for deriv in expr.atoms(Derivative)
    ]

    # Ensure that higher order derivatives are replaced first, then lower ones.
    # Otherwise you get d/dr w_r instead of w_rr
    dreps.sort(key=lambda x: len(x[0].variables), reverse=True)
    with evaluate(False):
        output = expr.subs(dreps).subs(reps)
        return output


def show(input, latex_exp=False):
    if type(input) is dict:
        output = {key: shorten_deriv(val) for key, val in input.items()}
    else:
        output = shorten_deriv(input)
    if latex_exp:
        display(latex(output))
    else:
        display(output)
