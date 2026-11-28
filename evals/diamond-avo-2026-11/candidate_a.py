def lookup(rows, queries):
    index = dict(rows)
    return [index.get(query) for query in queries]
