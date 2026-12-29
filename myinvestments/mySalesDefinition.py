"""mySalesDefinitions.py."""

__title__: str = "mySalesDefinitions"
__version__: str = "0.1.0"
__author__: str = "Oliver Rudow"
__email__: str = "oliver.rudow@googlemail.com"
__copyright__: str = "Copyright 2026, Brain Center Höfen"

from mydatabase.mySQLDataBase import STR_SQL_DATA_DIR_NAME
from mytuple import myTuple

# Datenbankverbindung und Tabellenname.
STR_DATA_BASE_FILE_NAME: str = 'investments.db'

STR_DATA_BASE_DIR_NAME: str = STR_SQL_DATA_DIR_NAME

STR_DATA_BASE_TABLE_NAME: str = 'sales'

STR_DATA_BASE_SCHEMA_NAME: str = 'main'

DATA_BASE_TIMEOUT: float = 5.0

DATA_BASE_CONNECTION_URI: bool = True

# Spaltendefinitionen: Bezeichner, SQL-Name, SQL-Datentypen und Tupeltyp.
TUPLE_SALES_SELLING_ID: tuple[str, str, tuple[str, str, str, str], type[tuple]] = \
    ('SALES.SELLING_ID',
    'selling_id',
    ('selling_id', 'TEXT', 'NOT NULL', 'PRIMARY KEY'),
    tuple)

TUPLE_SALES_SELLING_DATE: tuple[str, str, tuple[str, str, str], type[tuple]] = \
    ('SALES.SELLING_DATE',
    'selling_date',
    ('selling_date', 'TEXT', 'NOT NULL'),
    tuple)

TUPLE_SALES_SELLING_NUMBER: tuple[str, str, tuple[str, str, str], type[tuple]] = \
    ('SALES.SELLING_NUMBER',
    'selling_number',
    ('selling_number', 'INTEGER', 'NOT NULL'),
    tuple)

TUPLE_SALES_ISIN: tuple[str, str, tuple[str, str, str], type[tuple]] = \
    ('SALES.ISIN',
     'isin',
    ('isin', 'TEXT', 'NOT NULL'),
    tuple)

TUPLE_SALES_NAME: tuple[str, str, tuple[str, str, str], type[tuple]] = \
    ('SALES.NAME',
     'name',
    ('name', 'TEXT', 'NOT NULL'),
    tuple)

TUPLE_SALES_CURRENCY: tuple[str, str, tuple[str, str, str], type[tuple]] = \
    ('SALES.CURRENCY',
     'currency',
    ('currency', 'TEXT', 'NOT NULL'),
    tuple)

TUPLE_SALES_SELLING_POSITION: tuple[str, str, tuple[str, str, str], type[tuple]] = \
    ('SALES.SELLING_POSITION',
     'selling_position',
    ('selling_position', 'REAL', 'NOT NULL'),
    tuple)

TUPLE_SALES_SPENDING: tuple[str, str, tuple[str, str, str], type[tuple]] = \
    ('SALES.SPENDING',
     'spending',
    ('spending', 'REAL', 'NOT NULL'),
    tuple)

TUPLE_SALES_PERFORMANCE: tuple[str, str, tuple[str, str, str], type[tuple]] = \
    ('SALES.PERFORMANCE',
     'performance',
    ('performance', 'REAL', 'NOT NULL'),
    tuple)

TUPLE_SALES_DECISION: tuple[str, str, tuple[str, str], type[tuple]] = \
    ('SALES.DECISION',
     'decision',
    ('decision', 'BLOB'),
    tuple)

_index_tuple = myTuple.MyTuple

# Abgeleitete Spaltenliste und Primärschlüsselposition.
LIST_ORDERS_COLUMN_NAMES: list[str] = [TUPLE_SALES_SELLING_ID[_index_tuple.OPTION_NAME],
                                       TUPLE_SALES_SELLING_DATE[_index_tuple.OPTION_NAME],
                                       TUPLE_SALES_SELLING_NUMBER[_index_tuple.OPTION_NAME],
                                       TUPLE_SALES_ISIN[_index_tuple.OPTION_NAME],
                                       TUPLE_SALES_NAME[_index_tuple.OPTION_NAME],
                                       TUPLE_SALES_CURRENCY[_index_tuple.OPTION_NAME],
                                       TUPLE_SALES_SELLING_POSITION[_index_tuple.OPTION_NAME],
                                       TUPLE_SALES_SPENDING[_index_tuple.OPTION_NAME],
                                       TUPLE_SALES_PERFORMANCE[_index_tuple.OPTION_NAME],
                                       TUPLE_SALES_DECISION[_index_tuple.OPTION_NAME]]

INDEX_PRIMARY_KEY = 0



