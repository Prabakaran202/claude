# Basic type hints
name: str = "Kumar"
age: int = 25
price: float = 99.5
is_active: bool = True

# Function with type hints
def greet(name: str, age: int) -> str:
    return f"Hello {name}, you are {age} years old"

print(greet("Kumar", 25))

# List, Dict type hints
from typing import List, Dict, Optional

def get_names(names: List[str]) -> List[str]:
    return names

def get_user(user: Dict[str, str]) -> Dict:
    return user

# Optional — value இருக்கலாம், இல்லாம போகலாம்
def find_user(name: str, city: Optional[str] = None) -> str:
    if city:
        return f"{name} from {city}"
    return f"{name} - city unknown"



print(5000*50/100)