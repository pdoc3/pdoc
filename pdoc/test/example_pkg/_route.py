from functools import update_wrapper


class _Route:
    def __init__(self, func):
        update_wrapper(self, func)

    def __get__(self, instance, owner):
        if owner is _Spec:
            raise NotImplementedError("only installed routes")
        bound = self.__wrapped__.__get__(instance, owner)
        return lambda *a: bound(*a)


class _Spec:
    @_Route
    def compute(self):
        return 1


class Public:
    compute = vars(_Spec)["compute"]
