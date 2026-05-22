import json
import random
import time
from datetime import datetime
from io import StringIO

from flask import Flask, render_template, request, redirect, url_for, flash, jsonify, Response

from models import (
    db, Team, Player, Tactic, Match, GameState, Transfer, calculate_overall
)
from initial_data import get_initial_data, generate_fixtures, get_free_agents
from game_engine import (
    simulate_match, update_player_stats_after_match, update_fitness_morale,
    recover_fitness, maybe_injure_players, get_best_lineup,
    get_formation_positions, get_formation_layout, FORMATION_POSITIONS, FORMATION_LAYOUTS,
)
from match_engine import MatchSimulator

app = Flask(__name__)
app.config['SECRET_KEY'] = 'sl-manager-2024-secret'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///game.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)


# ─── HELPERS ────────────────────────────────────────────────────────────────────

def format_money(amount):
    if amount is None:
        return '€0'
    if amount >= 1_000_000:
        return f'€{amount / 1_000_000:.1f}M'
    if amount >= 1_000:
        return f'€{amount / 1_000:.0f}K'
    return f'€{int(amount)}'


app.jinja_env.globals['format_money'] = format_money


def get_state():
    return GameState.query.first()


def get_player_team():
    state = get_state()
    if state and state.player_team_id:
        return Team.query.get(state.player_team_id)
    return None


def sorted_standings():
    teams = Team.query.all()
    teams.sort(key=lambda t: (-t.points, -(t.goals_for - t.goals_against), -t.goals_for))
    return teams


def _build_form_data():
    """Build form (last 5 results) for each team."""
    all_matches = Match.query.filter_by(played=True).order_by(Match.round_number).all()
    form = {}
    for m in all_matches:
        for tid, is_home in [(m.home_team_id, True), (m.away_team_id, False)]:
            if tid not in form:
                form[tid] = []
            hs, as_ = m.home_score, m.away_score
            if is_home:
                result = 'W' if hs > as_ else ('D' if hs == as_ else 'L')
            else:
                result = 'W' if as_ > hs else ('D' if as_ == hs else 'L')
            form[tid].append(result)
    return form


def _transfer_window_open(current_round):
    return current_round <= 3 or current_round == 10


def _init_game(selected_team_name):
    """Initialise a fresh game with the given team name selected."""
    data = get_initial_data()

    # Create teams
    team_objs = {}
    for td in data['teams']:
        t = Team(
            name=td['name'],
            short_name=td['short_name'],
            primary_color=td['primary_color'],
            secondary_color=td['secondary_color'],
            stadium=td['stadium'],
            city=td['city'],
            reputation=td['reputation'],
            transfer_budget=td['transfer_budget'],
            wage_budget=td['wage_budget'],
            current_wages=0,
            is_player_team=(td['name'] == selected_team_name),
        )
        db.session.add(t)
        team_objs[td['name']] = t

    db.session.flush()

    # Create players
    for team_name, players_data in data['players_by_team'].items():
        t = team_objs[team_name]
        for pd in players_data:
            overall = calculate_overall(
                pd['position'], pd['pace'], pd['shooting'], pd['passing'],
                pd['dribbling'], pd['defending'], pd['physical'],
            )
            p = Player(
                name=pd['name'],
                age=pd['age'],
                nationality=pd['nationality'],
                position=pd['position'],
                team_id=t.id,
                pace=pd['pace'], shooting=pd['shooting'], passing=pd['passing'],
                dribbling=pd['dribbling'], defending=pd['defending'], physical=pd['physical'],
                potential=pd.get('potential', min(99, overall + 5)),
                market_value=pd['market_value'],
                salary=pd['salary'],
                contract_years=pd['contract_years'],
                morale=random.randint(68, 85),
                fitness=random.randint(80, 100),
            )
            db.session.add(p)
            t.current_wages += pd['salary']

    # Free agents (team_id = None)
    for pd in get_free_agents():
        p = Player(
            name=pd['name'],
            age=pd['age'],
            nationality=pd['nationality'],
            position=pd['position'],
            team_id=None,
            pace=pd['pace'], shooting=pd['shooting'], passing=pd['passing'],
            dribbling=pd['dribbling'], defending=pd['defending'], physical=pd['physical'],
            potential=pd.get('potential', 70),
            market_value=0,
            salary=pd['salary'],
            contract_years=1,
            morale=70, fitness=95,
        )
        db.session.add(p)

    db.session.flush()

    # Create default tactics & auto-lineup for each team
    all_players = Player.query.all()
    for tname, t in team_objs.items():
        tactic = Tactic(
            team_id=t.id,
            formation='4-3-3',
            mentality='Dengeli',
            pressing='Orta',
            width='Normal',
            tempo='Normal',
        )
        db.session.add(tactic)
        db.session.flush()
        lineup = get_best_lineup(t.id, '4-3-3', all_players)
        tactic.lineup_json = json.dumps(lineup)

    # Generate fixtures
    team_ids = [t.id for t in team_objs.values()]
    rounds = generate_fixtures(team_ids)
    for round_num, matches in enumerate(rounds, start=1):
        for home_id, away_id in matches:
            m = Match(
                home_team_id=home_id,
                away_team_id=away_id,
                round_number=round_num,
                season=1,
                played=False,
                events_json='[]',
            )
            db.session.add(m)

    # Game state
    player_team = team_objs[selected_team_name]
    state = GameState(
        current_round=1,
        season=1,
        player_team_id=player_team.id,
        game_started=True,
        transfer_window_open=True,
    )
    db.session.add(state)
    db.session.commit()


