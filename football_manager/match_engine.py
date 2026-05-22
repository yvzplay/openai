"""Event-based, step-by-step match simulation for live visualization."""

import random
import math
import json
from dataclasses import dataclass, asdict
from typing import Dict, List, Optional, Tuple


@dataclass
class BallState:
    x: float  # 0-100
    y: float  # 0-100
    possession: str  # 'home' or 'away'
    possession_player_id: Optional[int] = None


@dataclass
class PlayerPosition:
    player_id: int
    x: float  # 0-100
    y: float  # 0-100
    number: int
    name: str
    position: str
    team: str  # 'home' or 'away'


@dataclass
class MatchEvent:
    minute: int
    event_type: str  # 'pass', 'shot', 'goal', 'yellow', 'red', 'substitution'
    team: str  # 'home' or 'away'
    team_name: str
    player_name: str
    player_id: Optional[int] = None
    target_player_id: Optional[int] = None
    target_player_name: Optional[str] = None
    success: bool = True
    extra: Optional[dict] = None


@dataclass
class MatchState:
    match_id: int
    current_minute: int
    match_status: str  # 'running', 'halftime', 'finished'
    home_team_name: str
    home_team_color: str
    away_team_name: str
    away_team_color: str
    home_score: int
    away_score: int
    ball: BallState
    player_positions: Dict[int, PlayerPosition]
    new_events: List[MatchEvent]
    statistics: dict  # possession %, shots, etc.

    def to_dict(self):
        """Convert to JSON-serializable dict."""
        return {
            'match_id': self.match_id,
            'current_minute': self.current_minute,
            'match_status': self.match_status,
            'home_team': {'name': self.home_team_name, 'color': self.home_team_color},
            'away_team': {'name': self.away_team_name, 'color': self.away_team_color},
            'home_score': self.home_score,
            'away_score': self.away_score,
            'ball': {'x': self.ball.x, 'y': self.ball.y, 'possession': self.ball.possession},
            'player_positions': {
                player_id: {
                    'x': pos.x,
                    'y': pos.y,
                    'number': pos.number,
                    'name': pos.name,
                    'position': pos.position,
                    'team': pos.team,
                }
                for player_id, pos in self.player_positions.items()
            },
            'new_events': [
                {
                    'minute': evt.minute,
                    'type': evt.event_type,
                    'team': evt.team,
                    'team_name': evt.team_name,
                    'player': evt.player_name,
                    'player_id': evt.player_id,
                    'target_player': evt.target_player_name,
                    'target_player_id': evt.target_player_id,
                    'success': evt.success,
                    'extra': evt.extra,
                }
                for evt in self.new_events
            ],
            'statistics': self.statistics,
        }


