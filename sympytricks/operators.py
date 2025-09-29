from sympy import Matrix, diff


def dimless_diff(expr, coord, dim_factor):
    return (1 / dim_factor) * diff(expr, coord)


def divergence(vector, dimensions, dim_factor=None):
    if dim_factor is None:
        return sum([component.diff(dim) for component, dim in zip(vector, dimensions)]).simplify()
    else:
        return sum(
            [dimless_diff(component, dim, dim_factor[dim]) for component, dim in zip(vector, dimensions)]
        ).simplify()


def gradient(vector, dimensions, dim_factor=None):
    if dim_factor is None:
        return Matrix([[component.diff(dim) for component in vector] for dim in dimensions])
    else:
        return Matrix([[dimless_diff(component, dim, dim_factor[dim]) for component in vector] for dim in dimensions])


def u_grad(element, u_vec, dimensions, dim_factor=None):
    if dim_factor is None:
        mod_element = sum([u_c * element.diff(dim) for u_c, dim in zip(u_vec, dimensions)])
    else:
        mod_element = sum([u_c * dimless_diff(element, dim, dim_factor[dim]) for u_c, dim in zip(u_vec, dimensions)])
    return mod_element.simplify()
