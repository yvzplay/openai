import random
import json
import math


def poisson_random(lam):
    if lam <= 0:
        return 0
    L = math.exp(-min(lam, 20))
    k = 0
    p = 1.0
    while p > L:
        k += 1
        p *= random.random()
    return k - 1


FORMATION_POSITIONS = {
    '4-4-2':   ['GK', 'RB', 'CB1', 'CB2', 'LB', 'RM', 'CM1', 'CM2', 'LM', 'ST1', 'ST2'],
    '4-3-3':   ['GK', 'RB', 'CB1', 'CB2', 'LB', 'CM1', 'CDM', 'CM2', 'RW', 'ST', 'LW'],
    '4-2-3-1': ['GK', 'RB', 'CB1', 'CB2', 'LB', 'CDM1', 'CDM2', 'CAM1', 'CAM2', 'CAM3', 'ST'],
    '3-5-2':   ['GK', 'CB1', 'CB2', 'CB3', 'RWB', 'CM1', 'CDM', 'CM2', 'LWB', 'ST1', 'ST2'],
    '5-3-2':   ['GK', 'RWB', 'CB1', 'CB2', 'CB3', 'LWB', 'CM1', 'CM2', 'CM3', 'ST1', 'ST2'],
    '4-1-4-1': ['GK', 'RB', 'CB1', 'CB2', 'LB', 'CDM', 'RM', 'CM1', 'CM2', 'LM', 'ST'],
}

SLOT_TO_POSITION = {
    'GK': 'GK',
    'CB': 'CB', 'CB1': 'CB', 'CB2': 'CB', 'CB3': 'CB',
    'LB': 'LB', 'RB': 'RB', 'LWB': 'LB', 'RWB': 'RB',
    'CDM': 'CDM', 'CDM1': 'CDM', 'CDM2': 'CDM',
    'CM': 'CM', 'CM1': 'CM', 'CM2': 'CM', 'CM3': 'CM',
    'RM': 'CM', 'LM': 'CM',
    'CAM': 'CAM', 'CAM1': 'CAM', 'CAM2': 'CAM', 'CAM3': 'CAM',
    'LW': 'LW', 'RW': 'RW',
    'ST': 'ST', 'ST1': 'ST', 'ST2': 'ST',
}

# Pitch layout percentages for CSS positioning (top%, left%)
FORMATION_LAYOUTS = {
    '4-4-2': {
        'GK':  {'top': '88%', 'left': '50%'},
        'RB':  {'top': '72%', 'left': '85%'},
        'CB1': {'top': '72%', 'left': '62%'},
        'CB2': {'top': '72%', 'left': '38%'},
        'LB':  {'top': '72%', 'left': '15%'},
        'RM':  {'top': '50%', 'left': '85%'},
        'CM1': {'top': '50%', 'left': '62%'},
        'CM2': {'top': '50%', 'left': '38%'},
        'LM':  {'top': '50%', 'left': '15%'},
        'ST1': {'top': '20%', 'left': '62%'},
        'ST2': {'top': '20%', 'left': '38%'},
    },
    '4-3-3': {
        'GK':  {'top': '88%', 'left': '50%'},
        'RB':  {'top': '72%', 'left': '85%'},
        'CB1': {'top': '72%', 'left': '62%'},
        'CB2': {'top': '72%', 'left': '38%'},
        'LB':  {'top': '72%', 'left': '15%'},
        'CM1': {'top': '50%', 'left': '72%'},
        'CDM': {'top': '55%', 'left': '50%'},
        'CM2': {'top': '50%', 'left': '28%'},
        'RW':  {'top': '18%', 'left': '82%'},
        'ST':  {'top': '12%', 'left': '50%'},
        'LW':  {'top': '18%', 'left': '18%'},
    },
    '4-2-3-1': {
        'GK':   {'top': '88%', 'left': '50%'},
        'RB':   {'top': '72%', 'left': '85%'},
        'CB1':  {'top': '72%', 'left': '62%'},
        'CB2':  {'top': '72%', 'left': '38%'},
        'LB':   {'top': '72%', 'left': '15%'},
        'CDM1': {'top': '58%', 'left': '62%'},
        'CDM2': {'top': '58%', 'left': '38%'},
        'CAM1': {'top': '38%', 'left': '78%'},
        'CAM2': {'top': '35%', 'left': '50%'},
        'CAM3': {'top': '38%', 'left': '22%'},
        'ST':   {'top': '12%', 'left': '50%'},
    },
    '3-5-2': {
        'GK':  {'top': '88%', 'left': '50%'},
        'CB1': {'top': '72%', 'left': '70%'},
        'CB2': {'top': '72%', 'left': '50%'},
        'CB3': {'top': '72%', 'left': '30%'},
        'RWB': {'top': '50%', 'left': '88%'},
        'CM1': {'top': '50%', 'left': '68%'},
        'CDM': {'top': '55%', 'left': '50%'},
        'CM2': {'top': '50%', 'left': '32%'},
        'LWB': {'top': '50%', 'left': '12%'},
        'ST1': {'top': '18%', 'left': '63%'},
        'ST2': {'top': '18%', 'left': '37%'},
    },
    '5-3-2': {
        'GK':  {'top': '88%', 'left': '50%'},
        'RWB': {'top': '68%', 'left': '90%'},
        'CB1': {'top': '74%', 'left': '72%'},
        'CB2': {'top': '76%', 'left': '50%'},
        'CB3': {'top': '74%', 'left': '28%'},
        'LWB': {'top': '68%', 'left': '10%'},
        'CM1': {'top': '48%', 'left': '68%'},
        'CM2': {'top': '48%', 'left': '50%'},
        'CM3': {'top': '48%', 'left': '32%'},
        'ST1': {'top': '18%', 'left': '63%'},
        'ST2': {'top': '18%', 'left': '37%'},
    },
    '4-1-4-1': {
        'GK':  {'top': '88%', 'left': '50%'},
        'RB':  {'top': '72%', 'left': '85%'},
        'CB1': {'top': '72%', 'left': '62%'},
        'CB2': {'top': '72%', 'left': '38%'},
        'LB':  {'top': '72%', 'left': '15%'},
        'CDM': {'top': '60%', 'left': '50%'},
        'RM':  {'top': '42%', 'left': '85%'},
        'CM1': {'top': '42%', 'left': '63%'},
        'CM2': {'top': '42%', 'left': '37%'},
        'LM':  {'top': '42%', 'left': '15%'},
        'ST':  {'top': '12%', 'left': '50%'},
    },
}