# ─── ROUTES ─────────────────────────────────────────────────────────────────────

@app.route('/')
def index():
    state = get_state()
    if not state or not state.game_started:
        return redirect(url_for('start'))
    return redirect(url_for('dashboard'))


@app.route('/start', methods=['GET', 'POST'])
def start():
    if request.method == 'POST':
        team_name = request.form.get('team_name', '').strip()
        if not team_name:
            flash('Lütfen bir takım seçin.', 'error')
            return redirect(url_for('start'))

        # Wipe existing game
        db.session.query(Transfer).delete()
        db.session.query(Match).delete()
        db.session.query(Tactic).delete()
        db.session.query(GameState).delete()
        db.session.query(Player).delete()
        db.session.query(Team).delete()
        db.session.commit()

        _init_game(team_name)
        flash(f'Hoş geldiniz! {team_name} ile başarılar!', 'success')
        return redirect(url_for('dashboard'))

    # Display team list from initial data (without DB dependency)
    data = get_initial_data()
    state = get_state()

    # Build lightweight team objects for template
    teams_for_display = []
    for td in data['teams']:
        class _T:
            pass
        t = _T()
        t.id = 0  # unused on this page
        t.name = td['name']
        t.short_name = td['short_name']
        t.primary_color = td['primary_color']
        t.secondary_color = td['secondary_color']
        t.stadium = td['stadium']
        t.city = td['city']
        t.reputation = td['reputation']
        t.transfer_budget = td['transfer_budget']
        teams_for_display.append(t)

    return render_template('start.html', teams=teams_for_display, state=state)


@app.route('/dashboard')
def dashboard():
    state = get_state()
    if not state or not state.game_started:
        return redirect(url_for('start'))

    player_team = get_player_team()
    standings = sorted_standings()
    league_position = next((i + 1 for i, t in enumerate(standings) if t.id == player_team.id), '?')

    # Next unplayed match for player team
    next_match = (
        Match.query
        .filter_by(played=False, round_number=state.current_round)
        .filter(
            (Match.home_team_id == player_team.id) | (Match.away_team_id == player_team.id)
        )
        .first()
    )

    # Recent results (last 5 played involving player team or any team)
    recent_results = (
        Match.query
        .filter_by(played=True)
        .filter(
            (Match.home_team_id == player_team.id) | (Match.away_team_id == player_team.id)
        )
        .order_by(Match.round_number.desc())
        .limit(5)
        .all()
    )

    return render_template(
        'dashboard.html',
        state=state,
        player_team=player_team,
        standings=standings,
        league_position=league_position,
        next_match=next_match,
        recent_results=recent_results,
    )


@app.route('/squad')
def squad():
    state = get_state()
    if not state or not state.game_started:
        return redirect(url_for('start'))

    player_team = get_player_team()
    players = Player.query.filter_by(team_id=player_team.id).all()
    players.sort(key=lambda p: p.overall, reverse=True)

    return render_template('squad.html', state=state, player_team=player_team, players=players)


