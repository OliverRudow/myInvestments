"""myPerformanceAssessment.py."""

__title__: str = "myPerformanceAssessment"
__version__: str = "0.2.0"
__author__: str = "Oliver Rudow"
__email__: str = "oliver.rudow@googlemail.com"
__copyright__: str = "Copyright 2026, Brain Center Höfen"

import dataclasses
from typing import Optional
from datetime import date
from mytuple import myTuple
from mysharesdefinition import myRankingWatchListDefinitions, myOrderVectorDefinition
from mydatabase import mySQLDataBase
from myfilebase import myFileBase
from myauxiliary import myAuxiliary


STR_WORKING_DIRECTORY: str = '/Users/oliverrudow/PycharmProjects/Data'

def built_dict_from_two_lists(list_key: list, list_value: list) -> dict:
    """Bildet ein Dictionary aus gleich langen Schlüssel- und Wertelisten."""

    if list_key.__len__() == list_value.__len__():

        return dict(zip(list_key, list_value))

    else:

        return {}

@dataclasses.dataclass(init=False)
class MyPerformanceAssessment(mySQLDataBase.MySQLDataBase):
    """Berechnet Performance- und Score-Veränderungen für eine Aktie."""

    # Konstanten und Feldkonfiguration
    _index_tuple = myTuple.MyTuple

    _str_working_directory: str = dataclasses.field(init=False, default_factory=str)

    # Dateiverwaltung
    _my_file: myFileBase.MyFileBase = dataclasses.field(repr=False, default_factory=type(myFileBase.MyFileBase))

    # Indizes der Ranking-Spalten
    _int_ranking_watch_list_analyst_score_column_index: int = dataclasses.field(repr=False, default=0)
    _int_ranking_watch_list_derivate_score_column_index: int = dataclasses.field(repr=False, default=0)
    _int_ranking_watch_list_fundamentals_score_column_index: int = dataclasses.field(repr=False, default=0)
    _int_ranking_watch_list_performance_score_column_index: int = dataclasses.field(repr=False, default=0)
    _int_ranking_watch_list_overall_score_column_index: int = dataclasses.field(repr=False, default=0)
    _int_ranking_watch_list_shift_column_index: int = dataclasses.field(repr=False, default=0)

    _list_ranking_list_column_names: list = dataclasses.field(init=False, default_factory=list)

    # Indizes der Ordervektor-Segmente
    _int_order_vector_header_segment_index: int = dataclasses.field(repr=False, default=0)
    _int_order_vector_ranking_segment_index: int = dataclasses.field(repr=False, default=0)
    _int_order_vector_analyst_segment_index: int = dataclasses.field(repr=False, default=0)
    _int_order_vector_derivate_segment_index: int = dataclasses.field(repr=False, default=0)
    _int_order_vector_fundamentals_segment_index: int = dataclasses.field(repr=False, default=0)
    _int_order_vector_performance_segment_index: int = dataclasses.field(repr=False, default=0)

    _list_order_vector_segment_names: list = dataclasses.field(init=False, default_factory=list)

    # Eingabevektoren
    _list_performance_vector: list = dataclasses.field(init=False, default_factory=list)

    _list_order_vectors: list = dataclasses.field(init=False, default_factory=list)

    # Berechnungsergebnisse
    _list_working_days_from_order_list: list = dataclasses.field(init=False, default_factory=list)

    _list_performance_change_from_order_list: list = dataclasses.field(init=False, default_factory=list)

    _list_overall_score_change_from_order_list: list = dataclasses.field(init=False, default_factory=list)

    _list_analyst_score_change_from_order_list: list = dataclasses.field(init=False, default_factory=list)

    _list_derivate_score_change_from_order_list: list = dataclasses.field(init=False, default_factory=list)

    _list_fundamentals_score_change_from_order_list: list = dataclasses.field(init=False, default_factory=list)

    _list_performance_score_change_from_order_list: list = dataclasses.field(init=False, default_factory=list)

    # Initialisierung und Zuordnung der Vektorsegmente
    def __init__(self, str_working_directory: Optional[str] = None) -> None:
        """Initialisiert die Konfiguration für Ranking- und Ordervektoren."""
        super().__init__()

        # Tupeldefinition initialisieren
        self._index_tuple = myTuple.MyTuple

        # Dateiverwaltung initialisieren
        self._my_file = myFileBase.MyFileBase()

        # Arbeitsverzeichnis festlegen
        if str_working_directory is not None:

            self._my_file.set_directory(str_working_directory)

        else:

            self._my_file.set_directory(STR_WORKING_DIRECTORY)

        self._str_working_directory = self._my_file.get_directory_name

        self._list_ranking_list_column_names = myRankingWatchListDefinitions.LIST_RANKING_WATCH_LIST_COLUMN_NAMES

        self._init_ranking_column_numbers()

        self._list_order_vector_segment_names = myOrderVectorDefinition.LIST_ORDER_VECTOR_COLUMN_NAMES

        self._init_order_vector_segment_indices()

        self._list_order_ids = []

        self._list_performance_vector = []

        self._list_order_vectors = []

        self._list_working_days_from_order_list = []

        self._list_performance_change_from_order_list = []

        self._list_overall_score_change_from_order_list = []

        self._list_analyst_score_change_from_order_list = []

        self._list_derivate_score_change_from_order_list = []

        self._list_fundamentals_score_change_from_order_list = []

        self._list_performance_score_change_from_order_list = []

    def _init_ranking_column_numbers(self) -> None:
        """Ermittelt die Indizes der relevanten Ranking-Spalten."""

        self._int_ranking_watch_list_analyst_score_column_index = self._list_ranking_list_column_names.index(
            myRankingWatchListDefinitions.TUPLE_RANKING_WATCH_LIST_ANALYST_SCORE[self._index_tuple.DATA_CONTENT][0])

        self._int_ranking_watch_list_derivate_score_column_index = self._list_ranking_list_column_names.index(
            myRankingWatchListDefinitions.TUPLE_RANKING_WATCH_LIST_DERIVATE_SCORE[self._index_tuple.DATA_CONTENT][0])

        self._int_ranking_watch_list_fundamentals_score_column_index = self._list_ranking_list_column_names.index(
            myRankingWatchListDefinitions.TUPLE_RANKING_WATCH_LIST_FUNDAMENTALS_SCORE[self._index_tuple.DATA_CONTENT][0])

        self._int_ranking_watch_list_performance_score_column_index = self._list_ranking_list_column_names.index(
            myRankingWatchListDefinitions.TUPLE_RANKING_WATCH_LIST_PERFORMANCE_SCORE[self._index_tuple.DATA_CONTENT][0])

        self._int_ranking_watch_list_overall_score_column_index = self._list_ranking_list_column_names.index(
            myRankingWatchListDefinitions.TUPLE_RANKING_WATCH_LIST_OVERALL_SCORE[self._index_tuple.DATA_CONTENT][0])

        self._int_ranking_watch_list_shift_column_index = self._list_ranking_list_column_names.index(
            myRankingWatchListDefinitions.TUPLE_RANKING_WATCH_LIST_SHIFT[self._index_tuple.DATA_CONTENT][0])

    def _init_order_vector_segment_indices(self) -> None:
        """Ermittelt die Indizes der Abschnitte in einem Ordervektor."""

        self._int_order_vector_header_segment_index = self._list_order_vector_segment_names.index(
            myOrderVectorDefinition.TUPLE_ORDER_VECTOR_HEADER[self._index_tuple.DATA_CONTENT][0])

        self._int_order_vector_ranking_segment_index = self._list_order_vector_segment_names.index(
            myOrderVectorDefinition.TUPLE_ORDER_VECTOR_RANKING[self._index_tuple.DATA_CONTENT][0])

        self._int_order_vector_analyst_segment_index = self._list_order_vector_segment_names.index(
            myOrderVectorDefinition.TUPLE_ORDER_VECTOR_ANALYST[self._index_tuple.DATA_CONTENT][0])

        self._int_order_vector_derivate_segment_index = self._list_order_vector_segment_names.index(
            myOrderVectorDefinition.TUPLE_ORDER_VECTOR_DERIVATE[self._index_tuple.DATA_CONTENT][0])

        self._int_order_vector_fundamentals_segment_index = self._list_order_vector_segment_names.index(
            myOrderVectorDefinition.TUPLE_ORDER_VECTOR_FUNDAMENTALS[self._index_tuple.DATA_CONTENT][0])

        self._int_order_vector_performance_segment_index = self._list_order_vector_segment_names.index(
            myOrderVectorDefinition.TUPLE_ORDER_VECTOR_PERFORMANCE[self._index_tuple.DATA_CONTENT][0])

    # Eingabedaten und Zustand
    def reset_lists(self) -> None:
        """Setzt Eingabevektoren und berechnete Ergebnislisten zurück."""

        self._list_order_ids = []

        self._list_performance_vector = []

        self._list_order_vectors = []

        self._list_working_days_from_order_list = []

        self._list_performance_change_from_order_list = []

        self._list_overall_score_change_from_order_list = []

        self._list_analyst_score_change_from_order_list = []

        self._list_derivate_score_change_from_order_list = []

        self._list_fundamentals_score_change_from_order_list = []

        self._list_performance_score_change_from_order_list = []

    def set_performance_vector(self, list_performance_vector: list) -> None:
        """Setzt den aktuellen Performancevektor als Berechnungsgrundlage."""

        self._list_performance_vector = list_performance_vector

    def set_list_order_vectors(self, list_order_vectors: list) -> None:
        """Setzt die historischen Ordervektoren für die Auswertung."""

        self._list_order_vectors = list_order_vectors

    # Performance-Kennzahlen
    def calc_order_vectors_working_days(self):
        """Berechnet die Anzahl der Geschäftstage seit jedem Orderdatum."""

        if self._list_performance_vector.__len__() > 0:

            end_date = self._list_performance_vector[0][0]

        else:

            end_date = str(date.today())

        if  self._list_order_vectors.__len__() > 0:

            start_date = []

            id_ov_segment  = self._int_order_vector_header_segment_index

            for element in self._list_order_vectors:

                start_date.append(element[id_ov_segment][1])

            self._list_working_days_from_order_list = []

            for element in start_date:

                self._list_working_days_from_order_list.append(myAuxiliary.calc_business_days(element, end_date))

    def calc_total_performance_of_share(self) -> dict:
        """Summiert Ausgaben und Positionen und berechnet die Gesamtperformance."""

        _spending: float = 0
        _position: float = 0
        _performance: float = 0

        result = {}

        id_ov_segment = self._int_order_vector_header_segment_index

        if self._list_order_vectors.__len__() > 0:

            for element in self._list_order_vectors:

                _spending += element[id_ov_segment][8]

                _position += element[id_ov_segment][9]

            if _spending > 0:

                _spending = round(_spending, 2)

                _position = round(_position, 2)

                _performance = round((_position - _spending) / _spending * 100, 2)

                result.update({"spending": _spending, "position": _position, "performance": _performance})

        return result

    def calc_order_vectors_total_performance(self):
        """Übernimmt die Performancewerte aus den historischen Ordervektoren."""

        if self._list_order_vectors.__len__() > 0:

            self._list_performance_change_from_order_list = []

            id_ov_segment = self._int_order_vector_header_segment_index

            for element in self._list_order_vectors:

                self._list_performance_change_from_order_list.append(element[id_ov_segment][10])

    # Score-Veränderungen je Ordervektor
    def calc_order_vectors_overall_score_change(self):
        """Berechnet die Veränderung des Gesamtscores je historischem Ordervektor."""
        # Aktuellen Score als Vergleichsbasis ermitteln
        today_overall_score = 0

        id_ov_ranking = self._int_order_vector_ranking_segment_index

        # Aktuellen Score aus dem Performancevektor übernehmen
        if len(self._list_performance_vector) > 1:

            today_overall_score = self._list_performance_vector[id_ov_ranking][
                self._int_ranking_watch_list_overall_score_column_index
            ]

        # Index der zu vergleichenden Spalte
        idx = self._int_ranking_watch_list_overall_score_column_index
        results = []

        # Vergleichswerte nur bei vorhandenen Ordervektoren berechnen
        if self._list_order_vectors:

            for element in self._list_order_vectors:

                overall_score = element[id_ov_ranking][idx]

                if overall_score is None:

                    score_change = ''

                elif overall_score == 0:

                    score_change = 0

                else:

                    score_change = round(((today_overall_score - overall_score) / overall_score * 100), 2)

                results.append(score_change)

        self._list_overall_score_change_from_order_list = results

    def calc_order_vectors_analyst_change(self):
        """Berechnet die Veränderung des Analystenscores je Ordervektor."""
        # Aktuellen Score als Vergleichsbasis ermitteln
        today_analyst_score = 0

        id_ov_ranking = self._int_order_vector_ranking_segment_index

        # Aktuellen Score aus dem Performancevektor übernehmen
        if len(self._list_performance_vector) > 1:

            today_analyst_score = self._list_performance_vector[id_ov_ranking][
                self._int_ranking_watch_list_analyst_score_column_index
            ]

        # Ohne aktuellen Score ist kein Vergleich möglich
        if today_analyst_score is None:

            self._list_analyst_score_change_from_order_list = []

            return

        # Index der zu vergleichenden Spalte
        idx = self._int_ranking_watch_list_analyst_score_column_index

        results = []

        # Vergleichswerte nur bei vorhandenen Ordervektoren berechnen
        if self._list_order_vectors:

            for element in self._list_order_vectors:

                analyst_score = element[id_ov_ranking][idx]

                if analyst_score is None:

                    score_change = ''

                elif analyst_score == 0:

                    score_change = 0

                else:

                    score_change = round(((today_analyst_score - analyst_score) / analyst_score * 100), 2)

                results.append(score_change)

        self._list_analyst_score_change_from_order_list = results

    def calc_order_vectors_derivate_change(self):
        """Berechnet die Veränderung des Derivate-Scores je Ordervektor."""
        # Aktuellen Score als Vergleichsbasis ermitteln
        today_derivate_score = 0

        id_ov_ranking = self._int_order_vector_ranking_segment_index

        # Aktuellen Score aus dem Performancevektor übernehmen
        if len(self._list_performance_vector) > 1:

            today_derivate_score = self._list_performance_vector[id_ov_ranking][self._int_ranking_watch_list_derivate_score_column_index]

        # Ohne aktuellen Score ist kein Vergleich möglich
        if today_derivate_score is None:

            self._list_derivate_score_change_from_order_list = []

            return

        # Index der zu vergleichenden Spalte
        idx = self._int_ranking_watch_list_derivate_score_column_index

        results = []

        for element in self._list_order_vectors:

            derivate_score = element[id_ov_ranking][idx]

            if derivate_score is None:

                score_change = ''

            elif derivate_score == 0:

                score_change = 0

            else:

                score_change = round(((today_derivate_score - derivate_score) / derivate_score * 100), 2)

            results.append(score_change)

        self._list_derivate_score_change_from_order_list = results

    def calc_order_vectors_fundamentals_change(self):
        """Berechnet die Veränderung des Fundamentals-Scores je Ordervektor."""

        today_fundamentals_score = 0

        id_ov_ranking = self._int_order_vector_ranking_segment_index

        # Aktuellen Score aus dem Performancevektor übernehmen
        if len(self._list_performance_vector) > 1:
            today_fundamentals_score = self._list_performance_vector[id_ov_ranking][
                self._int_ranking_watch_list_fundamentals_score_column_index
            ]

        # Ohne aktuellen Score ist kein Vergleich möglich
        if today_fundamentals_score is None:

            self._list_fundamentals_score_change_from_order_list = []

            return

        # Index der zu vergleichenden Spalte
        idx = self._int_ranking_watch_list_fundamentals_score_column_index

        results = []

        for element in self._list_order_vectors:

            fundamentals_score = element[id_ov_ranking][idx]

            if fundamentals_score is None:

                score_change = ''

            elif fundamentals_score == 0:

                score_change = 0

            else:

                score_change = round(((today_fundamentals_score - fundamentals_score) / fundamentals_score * 100), 2)

            results.append(score_change)

        self._list_fundamentals_score_change_from_order_list = results

    def calc_order_vectors_performance_change(self):
        """Berechnet die Veränderung des Performance-Scores je Ordervektor."""

        today_performance_score = 0

        id_ov_ranking = self._int_order_vector_ranking_segment_index

        if len(self._list_performance_vector) > 1:
            today_performance_score = self._list_performance_vector[id_ov_ranking][
                self._int_ranking_watch_list_performance_score_column_index
            ]

        if today_performance_score is None:

            self._list_performance_score_change_from_order_list = []

            return

        # Index der zu vergleichenden Spalte
        idx = self._int_ranking_watch_list_performance_score_column_index

        results = []

        for element in self._list_order_vectors:

            performance_score = element[id_ov_ranking][idx]

            if performance_score is None:

                score_change = ''

            elif performance_score == 0:

                score_change = 0

            else:

                score_change = round(((today_performance_score - performance_score) / performance_score * 100), 2)

            results.append(score_change)

        self._list_performance_score_change_from_order_list = results


if __name__ == "__main__":

    my_performance_assessment = MyPerformanceAssessment()
