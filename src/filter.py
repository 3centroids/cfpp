def filter_problems(problems, min_rating=None, max_rating=None, tags=None, min_contest_id=None, max_contest_id=None):
    filtered = []
    for p in problems:
        if min_rating is not None and p.get('rating', 0) < min_rating:
            continue
        if max_rating is not None and p.get('rating', 0) > max_rating:
            continue
        if min_contest_id is not None and p.get('contestId', 0) < min_contest_id:
            continue
        if max_contest_id is not None and p.get('contestId', 0) > max_contest_id:
            continue
        if tags:
            p_tags_set = set(p.get('tags', []))
            if not all(tag in p_tags_set for tag in tags):
                continue
        filtered.append(p)
    return filtered
