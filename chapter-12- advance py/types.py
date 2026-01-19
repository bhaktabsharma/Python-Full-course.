from typing import List, Tuple, Dict, Union

numbers : list[int] = [3, 2, 1, 44, 12]  ###list

person : tuple[str, int] = ("Bhakta", 564) ###tupple

form : dict[str, int] = {"name" : "Bhakta", "age" : 21} ####dict

match : Union[int, str] = "ID3456"

age: int = 5 #

def greeting(name: str) -> str:
    return f"Hello {name}"

print(greeting("Bhakta"))