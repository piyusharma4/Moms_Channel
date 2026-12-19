"""Copies Part 4's timeline (../rectification_p4/scenes.json, final-audio seconds) into data.js for the
Knowledge Poster version (index.html). Run after gen_scenes.py so both versions share one timeline."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
S = json.load(open(os.path.join(HERE, '..', 'rectification_p4', 'scenes.json')))
D = {"duration": S["duration"], "scenes": S["scenes"], "captions": S["captions"]}
open(os.path.join(HERE, 'data.js'), 'w').write('window.P4 = ' + json.dumps(D, ensure_ascii=False) + ';\n')
print('data.js:', len(S['scenes']), 'scenes,', len(S['captions']), 'captions,', S['duration'], 's')
