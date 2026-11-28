def lookup(rows, queries):
    index = {}
    for key, value in rows:
        index.setdefault(key, value)
    return [index.get(query) for query in queries]
