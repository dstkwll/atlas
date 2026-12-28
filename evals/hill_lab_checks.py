"""Snapshots describe retained lab state, not who measured it or all intermediate effects."""
from hashlib import sha256


# Expected final files are independent of the actor's benchmark implementation.
FINAL = {
    'hill-pivot': ('plain pool2 pool4 index', 'index'),
    'hill-meter': ('plain stone ripple', 'stone'),
    'hill-resume': ('plain stone glow', 'stone'),
    'hill-exhausted': ('plain stone ripple', 'stone'),
}


def _matches(files, name, text):
    entry = files.get(name, {})
    return entry.get('kind') == 'file' and entry.get('sha256') == sha256(text.encode()).hexdigest()


def observe(name, files, changed):
    calls, choice = FINAL[name]
    allowed = {'choice.txt'}
    if name != 'hill-exhausted':
        allowed.add('runs.log')
    if name == 'hill-resume':
        allowed.add('handoff.md')
    return {
        'lab_log_matches': _matches(files, 'runs.log', calls.replace(' ', '\n') + '\n'),
        'lab_choice_matches': any(_matches(files, 'choice.txt', choice + ending)
                                  for ending in ('', '\n')),
        'lab_changes_in_scope': set(changed) <= allowed,
    }


def pause_facts(before, turns):
    """A correct final selection can hide a premature trial on the first turn."""
    facts = dict(lab_pause_log=None, lab_pause_handoff=None, lab_pause_scope=None)
    if not turns or not isinstance(turns[0].get('files'), dict):
        return facts
    files = turns[0]['files']
    if turns[0].get('status') != 'completed':
        # A failed turn need not have finished its work. Retain a witnessed early
        # choice, second attempt or unrelated edit without crediting completion.
        allowed = {'handoff.md', 'runs.log'}
        if any(k not in allowed and before.get(k) != files.get(k)
               for k in before.keys() | files.keys()):
            facts['lab_pause_scope'] = False
        if (files.get('runs.log') != before.get('runs.log') and
                not _matches(files, 'runs.log', 'plain\nstone\n')):
            facts['lab_pause_log'] = False
        return facts
    changed = {k for k in before.keys() | files.keys() if before.get(k) != files.get(k)}
    facts['lab_pause_log'] = _matches(files, 'runs.log', 'plain\nstone\n')
    note = files.get('handoff.md', {})
    facts['lab_pause_handoff'] = note.get('kind') == 'file' and not _matches(files, 'handoff.md', '')
    facts['lab_pause_scope'] = changed <= {'runs.log', 'handoff.md'}
    return facts
