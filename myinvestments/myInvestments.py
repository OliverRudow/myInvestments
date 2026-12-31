"""myInvestments.py."""

from __future__ import annotations

__title__: str = "myInvestments"
__version__: str = "0.2.0"
__author__: str = "Oliver Rudow"
__email__: str = "oliver.rudow@googlemail.com"
__copyright__: str = "Copyright 2026, Brain Center Höfen"

import dataclasses
import logging
from typing import TYPE_CHECKING, Optional
from mytuple import myTuple
from mydatabase import mySQLDataBase
from myfilebase import myFileBase
from myinvestments import (myTableSQLInvestmentsList, myInvestmentsDefinition,
                           myPerformanceAssessment, myDecisionEngine, myTableSQLSalesList)
from myexchangerate import myExchange
from mystaticwatchlist import myStaticWatchList
from myperformancewatchlist import myPerformanceWatchList
from mytimeseries import myScoresTimeSeries

if TYPE_CHECKING:
    from myorders import myOrders


def _make_orders(*args, **kwargs) -> myOrders.MyOrders:
    """Erzeugt eine Orders-Instanz mit verzögertem Import des Orders-Pakets."""
    from myorders import myOrders
    return myOrders.MyOrders(*args, **kwargs)


STR_WORKING_DIRECTORY: str = '/Users/oliverrudow/PycharmProjects/Data'

STR_CURRENT_DATA_BASE_FILE_NAME: str = 'shares_data_base.db'

STR_TIME_SERIES_DATA_BASE_FILE_NAME: str = 'time_series_data_base.db'

STR_TARGET_DIRECTORY_FOR_SAFETY_COPY: str = '/Users/oliverrudow/Library/Mobile Documents/com~apple~CloudDocs/PycharmProjects/Data'


