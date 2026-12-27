"""DotDict: a dict whose keys can also be used as attributes (_.foo for _["foo"])"""


class MissingKeyError(KeyError, AttributeError):
    """
    Raised for _.foo when there is no "foo" key. It is a KeyError, as with
    _["foo"], and also an AttributeError, so getattr(_, "foo", None),
    hasattr(), copy and pickle work as they do for any object.
    """
    def __str__(self):
        return f'{self.args[0]!r} is not a key. Use .get({self.args[0]!r}) to get None for a missing key'


class DotDict(dict):
    """
    A dict that also allows dot notation: _.foo reads, sets, or deletes
    _["foo"]. The data is stored in the dict itself, so a DotDict works
    anywhere a dict does, e.g. json.dumps(_).

    Keys that are names of dict attributes (items, keys, get, ...) or are not
    valid Python names must use bracket notation: _.items is the dict method.
    """
    __slots__ = ()

    def __getattr__(self, key):
        # only called when there is no attribute (e.g. method) with this name
        if key.startswith('__') and key.endswith('__'):
            raise AttributeError(key)
        try:
            return self[key]
        except KeyError:
            raise MissingKeyError(key) from None

    def __setattr__(self, key, value):
        if hasattr(DotDict, key):
            raise AttributeError(f'"{key}" is a dict method name. Use bracket notation: _["{key}"] = ...')
        self[key] = value

    def __delattr__(self, key):
        if hasattr(DotDict, key):
            raise AttributeError(f'"{key}" is a dict method name. Use bracket notation: del _["{key}"]')
        try:
            del self[key]
        except KeyError:
            raise MissingKeyError(key) from None

    def copy(self):
        return self.__class__(self)

    def toDict(self):
        """A copy as plain dicts and lists, kept from the DotMap jello used before 2.1.0"""
        return _to_plain_dict(self)


def _to_plain_dict(value):
    if isinstance(value, dict):
        return {k: _to_plain_dict(v) for k, v in value.items()}
    if isinstance(value, list):
        return [_to_plain_dict(v) for v in value]
    return value


def to_dotdict(value):
    """
    Return a copy of JSON data with every dict, at any depth (also in nested
    lists), as a DotDict. Lists are copied, so the original data is not changed.
    """
    if isinstance(value, dict):
        result = DotDict(value)
        for k, v in result.items():
            if isinstance(v, (dict, list)):
                result[k] = to_dotdict(v)
        return result

    if isinstance(value, list):
        return [to_dotdict(v) if isinstance(v, (dict, list)) else v for v in value]

    return value