@app.route('/squad/toggle-list/<int:player_id>', methods=['POST'])
def toggle_transfer_list(player_id):
    player = Player.query.get_or_404(player_id)
    player_team = get_player_team()
    if player.team_id != player_team.id:
        flash('Bu oyuncu sizin kadronuzda değil.', 'error')
        return redirect(url_for('squad'))

    player.on_transfer_list = not player.on_transfer_list
    db.session.commit()
    status = 'transfer listesine eklendi' if player.on_transfer_list else 'transfer listesinden çıkarıldı'
    flash(f'{player.name} {status}.', 'success')
    return redirect(request.referrer or url_for('squad'))


@app.route('/tactics')
def tactics():
    state = get_state()
    if not state or not state.game_started:
        return redirect(url_for('start'))

    player_team = get_player_team()
    tactic = Tactic.query.filter_by(team_id=player_team.id).first()
    if not tactic:
        tactic = Tactic(team_id=player_team.id, formation='4-3-3', mentality='Dengeli',
                        pressing='Orta', width='Normal', tempo='Normal', lineup_json='{}')
        db.session.add(tactic)
        db.session.commit()

    players = Player.query.filter_by(team_id=player_team.id).all()
    players.sort(key=lambda p: p.overall, reverse=True)

    # Group by position for sidebar
    pos_order = ['GK', 'CB', 'LB', 'RB', 'CDM', 'CM', 'CAM', 'LW', 'RW', 'ST']
    players_by_position = {}
    for pos in pos_order:
        group = [p for p in players if p.position == pos]
        if group:
            players_by_position[pos] = group

    # Current lineup
    try:
        lineup = {k: int(v) for k, v in json.loads(tactic.lineup_json).items() if v}
    except Exception:
        lineup = {}

    # Player map for pitch display
    player_map = {p.id: p for p in players}

    # Slots for current formation
    formation_slots = get_formation_positions(tactic.formation)

    players_json = json.dumps([{
        'id': p.id, 'name': p.name, 'position': p.position,
        'overall': p.overall, 'is_injured': p.is_injured,
        'nationality': p.nationality, 'age': p.age,
    } for p in players])

    formations = list(FORMATION_POSITIONS.keys())

    return render_template(
        'tactics.html',
        state=state,
        player_team=player_team,
        tactic=tactic,
        players_by_position=players_by_position,
        player_map=player_map,
        lineup=lineup,
        formation_slots=formation_slots,
        formations=formations,
        players_json=players_json,
        lineup_json=json.dumps({k: v for k, v in lineup.items()}),
        formation_layouts=json.dumps(FORMATION_LAYOUTS),
    )


@app.route('/tactics/save', methods=['POST'])
def save_tactics():
    player_team = get_player_team()
    tactic = Tactic.query.filter_by(team_id=player_team.id).first()
    if not tactic:
        tactic = Tactic(team_id=player_team.id)
        db.session.add(tactic)

    tactic.formation = request.form.get('formation', '4-3-3')
    tactic.mentality = request.form.get('mentality', 'Dengeli')
    tactic.pressing  = request.form.get('pressing', 'Orta')
    tactic.width     = request.form.get('width', 'Normal')
    tactic.tempo     = request.form.get('tempo', 'Normal')

    # Collect lineup from form
    slots = get_formation_positions(tactic.formation)
    lineup = {}
    for slot in slots:
        val = request.form.get(f'lineup_{slot}', '').strip()
        if val:
            lineup[slot] = int(val)

    tactic.lineup_json = json.dumps(lineup)
    db.session.commit()
    flash('Taktik kaydedildi!', 'success')
    return redirect(url_for('tactics'))


@app.route('/tactics/auto-lineup')
def auto_lineup():
    player_team = get_player_team()
    tactic = Tactic.query.filter_by(team_id=player_team.id).first()
    formation = tactic.formation if tactic else '4-3-3'
    all_players = Player.query.all()
    lineup = get_best_lineup(player_team.id, formation, all_players)
    return jsonify({'lineup': lineup})


