class CategoryError(Exception):
    pass


class InvalidCategoryName(CategoryError):
    pass


class CategoryAlreadyExists(CategoryError):
    pass


class CategoryNotFound(CategoryError):
    pass
