"""Choose disjoint edits. Savings count installed parts, never overlapping alternatives."""
from bisect import bisect_left
from collections import defaultdict
from dataclasses import dataclass

from .lint_runs import Run


@dataclass
class Choice:
    run: Run
    candidate: dict
    trials: dict
    copies: list

    @property
    def number(self):
        return self.candidate['number']

    @property
    def score(self):
        c = self.candidate
        savings = c['parts_saved']
        # Lexicographic totals keep low-risk and well-supported savings first.
        return (savings if c['visual_impact'] == 'low_risk' else 0,
                savings if c['status'] == 'accepted' else 0,
                savings, -len(c.get('source_review', ())), -1)

    @property
    def keys(self):
        return [(self.candidate['section'], ordinal) for ordinal in self.run.members]


def best_row(choices):
    """Weighted interval scheduling. Prefer the wider leftmost edit on ties."""
    ordered = sorted(choices, key=lambda e: (e.run.start, -len(e.run.members), e.number))
    starts = [e.run.start for e in ordered]
    scores = [(0, 0, 0, 0, 0)] * (len(ordered) + 1)
    take = {}
    for i in reversed(range(len(ordered))):
        edit = ordered[i]
        after = bisect_left(starts, edit.run.start + len(edit.run.members))
        score = tuple(a + b for a, b in zip(edit.score, scores[after]))
        if score >= scores[i+1]:
            scores[i], take[i] = score, after
        else:
            scores[i] = scores[i+1]
    i = 0
    while i < len(ordered):
        if i in take:
            yield ordered[i]
            i = take[i]
        else:
            i += 1


def select(choices):
    rows = defaultdict(list)
    for edit in choices:
        rows[edit.candidate['section'], edit.run.row].append(edit)
    used = set()
    selected = []
    # Only plain rectangles can compete across axes. Reconsider shorter
    # windows in rows where another direction claimed some of the placements.
    while rows:
        winners = [edit for row in rows.values() for edit in best_row(row)]
        for edit in sorted(winners, key=lambda e: (e.score, -e.number), reverse=True):
            if used.isdisjoint(edit.keys):
                selected.append(edit)
                used.update(edit.keys)
        rows = {key: left for key, group in rows.items()
                if (left := [edit for edit in group if used.isdisjoint(edit.keys)])}
    return sorted(selected, key=lambda e: (e.score, -e.number), reverse=True)


def recommend(choices, total, check):
    excluded = {}
    while True:
        selected = select(e for e in choices if e.number not in excluded)
        if not selected:
            assessment = dict(status='no_edits')
            break
        assessment, conflicts = check(selected)
        if not conflicts:
            break
        # A conflict is a set of candidate numbers. Drop its lowest-priority
        # edit and reconsider every unclaimed alternative in the next pass.
        rank = {e.number: i for i, e in enumerate(selected)}
        for numbers, reason in conflicts:
            loser = max(numbers, key=rank.get)
            excluded[loser] = dict(reason=reason, candidates=sorted(numbers))
    owners = {key: e.number for e in selected for key in e.keys}
    for edit in choices:
        overlaps = {owners[key] for key in edit.keys if key in owners}
        edit.candidate['selected'] = edit.number in overlaps
        if edit.number in excluded:
            edit.candidate['combined_conflict'] = excluded[edit.number]
        if edit.number not in overlaps:
            edit.candidate['alternative_to'] = sorted(overlaps)

    groups = {}
    for edit in selected:
        c = edit.candidate
        key = c['section'], c['family'], c['replacement']['ref'], len(c['placements'])
        row = groups.setdefault(key, dict(section=key[0], family=key[1], replacement=key[2],
                                          members=key[3], edits=0, parts_saved=0))
        row['edits'] += 1
        row['parts_saved'] += c['parts_saved']
    saved = sum(g['parts_saved'] for g in groups.values())
    caveats = {c for e in selected for c in e.candidate['caveats']}
    caveats.update(assessment.get('caveats', ()))
    return dict(original_parts=total, parts_saved=saved, resulting_parts=total-saved,
                percent_saved=round(100*saved/total, 2) if total else 0,
                recommended=[edit.number for edit in selected],
                groups=sorted(groups.values(), key=lambda row: -row['parts_saved']),
                combined=assessment, conflicts=len(excluded),
                visual_review=sum(e.candidate['visual_impact'] != 'low_risk' for e in selected),
                caveats=sorted(caveats))
