from ast import arg
from typing import Callable, Any
from protocols.conversors import Conversor

conversor_creation_funcs: dict[str, Callable[..., Conversor]] = {}

def register(conversor_name: str, creator_func: Callable[..., Conversor]):
    """Register a new kind of conversor"""
    conversor_creation_funcs[conversor_name]= creator_func
    
def unregister(conversor_name: str):
    """Unregister a specific conversor.
    Args:
        conversor_name (str): name of the conversor, should match with the name at the settings file.
    """
    conversor_creation_funcs.pop(conversor_name, None)
    
def create(arguments: dict[str, Any]) -> Conversor:
    """Create a conversor given a dictionary of arguments."""
    
    args_copy = arguments.copy()
    conversor_name = args_copy.pop("name")
    try:
        creation_func = conversor_creation_funcs[conversor_name]
        return creation_func(**args_copy)
    except KeyError:
        raise ValueError(f"Unknown conversor name{conversor_name!r}") from None
        #None for avoiding context error of pylint
    