@app.route('/transfers')
def transfers():
    state = get_state()
    if not state or not state.game_started:
        return redirect(url_for('start'))

    player_team = get_player_team()
    window_open = _transfer_window_open(state.current_round)

    # Players on transfer list (from other teams)
    market_players = (
        Player.query
        .filter_by(on_transfer_list=True)
        .filter(Player.team_id != player_team.id)
        .filter(Player.team_id.isnot(None))
        .order_by(Player.market_value.desc())
        .all()
    )

    # Free agents
    free_agents = (
        Player.query
        .filter(Player.team_id.is_(None))
        .order_by(Player.market_value.desc())
        .all()
    )

    # My listed players
    my_listed = Player.query.filter_by(team_id=player_team.id, on_transfer_list=True).all()

    # Transfer history involving player team
    history = (
        Transfer.query
        .filter(
            (Transfer.from_team_id == player_team.id) | (Transfer.to_team_id == player_team.id)
        )
        .order_by(Transfer.id.desc())
        .limit(20)
        .all()
    )

    return render_template(
        'transfers.html',
        state=state,
        player_team=player_team,
        transfer_window_open=window_open,
        market_players=market_players,
        free_agents=free_agents,
        my_listed_players=my_listed,
        transfer_history=history,
    )


@app.route('/transfers/buy/<int:player_id>', methods=['POST'])
def buy_player(player_id):
    state = get_state()
    player_team = get_player_team()

    if not _transfer_window_open(state.current_round):
        flash('Transfer penceresi kapalı.', 'error')
        return redirect(url_for('transfers'))

    player = Player.query.get_or_404(player_id)
    if player.team_id == player_team.id:
        flash('Bu oyuncu zaten kadronuzda.', 'error')
        return redirect(url_for('transfers'))

    fee = player.market_value
    if fee > player_team.transfer_budget:
        flash(f'Yeterli bütçe yok! Gerekli: {format_money(fee)}, Mevcut: {format_money(player_team.transfer_budget)}', 'error')
        return redirect(url_for('transfers'))

    if player.salary + player_team.current_wages > player_team.wage_budget:
        flash('Ücret limitiniz aşılıyor!', 'error')
        return redirect(url_for('transfers'))

    # Process transfer
    old_team_id = player.team_id
    if old_team_id:
        old_team = Team.query.get(old_team_id)
        if old_team:
            old_team.transfer_budget += fee
            old_team.current_wages -= player.salary

    player_team.transfer_budget -= fee
    player_team.current_wages += player.salary

    player.team_id = player_team.id
    player.on_transfer_list = False
    player.morale = min(100, player.morale + 10)

    tr = Transfer(
        player_id=player.id,
        from_team_id=old_team_id,
        to_team_id=player_team.id,
        fee=fee,
        transfer_type='transfer' if old_team_id else 'free',
        date_str=f'Sezon {state.season}, Hafta {state.current_round}',
    )
    db.session.add(tr)
    db.session.commit()

    fee_str = format_money(fee) if old_team_id else 'Serbest'
    flash(f'{player.name} {fee_str} bedelle kadronuza katıldı!', 'success')
    return redirect(url_for('transfers'))


@app.route('/fixtures')
def fixtures():
    state = get_state()
    if not state or not state.game_started:
        return redirect(url_for('start'))

    player_team = get_player_team()
    all_matches = Match.query.order_by(Match.round_number).all()

    fixtures_by_round = {}
    for m in all_matches:
        fixtures_by_round.setdefault(m.round_number, []).append(m)

    return render_template(
        'fixtures.html',
        state=state,
        player_team=player_team,
        fixtures_by_round=fixtures_by_round,
    )


@app.route('/league')
def league():
    state = get_state()
    if not state or not state.game_started:
        return redirect(url_for('start'))

    player_team = get_player_team()
    standings = sorted_standings()
    form_data = _build_form_data()

    top_scorers = (
        Player.query
        .filter(Player.team_id.isnot(None))
        .order_by(Player.goals.desc())
        .limit(10).all()
    )
    top_assists = (
        Player.query
        .filter(Player.team_id.isnot(None))
        .order_by(Player.assists.desc())
        .limit(10).all()
    )

    return render_template(
        'league.html',
        state=state,
        player_team=player_team,
        standings=standings,
        form_data=form_data,
        top_scorers=top_scorers,
        top_assists=top_assists,
    )


@app.route('/player/<int:player_id>')
def player_detail(player_id):
    state = get_state()
    player_team = get_player_team()
    player = Player.query.get_or_404(player_id)
    return render_template(
        'player_detail.html',
        state=state,
        player_team=player_team,
        player=player,
    )


