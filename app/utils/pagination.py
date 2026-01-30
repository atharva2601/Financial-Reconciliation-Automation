async def paged_query(fn, page_size=5000):
    offset = 0
    results = []

    while True:
        batch = await fn(limit=page_size, offset=offset)
        if not batch:
            break
        results.extend(batch)
        offset += len(batch)

    return results
