# first connect with engine (means connect with postgresql)

from sqlalchemy import create_engine
from sqlalchemy.engine import URL

url = URL.create(
    drivername='postgresql+psycopg2',
    username='postgres',
    password='postgres123',
    port=5433,
    database='ecom_data_eng'
)

engine = create_engine(url)

try:
    conn = engine.connect()
    print('The server is connected.')
    conn.close()
except Exception as e:
    print('The Server is not connected', e)