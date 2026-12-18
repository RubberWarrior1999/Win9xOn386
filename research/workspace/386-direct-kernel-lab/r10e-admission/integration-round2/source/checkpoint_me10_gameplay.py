"""Seal bounded visual/input observations without claiming unseen game events."""
from pathlib import Path
import json, hashlib, datetime
E = Path(__file__).resolve().parents[2]
R = E / 'integration-round2'
C = E / 'windows/me-apps-10'
UID = '422b1d819165bca5d22f0be982f1cd73'
requests = ['fbcf61fda2dec7f4','107bd140b68ae753','01b4d45fb6b6665d',
            '2b3b0aa6f9b23db1','f8f096c79b183ac6','3114af9f0997cef0','31855c2aa481b7c2']
responses = {}
for ident in requests:
    q = json.loads((C / f'control-response-{ident}.json').read_text())
    assert all(x.get('ok') for x in q['responses'])
    responses[ident] = {'commands': q['commands'], 'UTC': q['UTC'],
                        'last_ms': next(x['ms'] for x in reversed(q['responses']) if 'ms' in x)}
snap = json.loads((C / 'API-request-bcca215f353e97bf.json').read_text())
assert snap['UID'] == UID and snap['metadata']['dropped'] == 0
dialogs = [x['index'] for x in snap['records'] if x['id'] in [0,3]]
assert not dialogs
files = ['native-Am386-video-menu.png','native-Am386-character-selection-Chaves.png',
         'native-Am386-fight-Round1-intro.png','native-Am386-round-ready-VEM.png',
         'native-Am386-player-Up-held.png','native-Am386-after-move-attack-red-frame.png',
         'native-Am386-combat-timer89-first-attack.png','native-Am386-combat-timer88.png',
         'native-Am386-combat-Quico-kick.png','native-Am386-after-recovery-wait.png']
files += [f'control-response-{x}.json' for x in requests]
out = {'UTC': datetime.datetime.now(datetime.timezone.utc).isoformat(), 'UID': UID,
       'CPU': 'Am386DX40', 'native_display': '640x480,8bpp,1plane; game window400x300',
       'original_game_SHA256': 'bf3a9f361ea506056a189fc3f453bc5a9a9de08a6f1af4c53f57151e6792bee8',
       'visual_observations': {
           'menu_and_complete_character_selector': True,
           'actual_Chaves_versus_Quico_fight_stage_HUD': True,
           'Up_after_VEM_visibly_airborne_player': True,
           'native_timer_progression': [90,89,88,87],
           'opponent_attacks_collision_and_player_knockdown_visible': True,
           'red_frame_transient_next_capture_restored_stage': True,
           'V_and_C_sent_but_unambiguous_player_attack_not_claimed': True,
           'full_round_or_match_completed': False},
       'user_control_positive': True, 'attack_observed': False,
       'attack_observed_scope': 'No unambiguous player attack certified; opponent attacks are visible.',
       'input_requests': responses, 'observed_MessageBox_indices_in_post_fight_snapshot': dialogs,
       'snapshot_record_count': snap['metadata']['records'], 'snapshot_dropped': 0,
       'no_whole_run_error_absence_claim': True, 'window_visible': False,
       'new_Windows_optimizations': 0, 'ISO_modified': False,
       'files': {f: hashlib.sha256((C/f).read_bytes()).hexdigest() for f in files}}
dest = C / 'native-Am386-gameplay-observed.json'
with dest.open('x', encoding='utf-8') as f:
    json.dump(out, f, indent=2, ensure_ascii=False)
print('Am386 menu, selector, jump and live combat sealed; player attack/full round not claimed.')