@app.route('/match/play', methods=['POST'])
def play_match():
    state = get_state()
    if not state or not state.game_started:
        return redirect(url_for('start'))

    player_team = get_player_team()
    all_players = Player.query.all()
    player_dict = {p.id: p for p in all_players}

    # Get all matches for current round
    round_matches = Match.query.filter_by(round_number=state.current_round, played=False).all()
    if not round_matches:
        # Advance round
        state.current_round += 1
        state.transfer_window_open = _transfer_window_open(state.current_round)
        db.session.commit()
        flash(f'{state.current_round - 1}. hafta zaten oynandı. {state.current_round}. haftaya geçildi.', 'info')
        return redirect(url_for('dashboard'))

    player_match = None
    last_match_id = None

    all_tactics = {t.team_id: t for t in Tactic.query.all()}

    for match in round_matches:
        home_team = Team.query.get(match.home_team_id)
        away_team = Team.query.get(match.away_team_id)
        home_tactic = all_tactics.get(match.home_team_id)
        away_tactic = all_tactics.get(match.away_team_id)

        home_goals, away_goals, events = simulate_match(
            home_team, away_team, home_tactic, away_tactic, all_players
        )

        match.home_score = home_goals
        match.away_score = away_goals
        match.played = True
        match.events_json = json.dumps(events)

        # Update team stats
        home_team.played += 1
        away_team.played += 1
        home_team.goals_for += home_goals
        home_team.goals_against += away_goals
        away_team.goals_for += away_goals
        away_team.goals_against += home_goals

        if home_goals > away_goals:
            home_team.won += 1; home_team.points += 3
            away_team.lost += 1
            home_result, away_result = 'win', 'loss'
        elif home_goals < away_goals:
            away_team.won += 1; away_team.points += 3
            home_team.lost += 1
            home_result, away_result = 'loss', 'win'
        else:
            home_team.drawn += 1; home_team.points += 1
            away_team.drawn += 1; away_team.points += 1
            home_result = away_result = 'draw'

        # Update player stats
        update_player_stats_after_match(events, player_dict)

        # Update fitness/morale for both teams
        update_fitness_morale(match.home_team_id, all_players, home_result)
        update_fitness_morale(match.away_team_id, all_players, away_result)

        # Injuries
        maybe_injure_players(match.home_team_id, all_players)
        maybe_injure_players(match.away_team_id, all_players)

        if match.home_team_id == player_team.id or match.away_team_id == player_team.id:
            player_match = match
            last_match_id = match.id

    # Recovery for non-playing teams this round (if they had no match)
    playing_team_ids = set()
    for m in round_matches:
        playing_team_ids.add(m.home_team_id)
        playing_team_ids.add(m.away_team_id)

    all_teams = Team.query.all()
    for t in all_teams:
        if t.id not in playing_team_ids:
            recover_fitness(t.id, all_players)

    # CPU AI: auto-sell if player is on transfer list and there's a buyer
    _cpu_transfer_activity(all_players, all_teams, state)

    # Advance round
    state.current_round += 1
    state.transfer_window_open = _transfer_window_open(state.current_round)

    db.session.commit()

    if last_match_id:
        return redirect(url_for('match_result', match_id=last_match_id))
    return redirect(url_for('dashboard'))


def _cpu_transfer_activity(all_players, all_teams, state):
    """Simple CPU AI: teams may auto-list weak players."""
    if not _transfer_window_open(state.current_round):
        return
    for team in all_teams:
        pt = get_player_team()
        if team.id == pt.id:
            continue
        players = [p for p in all_players if p.team_id == team.id]
        if len(players) > 18:
            # List the weakest 2 players
            sorted_p = sorted(players, key=lambda p: p.overall)
            for p in sorted_p[:2]:
                p.on_transfer_list = True