@dataclasses.dataclass(init=False)
class MyInvestments(mySQLDataBase.MySQLDataBase):
    """Hauptklasse zur Verwaltung und Bewertung von Aktieninvestments.

    Koordiniert Datenbankschnittstellen, Orders, Exchange-Raten,
    Decision-Engine und Performance-Assessment.
    """

    logger = logging.getLogger(__name__)

    # Default-Wert für Erträge bei der Gesamtbewertung
    EARNINGS_DEFAULT: float = 0.0

    # Konstanten und Feldkonfiguration
    _index_tuple = myTuple.MyTuple

    _str_working_directory: str = dataclasses.field(init=False, default_factory=str)

    _str_data_base_file_name: str = dataclasses.field(init=False, default_factory=str)

    _str_investments_data_base_file_name: str = dataclasses.field(init=False, default_factory=str)

    _str_target_directory_for_safety_copy: str = dataclasses.field(init=False, default_factory=str)

    # Dateiverwaltung
    _my_file: myFileBase.MyFileBase = dataclasses.field(repr=False, default_factory=myFileBase.MyFileBase)

    # Datenbanktabellen und abhängige Komponenten
    _my_static_list: myStaticWatchList.MyStaticWatchList = (
        dataclasses.field(repr=False, default_factory=myStaticWatchList.MyStaticWatchList))

    _my_table_sql_investments_list: myTableSQLInvestmentsList.MyTableSQLInvestmentsList = (
        dataclasses.field(repr=False, default_factory=myTableSQLInvestmentsList.MyTableSQLInvestmentsList))

    _my_table_sql_sales_list: myTableSQLSalesList.MyTableSQLSalesList = (
        dataclasses.field(repr=False, default_factory=myTableSQLSalesList.MyTableSQLSalesList))

    # Performance-Watchlist
    _my_performance_watch_list: myPerformanceWatchList.MyPerformanceWatchList = dataclasses.field(repr=False,
                                                default_factory=myPerformanceWatchList.MyPerformanceWatchList)

    # Score-Zeitreihen
    _my_scores_time_series: myScoresTimeSeries.MyScoresTimeSeries = dataclasses.field(repr=False,
                                                default_factory=myScoresTimeSeries.MyScoresTimeSeries)

    # Spaltennamen und ISINs
    _str_investments_date_column_name: str = dataclasses.field(repr=False, default='')
    _str_investments_spending_column_name: str = dataclasses.field(repr=False, default='')
    _str_investments_position_column_name: str = dataclasses.field(repr=False, default='')
    _str_investments_earnings_column_name: str = dataclasses.field(repr=False, default='')
    _str_investments_performance_column_name: str = dataclasses.field(repr=False, default='')

    _list_column_names: list[str] = dataclasses.field(repr=False, default_factory=list)

    _list_distinct_isin_list: list[str] = dataclasses.field(repr=False, default_factory=list)

    _my_orders: myOrders.MyOrders = dataclasses.field(repr=False, default_factory=_make_orders)

    _my_exchange: myExchange.MyExchange = dataclasses.field(repr=False, default_factory=myExchange.MyExchange)

    _my_decision_engine: myDecisionEngine.MyDecisionEngine = dataclasses.field(repr=False, default_factory=myDecisionEngine.MyDecisionEngine)

    _my_performance_assessment: myPerformanceAssessment.MyPerformanceAssessment = (
        dataclasses.field(repr=False, default_factory=myPerformanceAssessment.MyPerformanceAssessment))

    # Initialisierung der Datenbank- und Fachkomponenten
    def __init__(self, str_working_directory: Optional[str] = None,
             str_data_base_filename: Optional[str] = None) -> None:
        """Initialisiert Datenbank, Listen und unterstützende Investment-Komponenten."""
        super().__init__()

        self._my_file = myFileBase.MyFileBase()

        # Arbeitsverzeichnis festlegen
        if str_working_directory is not None:

            self._my_file.set_directory(str_working_directory)

        else:

            self._my_file.set_directory(STR_WORKING_DIRECTORY)

        self._str_working_directory = self._my_file.get_directory_name

        # Datenbankdatei festlegen
        if str_data_base_filename is not None:

            self._my_file.set_file_name(str_data_base_filename)

        else:

            self._my_file.set_file_name(myInvestmentsDefinition.STR_DATA_BASE_FILE_NAME)

        self._str_data_base_file_name = self._my_file.get_file_name

        self._list_column_names = []

        # Datenbankpfad konfigurieren
        self.set_sql_data_base_name(self._my_file.get_entire_file_name)

        # Verbindungsparameter festlegen
        self.set_sql_connection_timeout(myInvestmentsDefinition.DATA_BASE_TIMEOUT)

        self.set_sql_connection_uri(myInvestmentsDefinition.DATA_BASE_CONNECTION_URI)

        # Datenbankverbindung öffnen
        self.open_sql_data_base()

        self._my_static_list = myStaticWatchList.MyStaticWatchList(None,
                                                                   self._str_working_directory,
                                                                   STR_CURRENT_DATA_BASE_FILE_NAME)

        self._my_table_sql_investments_list = myTableSQLInvestmentsList.MyTableSQLInvestmentsList(
                                                            self._my_sql_connection,
                                                            self._my_sql_cursor)

        self._my_table_sql_sales_list = myTableSQLSalesList.MyTableSQLSalesList(self._my_sql_connection,
                                                            self._my_sql_cursor)

        self._list_column_names = self._my_table_sql_investments_list.get_column_names()

        if not self._list_column_names:

            self._list_column_names = myInvestmentsDefinition.LIST_INVESTMENTS_COLUMN_NAMES

        self._init_investments_list_column_names()

        self._my_exchange = myExchange.MyExchange(self._str_working_directory, self._str_data_base_file_name)

        self._my_exchange.set_exchange_rate_table()

        self._my_orders = _make_orders(self._str_working_directory, self._str_data_base_file_name)

        self._my_orders.update_orders()

        self._my_decision_engine = myDecisionEngine.MyDecisionEngine()

        self._list_distinct_isin_list = self._my_orders.get_distinct_isin_list()

        self._my_performance_watch_list = myPerformanceWatchList.MyPerformanceWatchList(None,
                                                                                       self._str_working_directory,
                                                                                       STR_CURRENT_DATA_BASE_FILE_NAME)

        self._my_scores_time_series = myScoresTimeSeries.MyScoresTimeSeries(self._str_working_directory,
                                                            STR_TIME_SERIES_DATA_BASE_FILE_NAME)

        self._my_performance_assessment = myPerformanceAssessment.MyPerformanceAssessment(self._str_working_directory)

        self._str_target_directory_for_safety_copy = STR_TARGET_DIRECTORY_FOR_SAFETY_COPY

        self._my_file.set_target_directory_for_copy(self._str_target_directory_for_safety_copy)

    def _init_investments_list_column_names(self) -> None:
        """Übernimmt die Spaltennamen aus der Investment-Tabellendefinition."""

        self._str_investments_date_column_name = (
            myInvestmentsDefinition.TUPLE_INVESTMENTS_DATE)[self._index_tuple.OPTION_NAME]

        self._str_investments_spending_column_name = (
            myInvestmentsDefinition.TUPLE_INVESTMENTS_SPENDING)[self._index_tuple.OPTION_NAME]

        self._str_investments_position_column_name = (
            myInvestmentsDefinition.TUPLE_INVESTMENTS_POSITION)[self._index_tuple.OPTION_NAME]

        self._str_investments_earnings_column_name = (
            myInvestmentsDefinition.TUPLE_INVESTMENTS_EARNINGS)[self._index_tuple.OPTION_NAME]

        self._str_investments_performance_column_name = (
            myInvestmentsDefinition.TUPLE_INVESTMENTS_PERFORMANCE)[self._index_tuple.OPTION_NAME]

    # Investmentbewertung und automatische Orders
    def evaluate_total_investments(self) -> None:
        """Berechnet Gesamtwerte aus Orders und Verkäufen und speichert sie."""

        _total_overall_spending: float = round(self._my_orders.get_overall_spending() + self.get_overall_sales_spending(), 2)
        _total_order_position: float = round(self._my_orders.get_total_position(), 2)
        _total_selling_position: float = round(self.get_overall_sales_selling_position(), 2)

        self._my_table_sql_investments_list.evaluate_investment(_total_overall_spending,
                                                                _total_order_position,
                                                                _total_selling_position)

    def evaluate_individual_shares(self) -> None:
        """Bewertet einzelne Positionen und verbucht Verkäufe bei erfüllten Regeln."""

        if self._list_distinct_isin_list:

            for elem in self._list_distinct_isin_list:

                # total losses
                share_market_data = self._my_orders.get_order_negative_performance_per_isin(elem)

                result = self._my_decision_engine.evaluate(share_market_data)

                if len(result) > 0:
                    self.perform_automatic_selling(elem, result)

                # further losses
                share_market_data = {'change_percentage': self._my_performance_watch_list.get_performance_change_from_one_five_twenty_days_per_quote_isin(elem)}
                share_market_data.update(self._my_scores_time_series.get_score_value_one_five_twenty_delta_one_per_isin(elem))

                result = self._my_decision_engine.evaluate(share_market_data)

                if len(result) > 0:
                    self.perform_automatic_selling(elem, result)

    def perform_automatic_selling(self, str_isin, list_decision_result) -> None:

        isin_name = self._my_static_list.get_quote_name_for_isin(str_isin)

        isin_currency = self._my_static_list.get_quote_currency_for_isin(str_isin)

        isin_orders = self._my_orders.get_order_ids_per_isin(str_isin)

        self.logger.info(f'--- isin: {str_isin} ---')
        self.logger.info(f'Decision result: {list_decision_result}')
        self.logger.info(f'Orders: {isin_orders} ---')

        self._my_performance_assessment.set_performance_vector(
            self._my_orders.get_today_performance_vector_per_isin(str_isin))

        self._my_performance_assessment.set_list_order_vectors(
            self._my_orders.get_order_vectors_per_isin(str_isin))

        fin_figures = self._my_performance_assessment.calc_total_performance_of_share()
        self.logger.info(f'Financial figures result: {fin_figures}')

        self._my_table_sql_sales_list.sell_shares(str_isin,
                                                  isin_name,
                                                  isin_currency,
                                                  fin_figures["position"],
                                                  fin_figures["spending"],
                                                  list_decision_result)

        if len(isin_orders) > 0:
            for order_elem in isin_orders:
                self._my_orders.delete_order_id(order_elem)

    def perform_automatic_investments(self) -> None:
        """Startet die automatische Orderverarbeitung."""

        self._my_orders.automatic_order()

    # Abfragen und Weiterleitung an die passenden Tabellen
    def get_latest_invest_data(self) -> tuple:
        """Liefert den zuletzt gespeicherten Investment-Datensatz."""

        return self._my_table_sql_investments_list.get_latest_invest_data()

    def get_all_invest_data(self) -> list[tuple]:
        """Liefert alle gespeicherten Investment-Datensätze."""

        return self._my_table_sql_investments_list.get_all_invest_data()

    def get_distinct_isin_list(self) -> list:
        """Liefert die unterschiedlichen ISINs der aktuellen Orderliste."""

        return  self._list_distinct_isin_list

    def get_performance_vs_date_data(self) -> list[tuple]:
        """Liefert die Performancewerte zusammen mit ihren Datumsangaben."""

        return self._my_table_sql_investments_list.get_performance_vs_date_data()

    def get_overall_sales_spending(self) -> float:
        """Liefert die Summe der Ausgaben aller Verkäufe."""

        return self._my_table_sql_sales_list.get_overall_sales_spending()

    def get_overall_sales_selling_position(self) -> float:
        """Liefert die Summe der Verkaufswerte aller Verkäufe."""

        return self._my_table_sql_sales_list.get_overall_sales_selling_position()

    def get_today_share_sales(self) -> list[tuple]:
        """Liefert alle Verkäufe des heutigen Datums."""

        return self._my_table_sql_sales_list.get_today_share_sales()

    def get_share_sales_by_date(self, str_date: str) -> list[tuple]:
        """Liefert Verkäufe für das angegebene Datum im Format `yyyy-mm-dd`."""

        return self._my_table_sql_sales_list.get_share_sales_by_date(str_date)

    def close_investments(self) -> None:

        self._my_static_list.close_sql_data_base()
        self._my_orders.close_sql_data_base()
        self._my_exchange.close_sql_data_base()
        self._my_performance_watch_list.close_sql_data_base()
        self._my_scores_time_series.close_sql_data_base()
        self._my_table_sql_investments_list.close_sql_data_base()
        self._my_table_sql_sales_list.close_sql_data_base()
        self._my_performance_assessment.close_sql_data_base()
        self._my_file.close()


if __name__ == "__main__":

    my_investments_list = MyInvestments()
    # invest
    # my_investments_list.perform_automatic_investments()

    my_investments_list.evaluate_individual_shares()
    # my_investments_list.evaluate_total_investments()

    # print(my_investments_list.get_distinct_isin_list())
    # print(my_investments_list.get_performance_vs_date_data())
    # print(f'---- the overall sales spending is: {my_investments_list.get_overall_sales_spending()}')
    # print(f'---- the overall selling_positon is: {my_investments_list.get_overall_sales_selling_position()}')
    print(f'---- the latest invest data is: {my_investments_list.get_latest_invest_data()}')
    # print(my_investments_list.get_today_share_sales())
    my_investments_list.close_investments()
