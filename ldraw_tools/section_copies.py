"""Changed copies of a built section: in other colours here, mirrored in ``mirror``.

A copy is a section of its own, named after the original and the change. It keeps
the original's author, licence and history, and its title says what was changed.
"""
from __future__ import annotations

from ldraw import Model, Piece

from .common import normalized
from .document import is_part


def copy_section(model, suffix, note, change, models, copies):
    """``model`` with ``change`` applied to every piece, made once.

    ``models`` holds every section by name; ``copies`` maps a copy's name to its original.
    """
    stem = model.name[:-4] if model.name.casefold().endswith('.ldr') else model.name
    name = f'{stem}-{suffix}.ldr'
    if name not in copies:
        copy = Model(name=name, objects=[change(o) if isinstance(o, Piece) else o for o in model.objects])
        copy.set_header(name=name, description=f'{model.description or model.name} ({note})')
        models[name], copies[name] = copy, model
    return models[name]


def recolour_section(model, colours, models, copies, parts):
    """``model`` with ``colours`` ({old code: new code}) changed, also inside the sections it uses."""
    palette = parts.colours_by_code
    for code in colours.values():
        if code not in palette or code == 24:
            raise ValueError(f'Unknown or unsuitable colour {code}')
    if 16 in colours:
        raise ValueError('Parts of colour 16 take the colour of the placement: set "colour" instead of recolouring 16')
    sections = {normalized(m.name): m for m in models.values() if not is_part(m)}

    def used(section, seen):
        """Every colour that ``section`` and the sections inside it give their pieces."""
        if section.name in seen:
            return set()
        seen.add(section.name)
        children = [sections[ref] for p in section.pieces if (ref := normalized(p.reference)) in sections]
        return {p.colour.code for p in section.pieces}.union(*(used(child, seen) for child in children))

    present = used(model, set())
    for code in colours:
        if code not in present:
            known = ', '.join(f'{c} {palette[c].name}' if c in palette else str(c) for c in sorted(present - {16}))
            raise ValueError(f'{model.name} has no colour {code}; its colours are {known}')
    suffix = 'recolour-' + '-'.join(f'{old}-{new}' for old, new in sorted(colours.items()))

    def copy(section):
        def change(piece):
            child = sections.get(normalized(piece.reference))
            if child is not None and used(child, set()) & colours.keys():
                child = copy(child)
            code = piece.colour.code
            return Piece.place(child.name if child else piece.reference, colour=colours.get(code, code),
                               position=piece.position, matrix=piece.matrix)
        return copy_section(section, suffix, 'recoloured', change, models, copies)

    return copy(model)