def get_formation_positions(formation):
    return FORMATION_POSITIONS.get(formation, FORMATION_POSITIONS['4-3-3'])


def get_formation_layout(formation):
    return FORMATION_LAYOUTS.get(formation, FORMATION_LAYOUTS['4-3-3'])


def get_slot_position_type(slot):
    return SLOT_TO_POSITION.get(slot, 'CM')


def calculate_team_strength(team, tactic_obj, all_players):
    lineup = {}
    if tactic_obj and tactic_obj.lineup_json:
        try:
            raw = json.loads(tactic_obj.lineup_json)
            lineup = {k: int(v) for k, v in raw.items() if v}
        except Exception:
            lineup = {}

    player_dict = {p.id: p for p in all_players if p.team_id == team.id}

    lineup_players = []
    for slot, pid in lineup.items():
        if pid in player_dict:
            p = player_dict[pid]
            if not p.is_injured and p.fitness > 20:
                lineup_players.append(p)

    if len(lineup_players) < 8:
        available = [p for p in all_players if p.team_id == team.id and not p.is_injured and p.fitness > 20]
        available.sort(key=lambda x: x.overall, reverse=True)
        lineup_players = available[:11]

    if not lineup_players:
        return 50.0, 50.0

    attack_players = [p for p in lineup_players if p.position in ('ST', 'LW', 'RW', 'CAM')]
    mid_players    = [p for p in lineup_players if p.position in ('CM', 'CDM')]
    def_players    = [p for p in lineup_players if p.position in ('CB', 'LB', 'RB', 'GK')]

    if attack_players:
        atk_score = sum(p.shooting * 0.5 + p.pace * 0.3 + p.dribbling * 0.2 for p in attack_players) / len(attack_players)
    else:
        atk_score = sum(p.overall for p in lineup_players) / len(lineup_players)

    if def_players:
        def_score = sum(p.defending * 0.7 + p.physical * 0.3 for p in def_players) / len(def_players)
    else:
        def_score = sum(p.overall for p in lineup_players) / len(lineup_players)

    mid_score = sum(p.passing * 0.5 + p.defending * 0.5 for p in mid_players) / len(mid_players) if mid_players else 62.0

    team_attack = atk_score * 0.6 + mid_score * 0.4
    team_defense = def_score * 0.7 + mid_score * 0.3

    if tactic_obj:
        mentality = tactic_obj.mentality
        if mentality in ('Çok Hücumcu', 'Very Attacking'):
            team_attack *= 1.15; team_defense *= 0.90
        elif mentality in ('Hücumcu', 'Attacking'):
            team_attack *= 1.08; team_defense *= 0.95
        elif mentality in ('Savunmacı', 'Defensive'):
            team_attack *= 0.93; team_defense *= 1.08
        elif mentality in ('Çok Savunmacı', 'Very Defensive'):
            team_attack *= 0.87; team_defense *= 1.15

        pressing = tactic_obj.pressing
        if pressing in ('Yüksek', 'High'):
            team_defense *= 1.05; team_attack *= 1.03
        elif pressing in ('Çok Yüksek', 'Very High'):
            team_defense *= 1.10; team_attack *= 1.06

    avg_morale   = sum(p.morale for p in lineup_players) / len(lineup_players)
    avg_fitness  = sum(p.fitness for p in lineup_players) / len(lineup_players)
    morale_f  = 0.85 + (avg_morale / 100) * 0.30
    fitness_f = 0.80 + (avg_fitness / 100) * 0.20

    return team_attack * morale_f * fitness_f, team_defense * morale_f * fitness_f


