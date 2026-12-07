# Python - Object-relational mapping
- `0-select_states.py`: list all states with MySQLdb, sorted by id.
- `1-filter_states.py`: list states whose name starts with uppercase N (LIKE BINARY).
- `2-my_filter_states.py`: display states matching a user argument using format (vulnerable to SQL injection).
- `3-my_safe_filter_states.py`: same filter, safe from SQL injection with a parameterized query.
- `4-cities_by_state.py`: list all cities with their state name using a JOIN in one execute().
- `5-filter_cities.py`: list cities of a given state (JOIN + parameterized query), comma separated.
- `model_state.py`: State class mapped to the states table with SQLAlchemy declarative_base.
- `7-model_state_fetch_all.py`: list all State objects with SQLAlchemy, sorted by id.
- `8-model_state_fetch_first.py`: print the first State by id with .first(), or Nothing if empty.
