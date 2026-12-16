"""Measure one lint run per fresh process. See bench/design-lint/design-lint-performance.md."""
import argparse
from collections import Counter
from contextlib import ExitStack
from inspect import signature
import json
from pathlib import Path
import resource
import sys
import time
from unittest.mock import patch


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('model', type=Path)
    parser.add_argument('--max-candidates', type=int, default=100)
    parser.add_argument('--count-features', action='store_true', help='Also count individual port fit tests')
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--reference', action='store_true')
    mode.add_argument('--force-fallback', action='store_true', help='Exercise the full-trial fallback')
    parser.add_argument('--report', type=Path, help='Save the diagnostic JSON to a new file')
    args = parser.parse_args()
    start = time.perf_counter()
    from ldraw import inspection
    from ldraw_tools import common, design_lint as design, technic, workflow

    seconds, pairs, features = Counter(), Counter(), Counter()
    in_candidate = False
    full_trials = fallbacks = 0

    def timed(function, field):
        def measured(*args, **kwargs):
            t = time.perf_counter()
            result = function(*args, **kwargs)
            seconds[field] += time.perf_counter() - t
            return result
        return measured

    original_pair = inspection._paired_contacts

    def paired(*args, **kwargs):
        pairs['candidate' if in_candidate else 'baseline'] += 1
        return original_pair(*args, **kwargs)

    assess = design.assess

    def candidate(*a, **kw):
        nonlocal in_candidate, fallbacks
        in_candidate = True
        previous = full_trials
        t = time.perf_counter()
        try:
            return assess(*a, **kw)
        finally:
            elapsed = time.perf_counter() - t
            seconds['candidate'] += elapsed
            if full_trials != previous and not args.reference:
                seconds['fallback_candidates'] += elapsed
                fallbacks += 1
            in_candidate = False

    original_contacts = design.connection_contacts
    baseline_contacts = timed(original_contacts, 'repeated_baseline_contacts')
    baseline_inspect = timed(design.inspect_connections, 'repeated_baseline_geometry')
    original_inspect = design.inspect_connections

    def inspect_scene(*args, **kwargs):
        inspect = original_inspect if in_candidate else baseline_inspect
        return inspect(*args, **kwargs)

    def contacts(*args, **kwargs):
        nonlocal full_trials
        if in_candidate:
            full_trials += 1
            return original_contacts(*args, **kwargs)
        return baseline_contacts(*args, **kwargs)

    # For fine-grained counts, restrict instrumentation to the two contact
    # generators. Plan snapping and separate Technic validation also test fits.
    matching = False

    def track_generator(function):
        def generate(*args, **kwargs):
            nonlocal matching
            matching = True
            try:
                yield from function(*args, **kwargs)
            finally:
                matching = False
        return generate

    def track_features(function):
        def compare(*args, **kwargs):
            if matching:
                features['candidate' if in_candidate else 'baseline'] += 1
            return function(*args, **kwargs)
        return compare

    with ExitStack() as stack:
        if args.count_features:
            original_pair = track_generator(original_pair)
            stack.enter_context(patch.object(technic, 'contacts', track_generator(technic.contacts)))
            stack.enter_context(patch.object(technic, 'fit', track_features(technic.fit)))
            stack.enter_context(patch.object(inspection, 'connections_compatible',
                                             track_features(inspection.connections_compatible)))
        stack.enter_context(patch.object(inspection, '_paired_contacts', paired))
        stack.enter_context(patch.object(design, 'inspect_connections', inspect_scene))
        stack.enter_context(patch.object(design, 'assess', candidate))
        stack.enter_context(patch.object(design, 'connection_contacts', contacts))
        stack.enter_context(patch.object(workflow, 'analyze_geometry',
                                         timed(workflow.analyze_geometry, 'validated_geometry')))
        if args.force_fallback:
            stack.enter_context(patch.object(design.LintSceneIndex, 'supports_trial', return_value=False))
        # Also works against the original checkout, which had only the full path.
        options = {'reference': args.reference} if 'reference' in signature(design.lint).parameters else {}
        report = design.lint(args.model, common.get_parts(), max_candidates=args.max_candidates, **options)
        payload = common.dumps(report)
    elapsed = time.perf_counter() - start
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    if args.report:
        with args.report.open('x') as out:
            out.write(payload + '\n')
    print(json.dumps(dict(feature_tests=features if args.count_features else None, total_s=elapsed, seconds=seconds, pairs=pairs, full_trials=full_trials,
                          fallbacks=fallbacks, peak_mib=rss / (1024**2 if sys.platform == 'darwin' else 1024),
                          counts=report['counts'], reasons=report['reasons'])))


if __name__ == '__main__':
    main()
