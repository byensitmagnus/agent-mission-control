def lookup(rows, queries):
    out = []
    for query in queries:
        for key, value in rows:
            if key == query:
                out.append(value)
                break
        else:
            out.append(None)
    return out
