"""myDecisionEngine.py."""

__title__: str = "myDecisionEngine"
__version__: str = "0.2.0"
__author__: str = "Oliver Rudow"
__email__: str = "oliver.rudow@googlemail.com"
__copyright__: str = "Copyright 2026, Brain Center Höfen"

import dataclasses
import json
import operator
from typing import Optional
from jsonschema import ValidationError, validate
from myfilebase import myFileBase


STR_WORKING_DIRECTORY: str = '/Users/oliverrudow/PycharmProjects/Data'
STR_JSON_FILE_NAME: str = 'rules.json'

# Vorgesehene Felder und Datentypen der Entscheidungsregeln.
SCHEMA = {
    "type": "array",
    "items": {
        "type": "object",
        "properties": {
            "id": {"type": "integer"},
            "name": {"type": "string"},
            "condition": {"type": "string"},
            "operator": {"type": "string"},
            "param_1": {"type": "number"},
            "param_2": {"type": ["integer", "string"]},
            "action": {"type": "string"},
            "text": {"type": "string"}
        }
    }
}


@dataclasses.dataclass(init=False)
class MyDecisionEngine():
    """Lädt Entscheidungsregeln und wertet sie gegen Marktdaten aus."""

    _str_working_directory: str = dataclasses.field(init=False, default_factory=str)

    _str_json_file_name: str = dataclasses.field(init=False, default_factory=str)

    # Dateizugriff
    _my_file: myFileBase.MyFileBase = dataclasses.field(repr=False, default_factory=type(myFileBase.MyFileBase))

    _json_rules: list | dict = dataclasses.field(repr=False, default_factory=dict)

    _operators: dict = dataclasses.field(repr=False, default_factory=dict)

    p1: float = dataclasses.field(init=False, default=0.0)

    p2: int | str = dataclasses.field(init=False, default=0)

    def __init__(self, str_working_directory: Optional[str] = None, str_json_file_name: Optional[str] = None) -> None:
        """Initialisiert Dateipfade, Regelwerk und unterstützte Vergleichsoperatoren."""

        self.p1 = 0.0
        self.p2 = 0

        # Dateizugriff ohne zusätzliche Konfiguration initialisieren
        self._my_file = myFileBase.MyFileBase()

        if str_working_directory is not None:

            self._my_file.set_directory(str_working_directory)

        else:

            self._my_file.set_directory(STR_WORKING_DIRECTORY)

        self._str_working_directory = self._my_file.get_directory_name

        if str_json_file_name is not None:

            self._my_file.set_file_name(str_json_file_name)

        else:

            self._my_file.set_file_name(STR_JSON_FILE_NAME)

        self._str_json_file_name = self._my_file.get_entire_file_name

        self._load_rules()

        self._operators = {

            ">=": operator.ge,

            "<=": operator.le,

            ">": operator.gt,

            "<": operator.lt,

            "==": operator.eq
        }

    # Regeln laden und validieren
    def _load_rules(self) -> None:
        """Lädt und validiert die Entscheidungsregeln aus der JSON-Datei."""
        try:

            with open(self._str_json_file_name, 'r', encoding='utf-8') as f:

                self._json_rules = json.load(f)

                validate(instance=self._json_rules, schema=SCHEMA)

        except  json.JSONDecodeError as e:

            print(f"---- Syntaxfehler in {self._str_json_file_name}: {e.msg} (Zeile {e.lineno}, Spalte {e.colno})")

        except FileNotFoundError:

            print(f"----Fehler: Datei {self._str_json_file_name} nicht gefunden.")

        except ValidationError as e:

            print(f"---- Schema-Fehler: {e.message}")

            return

    # Regeln gegen aktuelle Marktdaten auswerten
    def evaluate(self, market_data) -> list[dict]:
        """Gibt die Aktionen der Regeln zurück, deren Bedingungen erfüllt sind.

        `market_data` ordnet einer Bedingung Messwerte nach Zeitraum zu.
        """
        triggered_actions = []

        for rule in self._json_rules:

            self.p1 = rule["param_1"]

            self.p2 = rule["param_2"]

            cond_type = rule["condition"]

            op_str = rule["operator"]

            # Prüfen, ob der passende Operator existiert
            if op_str not in self._operators:

                continue

            op_func = self._operators[op_str]

            condition_data = market_data.get(cond_type, {})

            if self.p2 == "Infinity":
                actual_values = condition_data.values()
            else:
                actual_values = (condition_data.get(self.p2),)

            for actual_value in actual_values:
                if actual_value is not None and op_func(actual_value, self.p1):
                    triggered_actions.append({
                        "id": rule["id"],
                        "name": rule["name"],
                        "action": rule["action"],
                        "message": rule["text"],
                        "actual_value": actual_value
                    })
                    break

        return triggered_actions

if __name__ == "__main__":

    my_decision_engine = MyDecisionEngine()
    my_market_data  = {'win_percentage': {1: 9, 5: 12}}
    print(my_decision_engine.evaluate(my_market_data))