def simulate_match(home_team, away_team, home_tactic, away_tactic, all_players):
    home_atk, home_def = calculate_team_strength(home_team, home_tactic, all_players)
    away_atk, away_def = calculate_team_strength(away_team, away_tactic, all_players)

    home_atk *= 1.12
    home_def *= 1.05

    home_xg = max(0.5, (home_atk / max(away_def, 1)) * 1.10)
    away_xg = max(0.3, (away_atk / max(home_def, 1)) * 0.85)

    home_xg = min(home_xg, 5.0)
    away_xg = min(away_xg, 4.0)

    home_goals = min(poisson_random(home_xg), 8)
    away_goals = min(poisson_random(away_xg), 8)

    events = generate_match_events(home_team, away_team, home_goals, away_goals, all_players)
    return home_goals, away_goals, events


def generate_match_events(home_team, away_team, home_goals, away_goals, all_players):
    events = []
    total_goals = home_goals + away_goals

    home_players = [p for p in all_players if p.team_id == home_team.id]
    away_players = [p for p in all_players if p.team_id == away_team.id]

    home_attackers = sorted(
        [p for p in home_players if p.position in ('ST', 'LW', 'RW', 'CAM', 'CM')],
        key=lambda x: x.shooting, reverse=True
    )
    away_attackers = sorted(
        [p for p in away_players if p.position in ('ST', 'LW', 'RW', 'CAM', 'CM')],
        key=lambda x: x.shooting, reverse=True
    )

    if total_goals > 0:
        goal_minutes = sorted(random.sample(range(1, 96), min(total_goals, 9)))
    else:
        goal_minutes = []

    home_count = 0
    away_count = 0

    for minute in goal_minutes:
        if home_count < home_goals:
            scorer = _pick_scorer(home_attackers)
            assister = _pick_assister(home_players, scorer)
            events.append({
                'type': 'goal',
                'minute': minute,
                'team': 'home',
                'team_name': home_team.name,
                'player': scorer.name if scorer else home_team.name,
                'assist': assister.name if assister else None,
                'scorer_id': scorer.id if scorer else None,
                'assister_id': assister.id if assister else None,
            })
            home_count += 1
        else:
            scorer = _pick_scorer(away_attackers)
            assister = _pick_assister(away_players, scorer)
            events.append({
                'type': 'goal',
                'minute': minute,
                'team': 'away',
                'team_name': away_team.name,
                'player': scorer.name if scorer else away_team.name,
                'assist': assister.name if assister else None,
                'scorer_id': scorer.id if scorer else None,
                'assister_id': assister.id if assister else None,
            })
            away_count += 1

    for _ in range(random.randint(2, 5)):
        minute = random.randint(10, 90)
        side = random.choice(['home', 'away'])
        pool = home_players if side == 'home' else away_players
        team_name = home_team.name if side == 'home' else away_team.name
        if pool:
            p = random.choice(pool[:20])
            events.append({
                'type': 'yellow',
                'minute': minute,
                'team': side,
                'team_name': team_name,
                'player': p.name,
                'player_id': p.id,
            })

    if random.random() < 0.10:
        minute = random.randint(30, 90)
        side = random.choice(['home', 'away'])
        pool = home_players if side == 'home' else away_players
        team_name = home_team.name if side == 'home' else away_team.name
        if pool:
            p = random.choice(pool[:18])
            events.append({
                'type': 'red',
                'minute': minute,
                'team': side,
                'team_name': team_name,
                'player': p.name,
                'player_id': p.id,
            })

    for side, team_obj, pool in [('home', home_team, home_players), ('away', away_team, away_players)]:
        for i in range(3):
            minute = random.randint(55 + i * 10, 65 + i * 10)
            if len(pool) > 11:
                out_p = random.choice(pool[:11])
                in_p  = random.choice(pool[11:min(18, len(pool))])
                events.append({
                    'type': 'substitution',
                    'minute': minute,
                    'team': side,
                    'team_name': team_obj.name,
                    'player_out': out_p.name,
                    'player_in': in_p.name,
                })

    events.sort(key=lambda x: x['minute'])
    return events