@app.route('/match/stream/<int:match_id>')
def stream_match(match_id):
    """Server-Sent Events endpoint: stream match minute-by-minute."""
    match = Match.query.get_or_404(match_id)
    home_team = Team.query.get(match.home_team_id)
    away_team = Team.query.get(match.away_team_id)

    all_players = Player.query.all()
    home_tactic = Tactic.query.filter_by(team_id=home_team.id).first()
    away_tactic = Tactic.query.filter_by(team_id=away_team.id).first()

    # Get lineups
    try:
        home_lineup = json.loads(home_tactic.lineup_json) if home_tactic else {}
    except Exception:
        home_lineup = {}
    try:
        away_lineup = json.loads(away_tactic.lineup_json) if away_tactic else {}
    except Exception:
        away_lineup = {}

    # If lineups are empty, generate them
    if not home_lineup:
        home_lineup = get_best_lineup(home_team.id, '4-3-3', all_players)
    if not away_lineup:
        away_lineup = get_best_lineup(away_team.id, '4-3-3', all_players)

    simulator = MatchSimulator(
        match_id=match.id,
        home_team_obj=home_team,
        away_team_obj=away_team,
        home_tactic=home_tactic,
        away_tactic=away_tactic,
        all_players=all_players,
        home_lineup={k: int(v) for k, v in home_lineup.items() if v},
        away_lineup={k: int(v) for k, v in away_lineup.items() if v},
        formation_layouts=FORMATION_LAYOUTS,
    )

    def generate():
        state = simulator.get_initial_state()
        yield f"data: {json.dumps(state.to_dict())}\n\n"

        while state.current_minute < 90:
            state = simulator.simulate_minute(state)
            yield f"data: {json.dumps(state.to_dict())}\n\n"
            time.sleep(0.2)  # ~5 FPS for smooth animation

        # Finished state
        state.match_status = 'finished'
        yield f"data: {json.dumps(state.to_dict())}\n\n"

        # Persist match result
        match.home_score = state.home_score
        match.away_score = state.away_score
        match.played = True

        # Generate event list for storage
        all_events = []
        for event in state.new_events:
            all_events.append({
                'type': event.event_type,
                'minute': event.minute,
                'team': event.team,
                'team_name': event.team_name,
                'player': event.player_name,
                'player_id': event.player_id,
            })
        match.events_json = json.dumps(all_events)

        # Update team stats
        home_team.played += 1
        away_team.played += 1
        home_team.goals_for += state.home_score
        home_team.goals_against += state.away_score
        away_team.goals_for += state.away_score
        away_team.goals_against += state.home_score

        if state.home_score > state.away_score:
            home_team.won += 1
            home_team.points += 3
            away_team.lost += 1
            home_result, away_result = 'win', 'loss'
        elif state.home_score < state.away_score:
            away_team.won += 1
            away_team.points += 3
            home_team.lost += 1
            home_result, away_result = 'loss', 'win'
        else:
            home_team.drawn += 1
            home_team.points += 1
            away_team.drawn += 1
            away_team.points += 1
            home_result = away_result = 'draw'

        # Update player fitness/morale
        update_fitness_morale(match.home_team_id, all_players, home_result)
        update_fitness_morale(match.away_team_id, all_players, away_result)
        maybe_injure_players(match.home_team_id, all_players)
        maybe_injure_players(match.away_team_id, all_players)

        db.session.commit()

    response = Response(generate(), mimetype='text/event-stream')
    response.headers['Cache-Control'] = 'no-cache'
    response.headers['X-Accel-Buffering'] = 'no'
    return response


@app.route('/match/watch/<int:match_id>')
def watch_match_live(match_id):
    """Live match viewer page."""
    state = get_state()
    player_team = get_player_team()
    match = Match.query.get_or_404(match_id)

    return render_template(
        'match_viewer.html',
        state=state,
        player_team=player_team,
        match=match,
    )


@app.route('/match/result/<int:match_id>')
def match_result(match_id):
    state = get_state()
    player_team = get_player_team()
    match = Match.query.get_or_404(match_id)

    try:
        events = json.loads(match.events_json)
    except Exception:
        events = []

    standings = sorted_standings()

    round_matches = Match.query.filter_by(round_number=match.round_number, played=True).all()

    return render_template(
        'match_result.html',
        state=state,
        player_team=player_team,
        match=match,
        events=events,
        standings=standings,
        round_matches=round_matches,
    )


@app.route('/game/reset')
def reset_game():
    db.session.query(Transfer).delete()
    db.session.query(Match).delete()
    db.session.query(Tactic).delete()
    db.session.query(GameState).delete()
    db.session.query(Player).delete()
    db.session.query(Team).delete()
    db.session.commit()
    flash('Oyun sıfırlandı. Yeni takımınızı seçin.', 'info')
    return redirect(url_for('start'))


# ─── ENTRY POINT ────────────────────────────────────────────────────────────────

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True, host='0.0.0.0', port=5000)
