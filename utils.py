from typing import LiteralString
import string

def kg_to_lbs(kg: float) -> float:
    return round(kg * 2.20462, 2)

def lbs_to_kg(lbs: float) -> float:
    return round(lbs / 2.20462, 2)

def cm_to_inches(cm: float) -> float:
    return round(cm / 2.54, 2)

def inches_to_cm(inches: float) -> float:
    return round(inches * 2.54, 2)

def check_password(password: str) -> bool:
    if len(password) < 8:
        return False

    capital_letters: LiteralString = string.ascii_uppercase
    special_symbols: LiteralString = string.ascii_letters
    numbers: LiteralString = string.digits

    conditions: dict[str, bool] = {"capital": False, "special": False, "numbers": False}


    for i in password:
        if i in capital_letters:
            conditions["capital"] = True
        elif i in special_symbols:
            conditions["special"] = True
        elif i in numbers:
            conditions["numbers"] = True

    condition_counter: int = 0
    for _, value in conditions.items():
        if value:
            condition_counter += 1

    if condition_counter == 3:
        return True
    return False