def _pick_scorer(attackers):
    if not attackers:
        return None
    pool = attackers[:min(7, len(attackers))]
    weights = [max(1, p.shooting + random.randint(-10, 10)) for p in pool]
    return random.choices(pool, weights=weights)[0]


def _pick_assister(team_players, scorer):
    pool = [p for p in team_players if p.position in ('CAM', 'CM', 'LW', 'RW', 'ST', 'CDM')
            and (not scorer or p.id != scorer.id)]
    if not pool:
        return None
    return random.choice(pool[:10])


def update_player_stats_after_match(events, player_dict):
    for event in events:
        if event['type'] == 'goal':
            sid = event.get('scorer_id')
            aid = event.get('assister_id')
            if sid and sid in player_dict:
                player_dict[sid].goals += 1
                player_dict[sid].appearances += 1
            if aid and aid in player_dict:
                player_dict[aid].assists += 1
        elif event['type'] == 'yellow':
            pid = event.get('player_id')
            if pid and pid in player_dict:
                player_dict[pid].yellow_cards += 1
        elif event['type'] == 'red':
            pid = event.get('player_id')
            if pid and pid in player_dict:
                player_dict[pid].red_cards += 1


def update_fitness_morale(team_id, all_players, result):
    for p in all_players:
        if p.team_id != team_id:
            continue
        p.fitness = max(20, p.fitness - random.randint(8, 15))
        if result == 'win':
            p.morale = min(100, p.morale + random.randint(3, 8))
        elif result == 'draw':
            p.morale = max(10, min(100, p.morale + random.randint(-2, 3)))
        else:
            p.morale = max(10, p.morale - random.randint(3, 8))


def recover_fitness(team_id, all_players):
    for p in all_players:
        if p.team_id != team_id:
            continue
        if p.is_injured:
            p.injury_weeks = max(0, p.injury_weeks - 1)
            if p.injury_weeks == 0:
                p.is_injured = False
                p.fitness = 60
        else:
            p.fitness = min(100, p.fitness + random.randint(10, 18))


def maybe_injure_players(team_id, all_players):
    for p in all_players:
        if p.team_id != team_id or p.is_injured:
            continue
        if random.random() < 0.05:
            p.is_injured = True
            p.injury_weeks = random.randint(1, 4)
            p.fitness = 0


def get_best_lineup(team_id, formation, all_players):
    slots = get_formation_positions(formation)
    lineup = {}
    used = set()

    available = sorted(
        [p for p in all_players if p.team_id == team_id and not p.is_injured and p.fitness > 20],
        key=lambda x: x.overall,
        reverse=True,
    )

    FALLBACKS = {
        'GK':  ['GK'],
        'CB':  ['CB', 'CDM'],
        'LB':  ['LB', 'CB', 'RB'],
        'RB':  ['RB', 'CB', 'LB'],
        'CDM': ['CDM', 'CM'],
        'CM':  ['CM', 'CDM', 'CAM'],
        'CAM': ['CAM', 'CM', 'LW', 'RW'],
        'LW':  ['LW', 'CAM', 'ST', 'RW'],
        'RW':  ['RW', 'CAM', 'ST', 'LW'],
        'ST':  ['ST', 'LW', 'RW', 'CAM'],
    }

    for slot in slots:
        pos_type = get_slot_position_type(slot)
        chosen = None
        for fallback_pos in FALLBACKS.get(pos_type, [pos_type, 'CM']):
            candidates = [p for p in available if p.position == fallback_pos and p.id not in used]
            if candidates:
                chosen = candidates[0]
                break

        if not chosen:
            remaining = [p for p in available if p.id not in used]
            if remaining:
                chosen = remaining[0]

        if chosen:
            lineup[slot] = chosen.id
            used.add(chosen.id)

    return lineup