class MatchSimulator:
    """Step-by-step match simulation for live visualization."""

    def __init__(
        self,
        match_id: int,
        home_team_obj,
        away_team_obj,
        home_tactic,
        away_tactic,
        all_players: List,
        home_lineup: Dict[str, int],  # slot -> player_id
        away_lineup: Dict[str, int],
        formation_layouts: dict,
    ):
        self.match_id = match_id
        self.home_team = home_team_obj
        self.away_team = away_team_obj
        self.home_tactic = home_tactic
        self.away_tactic = away_tactic
        self.all_players = all_players
        self.home_lineup = home_lineup
        self.away_lineup = away_lineup
        self.formation_layouts = formation_layouts
        self.player_dict = {p.id: p for p in all_players}

        # Match context
        self.home_shots = 0
        self.away_shots = 0
        self.home_passes = 0
        self.away_passes = 0
        self.home_possession_count = 0
        self.away_possession_count = 0

        # Pre-calculate team strength for possession bias
        from game_engine import calculate_team_strength
        self.home_atk, self.home_def = calculate_team_strength(
            home_team_obj, home_tactic, all_players
        )
        self.away_atk, self.away_def = calculate_team_strength(
            away_team_obj, away_tactic, all_players
        )
        self.home_atk *= 1.12
        self.home_def *= 1.05

    def get_initial_state(self) -> MatchState:
        """Initialize match state at minute 0."""
        ball = BallState(x=50.0, y=50.0, possession='home')
        player_positions = self._get_player_positions('initial')

        return MatchState(
            match_id=self.match_id,
            current_minute=0,
            match_status='running',
            home_team_name=self.home_team.name,
            home_team_color=self.home_team.primary_color,
            away_team_name=self.away_team.name,
            away_team_color=self.away_team.primary_color,
            home_score=0,
            away_score=0,
            ball=ball,
            player_positions=player_positions,
            new_events=[],
            statistics={
                'possession_home': 50,
                'possession_away': 50,
                'shots_home': 0,
                'shots_away': 0,
                'passes_home': 0,
                'passes_away': 0,
            },
        )

    def _get_player_positions(self, phase: str) -> Dict[int, PlayerPosition]:
        """Get player positions based on formation and current state."""
        positions = {}

        # Home team
        formation = self.home_tactic.formation if self.home_tactic else '4-3-3'
        layout = self.formation_layouts.get(formation, {})

        for slot, player_id in self.home_lineup.items():
            if player_id not in self.player_dict:
                continue
            player = self.player_dict[player_id]
            base_pos = layout.get(slot, {'top': '50%', 'left': '50%'})
            x = float(base_pos['left'].rstrip('%'))
            y = float(base_pos['top'].rstrip('%'))

            # Add movement noise (5% variation)
            x += random.uniform(-5, 5)
            y += random.uniform(-5, 5)
            x = max(5, min(95, x))
            y = max(5, min(95, y))

            positions[player_id] = PlayerPosition(
                player_id=player_id,
                x=x,
                y=y,
                number=player_id % 100,
                name=player.name,
                position=player.position,
                team='home',
            )

        # Away team (flip horizontally)
        formation = self.away_tactic.formation if self.away_tactic else '4-3-3'
        layout = self.formation_layouts.get(formation, {})

        for slot, player_id in self.away_lineup.items():
            if player_id not in self.player_dict:
                continue
            player = self.player_dict[player_id]
            base_pos = layout.get(slot, {'top': '50%', 'left': '50%'})
            x = 100.0 - float(base_pos['left'].rstrip('%'))  # Flip
            y = float(base_pos['top'].rstrip('%'))

            # Add movement noise
            x += random.uniform(-5, 5)
            y += random.uniform(-5, 5)
            x = max(5, min(95, x))
            y = max(5, min(95, y))

            positions[player_id] = PlayerPosition(
                player_id=player_id,
                x=x,
                y=y,
                number=player_id % 100,
                name=player.name,
                position=player.position,
                team='away',
            )

        return positions

    def simulate_minute(self, state: MatchState) -> MatchState:
        """Simulate one minute of match time."""
        state.new_events = []
        state.current_minute += 1

        if state.current_minute > 45:
            state.match_status = 'running'  # After halftime

        if state.current_minute > 90:
            state.match_status = 'finished'
            return state

        # Halftime break
        if state.current_minute == 45:
            state.match_status = 'halftime'
            return state

        # Ball movement and events
        self._simulate_possession(state)
        self._generate_minute_events(state)
        self._update_player_positions(state)
        self._update_statistics(state)

        return state

    def _simulate_possession(self, state: MatchState):
        """Simulate ball possession changes."""
        if state.ball.possession == 'home':
            # Chance to lose possession: based on team strength ratio
            lose_chance = max(0.05, (self.away_def / max(self.home_atk, 1)) * 0.15)
            if random.random() < lose_chance:
                state.ball.possession = 'away'
                self.away_possession_count += 1
            else:
                self.home_possession_count += 1
        else:
            # Away team has possession
            lose_chance = max(0.05, (self.home_def / max(self.away_atk, 1)) * 0.15)
            if random.random() < lose_chance:
                state.ball.possession = 'home'
                self.home_possession_count += 1
            else:
                self.away_possession_count += 1

        # Move ball towards goal or midfield
        team_attacking = 'home' if state.ball.possession == 'home' else 'away'
        target_y = 25.0 if team_attacking == 'home' else 75.0
        state.ball.x += random.uniform(-10, 10)
        state.ball.y += (target_y - state.ball.y) * 0.1 + random.uniform(-5, 5)
        state.ball.x = max(0, min(100, state.ball.x))
        state.ball.y = max(0, min(100, state.ball.y))

    def _generate_minute_events(self, state: MatchState):
        """Generate match events (passes, shots, goals, etc.)."""
        possession_team = 'home' if state.ball.possession == 'home' else 'away'
        lineup = self.home_lineup if possession_team == 'home' else self.away_lineup
        team_obj = self.home_team if possession_team == 'home' else self.away_team

        # High chance of pass
        if random.random() < 0.7:
            passer_slot = random.choice(list(lineup.keys()))
            passer_id = lineup.get(passer_slot)
            if passer_id:
                receiver_id = random.choice(
                    [pid for slot, pid in lineup.items() if pid != passer_id]
                )
                if receiver_id:
                    passer = self.player_dict.get(passer_id)
                    receiver = self.player_dict.get(receiver_id)
                    success = random.random() < 0.85
                    if possession_team == 'home':
                        self.home_passes += 1
                    else:
                        self.away_passes += 1

                    event = MatchEvent(
                        minute=state.current_minute,
                        event_type='pass',
                        team=possession_team,
                        team_name=team_obj.name,
                        player_name=passer.name if passer else 'Unknown',
                        player_id=passer_id,
                        target_player_name=receiver.name if receiver else 'Unknown',
                        target_player_id=receiver_id,
                        success=success,
                    )
                    state.new_events.append(event)

        # Chance of shot
        in_attacking_zone = (state.ball.y < 30 if possession_team == 'home' else state.ball.y > 70)
        if in_attacking_zone and random.random() < 0.15:
            shooter_id = random.choice(list(lineup.values()))
            shooter = self.player_dict.get(shooter_id)
            if possession_team == 'home':
                self.home_shots += 1
            else:
                self.away_shots += 1

                # Goal probability
                xg = 0.08
                is_goal = random.random() < xg
                if is_goal:
                    state.home_score += 1 if possession_team == 'home' else 0
                    state.away_score += 1 if possession_team == 'away' else 0

                event = MatchEvent(
                    minute=state.current_minute,
                    event_type='goal' if is_goal else 'shot',
                    team=possession_team,
                    team_name=team_obj.name,
                    player_name=shooter.name if shooter else 'Unknown',
                    player_id=shooter_id,
                    success=is_goal,
                )
                state.new_events.append(event)

        # Random yellow card
        if random.random() < 0.02:
            player_id = random.choice(list(lineup.values()))
            player = self.player_dict.get(player_id)
            event = MatchEvent(
                minute=state.current_minute,
                event_type='yellow',
                team=possession_team,
                team_name=team_obj.name,
                player_name=player.name if player else 'Unknown',
                player_id=player_id,
            )
            state.new_events.append(event)

    def _update_player_positions(self, state: MatchState):
        """Update player positions based on current state."""
        state.player_positions = self._get_player_positions('running')

    def _update_statistics(self, state: MatchState):
        """Update match statistics."""
        total_possession = self.home_possession_count + self.away_possession_count
        if total_possession > 0:
            home_poss = (self.home_possession_count / total_possession) * 100
            away_poss = 100 - home_poss
        else:
            home_poss = away_poss = 50

        state.statistics = {
            'possession_home': int(home_poss),
            'possession_away': int(away_poss),
            'shots_home': self.home_shots,
            'shots_away': self.away_shots,
            'passes_home': self.home_passes,
            'passes_away': self.away_passes,
        }
