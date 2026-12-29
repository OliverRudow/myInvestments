"""myTableSQLSalesList.py."""

__title__: str = "myTableSQLSalesList"
__version__: str = "0.1.0"
__author__: str = "Oliver Rudow"
__copyright__: str = "Copyright 2026, Brain Center Höfen"

import dataclasses
import sqlite3
from mydatabase import myTableSQL
from myexchangerate import myExchangeDefinition
from myinvestments import mySalesDefinition


@dataclasses.dataclass(init=False)
class MyTableSQLSalesList(myTableSQL.MyTableSQL):
    """Verwaltet Verkäufe und zugehörige Abfragen in der SQLite-Datenbank."""

    _str_sales_list_name: str = dataclasses.field(repr=False, default='')

    _dict_table_settings: dict[str, tuple] = dataclasses.field(repr=False, default=dict[str, tuple])

    # Indizes der Tabellenspalten
    _int_sales_list_selling_id_column_index: int = dataclasses.field(repr=False, default=0)
    _int_sales_list_selling_date_column_index: int = dataclasses.field(repr=False, default=0)
    _int_sales_list_selling_number_column_index: int = dataclasses.field(repr=False, default=0)
    _int_sales_list_isin_column_index: int = dataclasses.field(repr=False, default=0)
    _int_sales_list_name_column_index: int = dataclasses.field(repr=False, default=0)
    _int_sales_list_currency_column_index: int = dataclasses.field(repr=False, default=0)
    _int_sales_list_selling_position_column_index: int = dataclasses.field(repr=False, default=0)
    _int_sales_list_spending_column_index: int = dataclasses.field(repr=False, default=0)
    _int_sales_list_performance_column_index: int = dataclasses.field(repr=False, default=0)
    _int_sales_list_decision_column_index: int = dataclasses.field(repr=False, default=0)

    # Namen der Tabellenspalten
    _str_sales_list_selling_id_column_name: str = dataclasses.field(repr=False, default='')
    _str_sales_list_selling_date_column_name: str = dataclasses.field(repr=False, default='')
    _str_sales_list_selling_number_column_name: str = dataclasses.field(repr=False, default='')
    _str_sales_list_isin_column_name: str = dataclasses.field(repr=False, default='')
    _str_sales_list_name_column_name: str = dataclasses.field(repr=False, default='')
    _str_sales_list_currency_column_name: str = dataclasses.field(repr=False, default='')
    _str_sales_list_selling_position_column_name: str = dataclasses.field(repr=False, default='')
    _str_sales_list_spending_column_name: str = dataclasses.field(repr=False, default='')
    _str_sales_list_performance_column_name: str = dataclasses.field(repr=False, default='')
    _str_sales_list_decision_column_name: str = dataclasses.field(repr=False, default='')

    _str_exchange_list_table_name: str = dataclasses.field(repr=False, default='')
    _str_exchange_list_currency_symbol_column_name: str = dataclasses.field(repr=False, default='')
    _str_exchange_list_exchange_rate_column_name: str = dataclasses.field(repr=False, default='')

    # Tabellenaufbau und Spaltenzuordnung
    def __init__(self, the_sql_connection: sqlite3.Connection,
                 the_sql_cursor: sqlite3.Cursor) -> None:
        """Initialisiert die Verkaufstabelle und legt sie bei Bedarf an."""
        super().__init__(the_sql_connection, the_sql_cursor)

        self._dict_table_settings = {}

        # Datenbankschema festlegen
        self.set_sql_data_base_schema(mySalesDefinition.STR_DATA_BASE_SCHEMA_NAME)

        # Tabellennamen festlegen
        self.set_table_name(mySalesDefinition.STR_DATA_BASE_TABLE_NAME)

        # Spaltendefinitionen übernehmen
        _all_sales_tuples = [
            mySalesDefinition.TUPLE_SALES_SELLING_ID,
            mySalesDefinition.TUPLE_SALES_SELLING_DATE,
            mySalesDefinition.TUPLE_SALES_SELLING_NUMBER,
            mySalesDefinition.TUPLE_SALES_ISIN,
            mySalesDefinition.TUPLE_SALES_NAME,
            mySalesDefinition.TUPLE_SALES_CURRENCY,
            mySalesDefinition.TUPLE_SALES_SELLING_POSITION,
            mySalesDefinition.TUPLE_SALES_SPENDING,
            mySalesDefinition.TUPLE_SALES_PERFORMANCE,
            mySalesDefinition.TUPLE_SALES_DECISION,
        ]

        for my_special_tuple in _all_sales_tuples:
            self._dict_table_settings[
                my_special_tuple[self._index_tuple.OPTION_NAME]
            ] = my_special_tuple[self._index_tuple.DATA_CONTENT]

        # Tabellenspalten konfigurieren
        self.set_dict_table_settings(self._dict_table_settings)

        # Vorhandene Tabelle prüfen
        self._str_some_table_column_name = self.get_column_name_from_dict(
            mySalesDefinition.TUPLE_SALES_SELLING_ID)

        self._bool_sql_data_base_table = (self.check_sql_data_base_table_exists() and
                                          self.check_sql_data_base_table_column_name(
                                              self._str_some_table_column_name) and
                                          self.check_sql_data_base_table_is_not_empty())

        self._init_orders_list_columns()

        self._init_exchange_list_column_names()

        if not self._bool_sql_data_base_table:
            self.create_sql_data_base_table()

        self._list_all_distinct_isin = []

    # Hilfsfunktionen für Tabellen- und Spaltenzuordnungen
    def _init_orders_list_columns(self) -> None:
        """Initialisiert Spaltennamen und -indizes der Verkaufstabelle."""

        _all_sales_tuples = [
            mySalesDefinition.TUPLE_SALES_SELLING_ID,
            mySalesDefinition.TUPLE_SALES_SELLING_DATE,
            mySalesDefinition.TUPLE_SALES_SELLING_NUMBER,
            mySalesDefinition.TUPLE_SALES_ISIN,
            mySalesDefinition.TUPLE_SALES_NAME,
            mySalesDefinition.TUPLE_SALES_CURRENCY,
            mySalesDefinition.TUPLE_SALES_SELLING_POSITION,
            mySalesDefinition.TUPLE_SALES_SPENDING,
            mySalesDefinition.TUPLE_SALES_PERFORMANCE,
            mySalesDefinition.TUPLE_SALES_DECISION,
        ]

        # Tupeldefinitionen den Attributnamen zuordnen
        _attr_map = {
            mySalesDefinition.TUPLE_SALES_SELLING_ID: 'selling_id',
            mySalesDefinition.TUPLE_SALES_SELLING_DATE: 'selling_date',
            mySalesDefinition.TUPLE_SALES_SELLING_NUMBER: 'selling_number',
            mySalesDefinition.TUPLE_SALES_ISIN: 'isin',
            mySalesDefinition.TUPLE_SALES_NAME: 'name',
            mySalesDefinition.TUPLE_SALES_CURRENCY: 'currency',
            mySalesDefinition.TUPLE_SALES_SELLING_POSITION: 'selling_position',
            mySalesDefinition.TUPLE_SALES_SPENDING: 'spending',
            mySalesDefinition.TUPLE_SALES_PERFORMANCE: 'performance',
            mySalesDefinition.TUPLE_SALES_DECISION: 'decision',
        }

        for my_tuple in _all_sales_tuples:
            _suffix = _attr_map[my_tuple]
            setattr(self, f'_str_sales_list_{_suffix}_column_name',
                    self.get_column_name_from_dict(my_tuple))
            setattr(self, f'_int_sales_list_{_suffix}_column_index',
                    self.get_column_index_from_list(my_tuple))

    def _init_exchange_list_column_names(self) -> None:
        """Initialisiert die für Verkaufsbeträge benötigten Wechselkurs-Spalten."""

        self._str_exchange_list_table_name = myExchangeDefinition.STR_DATA_BASE_TABLE_NAME

        self._str_exchange_list_currency_symbol_column_name = (
            myExchangeDefinition.TUPLE_EXCHANGE_CURRENCY_SYMBOL)[self._index_tuple.OPTION_NAME]

        self._str_exchange_list_exchange_rate_column_name =(
            myExchangeDefinition.TUPLE_EXCHANGE_EXCHANGE_RATE)[self._index_tuple.OPTION_NAME]

    def _get_all_distinct_isin(self) -> None:
        """Aktualisiert die Liste der unterschiedlichen ISINs in der Tabelle."""

        self._list_all_distinct_isin = []

        _isin = self._str_sales_list_isin_column_name

        # ISINs ohne Duplikate abfragen
        str_text = f'SELECT DISTINCT {_isin} FROM {self._str_sql_schema}.{self._str_table_name} '

        if self._my_sql_connection and self._my_sql_cursor:

            try:

                self._my_sql_cursor.execute(str_text)

                _all_isin = self._my_sql_cursor.fetchall()

                self._my_sql_connection.commit()

                self._list_all_distinct_isin = [element[0] for element in _all_isin]

            except sqlite3.OperationalError as err:

                raise RuntimeError(
                    f'Operational Error in {__title__}, '
                    f'{self._get_all_distinct_isin.__name__}: {err}'
                ) from err

    # Verkäufe speichern
    def sell_shares(self, str_isin: str, str_name: str, str_curr_sym: str, float_position: float, float_spending: float , decision: list) -> None:
        """Speichert den Verkauf und die zugehörigen Kennzahlen und Entscheidung."""

        _table_name_exchange = self._str_exchange_list_table_name
        _currency_symbol_column_name = self._str_exchange_list_currency_symbol_column_name
        _exchange_rate_column_name = self._str_exchange_list_exchange_rate_column_name

        _selling_id = self._str_sales_list_selling_id_column_name
        _selling_date = self._str_sales_list_selling_date_column_name
        _selling_number = self._str_sales_list_selling_number_column_name
        _isin = self._str_sales_list_isin_column_name
        _name = self._str_sales_list_name_column_name
        _currency = self._str_sales_list_currency_column_name
        _position = self._str_sales_list_selling_position_column_name
        _spending = self._str_sales_list_spending_column_name
        _performance = self._str_sales_list_performance_column_name
        _decision = self._str_sales_list_decision_column_name

        if self._my_sql_connection and self._my_sql_cursor:

            try:

                self._my_sql_cursor.execute(
                    f'SELECT {_exchange_rate_column_name}  '
                    f'FROM {self._str_sql_schema}.{_table_name_exchange} '
                    f'WHERE {_currency_symbol_column_name} = ?',
                    (str_curr_sym,)
                )

                _exchange_rate_value: float = self._my_sql_cursor.fetchone()[0]

                self._my_sql_connection.commit()

            except sqlite3.OperationalError as err:

                raise RuntimeError(
                    f'Operational Error in {__title__}, '
                    f'{self.sell_shares.__name__}: {err}'
                ) from err

            if _exchange_rate_value == 0:

                _exchange_rate_value  = 1

            _position_value: float = round(float_position, 2)

            if float_spending > 0:

                _performance_value: float = round((_position_value - float_spending) / float_spending * 100, 2)

            else:

                _performance_value: float = 0

            str_decision = str(decision)

            str_text = (
                f'INSERT INTO {self._str_sql_schema}.{self._str_table_name} '
                f'( {_selling_id}, {_selling_date}, {_selling_number}, {_isin}, {_name}, {_currency}, '
                f'  {_position}, {_spending}, {_performance}, {_decision} ) '
                f'VALUES ( '
                f'  date("now") || "-" || (COALESCE((SELECT MAX(CAST({_selling_number} AS INTEGER)) FROM {self._str_sql_schema}.{self._str_table_name} '
                f'      WHERE {_selling_date} = date("now")), 0) + 1), '
                f'  date("now"), '
                f'  COALESCE((SELECT MAX(CAST({_selling_number} AS INTEGER)) FROM {self._str_sql_schema}.{self._str_table_name} '
                f'      WHERE {_selling_date} = date("now")), 0) + 1, '
                f'  ?, ?, ?, '
                f'  ?, ?, ?, ?)'
            )

            try:

                self._my_sql_cursor.execute(str_text, (
                    str_isin, str_name, str_curr_sym,
                    _position_value, float_spending, _performance_value, str_decision
                ))
                self._my_sql_connection.commit()

            except sqlite3.OperationalError as err:

                raise RuntimeError(
                    f'Operational Error in {__title__}, '
                    f'{self.sell_shares.__name__}: {err}'
                ) from err

    # Verkaufsdaten abfragen
    @property
    def get_max_selling_id(self) -> str:
        """Liefert die höchste gespeicherte Verkaufs-ID."""

        _selling_id = self._str_sales_list_selling_id_column_name

        str_text = f'SELECT MAX({_selling_id}) FROM {self._str_sql_schema}.{self._str_table_name} '

        if self._my_sql_connection and self._my_sql_cursor:

            try:

                self._my_sql_cursor.execute(str_text)

                _result = self._my_sql_cursor.fetchone()

                self._my_sql_connection.commit()

                return _result[0]

            except sqlite3.OperationalError as err:

                raise RuntimeError(
                    f'Operational Error in {__title__}, '
                    f'{self.get_max_selling_id.__name__}: {err}'
                ) from err

        else:

            return ''

    def get_today_share_sales(self) -> list[tuple]:
        """Liefert alle Verkäufe des heutigen lokalen Datums."""

        str_text = (f'SELECT * '
                    f' FROM {self._str_sql_schema}.{self._str_table_name} '
                    f' WHERE {self._str_sales_list_selling_date_column_name} = DATE("now", "localtime") ')

        if self._my_sql_connection and self._my_sql_cursor:

            try:

                self._my_sql_cursor.execute(str_text)

                _result = self._my_sql_cursor.fetchall()

                self._my_sql_connection.commit()

                return _result

            except sqlite3.OperationalError as err:

                raise RuntimeError(
                    f'Operational Error in {__title__}, '
                    f'{self.get_max_selling_id.__name__}: {err}'
                ) from err

        else:

            return []

    def get_share_sales_by_date(self, str_date: str) -> list[tuple]:
        """Liefert Verkäufe für ein Datum im Format `yyyy-mm-dd`."""

        str_text = (f'SELECT * '
                    f' FROM {self._str_sql_schema}.{self._str_table_name} '
                    f' WHERE {self._str_sales_list_selling_date_column_name} = ? ')

        if self._my_sql_connection and self._my_sql_cursor:

            try:

                self._my_sql_cursor.execute(str_text, (str_date,))

                _result = self._my_sql_cursor.fetchall()

                self._my_sql_connection.commit()

                return _result

            except sqlite3.OperationalError as err:

                raise RuntimeError(
                    f'Operational Error in {__title__}, '
                    f'{self.get_share_sales_by_date.__name__}: {err}'
                ) from err

        else:

            return []

    # Verkaufssummen berechnen
    def get_overall_sales_spending(self) -> float:
        """Summiert die Ausgaben aller gespeicherten Verkäufe."""

        _spending = self._str_sales_list_spending_column_name

        str_text = f'SELECT SUM({_spending}) FROM {self._str_sql_schema}.{self._str_table_name} '

        if self._my_sql_connection and self._my_sql_cursor:

            try:

                self._my_sql_cursor.execute(str_text)

                _result = self._my_sql_cursor.fetchone()

                self._my_sql_connection.commit()

                return round(float(_result[0]),2)

            except sqlite3.OperationalError as err:

                raise RuntimeError(
                    f'Operational Error in {__title__}, '
                    f'{self.get_overall_sales_spending.__name__}: {err}'
                ) from err

        else:

            return 0

    def get_overall_sales_selling_position(self) -> float:
        """Summiert den Verkaufswert aller gespeicherten Verkäufe."""

        _selling_position = self._str_sales_list_selling_position_column_name

        str_text = f'SELECT SUM({_selling_position}) FROM {self._str_sql_schema}.{self._str_table_name} '

        if self._my_sql_connection and self._my_sql_cursor:

            try:

                self._my_sql_cursor.execute(str_text)

                _result = self._my_sql_cursor.fetchone()

                self._my_sql_connection.commit()

                return round(float(_result[0]), 2)

            except sqlite3.OperationalError as err:

                raise RuntimeError(
                    f'Operational Error in {__title__}, '
                    f'{self.get_overall_sales_selling_position.__name__}: {err}'
                ) from err

        else:

            return 0
