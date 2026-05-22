from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


def calculate_overall(position, pace, shooting, passing, dribbling, defending, physical):
    """Calculate overall rating based on position-specific weights."""
    if position == 'GK':
        return int(defending * 0.65 + physical * 0.20 + pace * 0.15)
    elif position == 'CB':
        return int(defending * 0.60 + physical * 0.25 + pace * 0.15)
    elif position in ('LB', 'RB'):
        return int(defending * 0.40 + pace * 0.30 + physical * 0.15 + passing * 0.15)
    elif position == 'CDM':
        return int(defending * 0.50 + physical * 0.20 + passing * 0.20 + pace * 0.10)
    elif position == 'CM':
        return int(passing * 0.30 + defending * 0.20 + dribbling * 0.20 + pace * 0.15 + physical * 0.15)
    elif position == 'CAM':
        return int(passing * 0.30 + dribbling * 0.30 + shooting * 0.25 + pace * 0.15)
    elif position in ('LW', 'RW'):
        return int(pace * 0.30 + dribbling * 0.30 + shooting * 0.25 + passing * 0.15)
    elif position == 'ST':
        return int(shooting * 0.50 + pace * 0.20 + dribbling * 0.20 + physical * 0.10)
    else:
        return int((pace + shooting + passing + dribbling + defending + physical) / 6)


class Team(db.Model):
    __tablename__ = 'teams'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    short_name = db.Column(db.String(10), nullable=False)
    primary_color = db.Column(db.String(10), default='#333333')
    secondary_color = db.Column(db.String(10), default='#FFFFFF')
    stadium = db.Column(db.String(100), default='')
    city = db.Column(db.String(50), default='')
    reputation = db.Column(db.Integer, default=50)
    transfer_budget = db.Column(db.Float, default=5000000)
    wage_budget = db.Column(db.Float, default=100000)
    current_wages = db.Column(db.Float, default=0)
    is_player_team = db.Column(db.Boolean, default=False)

    # League stats
    played = db.Column(db.Integer, default=0)
    won = db.Column(db.Integer, default=0)
    drawn = db.Column(db.Integer, default=0)
    lost = db.Column(db.Integer, default=0)
    goals_for = db.Column(db.Integer, default=0)
    goals_against = db.Column(db.Integer, default=0)
    points = db.Column(db.Integer, default=0)

    players = db.relationship('Player', backref='team', lazy='dynamic', foreign_keys='Player.team_id')
    tactic = db.relationship('Tactic', backref='team', uselist=False)

    @property
    def goal_difference(self):
        return self.goals_for - self.goals_against

    @property
    def available_wage_budget(self):
        return self.wage_budget - self.current_wages

    def __repr__(self):
        return f'<Team {self.name}>'


class Player(db.Model):
    __tablename__ = 'players'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    age = db.Column(db.Integer, default=25)
    nationality = db.Column(db.String(50), default='Turkey')
    position = db.Column(db.String(5), default='CM')  # GK/CB/LB/RB/CDM/CM/CAM/LW/RW/ST
    team_id = db.Column(db.Integer, db.ForeignKey('teams.id'), nullable=True)

    # Attributes
    pace = db.Column(db.Integer, default=60)
    shooting = db.Column(db.Integer, default=60)
    passing = db.Column(db.Integer, default=60)
    dribbling = db.Column(db.Integer, default=60)
    defending = db.Column(db.Integer, default=60)
    physical = db.Column(db.Integer, default=60)

    potential = db.Column(db.Integer, default=70)
    market_value = db.Column(db.Float, default=1000000)
    salary = db.Column(db.Float, default=10000)  # per week
    contract_years = db.Column(db.Integer, default=2)
    morale = db.Column(db.Integer, default=75)
    fitness = db.Column(db.Integer, default=90)
    is_injured = db.Column(db.Boolean, default=False)
    injury_weeks = db.Column(db.Integer, default=0)
    on_transfer_list = db.Column(db.Boolean, default=False)

    # Season stats
    appearances = db.Column(db.Integer, default=0)
    goals = db.Column(db.Integer, default=0)
    assists = db.Column(db.Integer, default=0)
    yellow_cards = db.Column(db.Integer, default=0)
    red_cards = db.Column(db.Integer, default=0)

    @property
    def overall(self):
        return calculate_overall(
            self.position,
            self.pace, self.shooting, self.passing,
            self.dribbling, self.defending, self.physical
        )

    def __repr__(self):
        return f'<Player {self.name} ({self.position})>'


class Tactic(db.Model):
    __tablename__ = 'tactics'

    id = db.Column(db.Integer, primary_key=True)
    team_id = db.Column(db.Integer, db.ForeignKey('teams.id'), unique=True, nullable=False)
    formation = db.Column(db.String(20), default='4-3-3')
    mentality = db.Column(db.String(20), default='Balanced')
    pressing = db.Column(db.String(20), default='Medium')
    width = db.Column(db.String(20), default='Normal')
    tempo = db.Column(db.String(20), default='Normal')
    lineup_json = db.Column(db.Text, default='{}')

    def __repr__(self):
        return f'<Tactic {self.formation} for team {self.team_id}>'


class Match(db.Model):
    __tablename__ = 'matches'

    id = db.Column(db.Integer, primary_key=True)
    home_team_id = db.Column(db.Integer, db.ForeignKey('teams.id'), nullable=False)
    away_team_id = db.Column(db.Integer, db.ForeignKey('teams.id'), nullable=False)
    home_score = db.Column(db.Integer, nullable=True)
    away_score = db.Column(db.Integer, nullable=True)
    round_number = db.Column(db.Integer, nullable=False)
    season = db.Column(db.Integer, default=1)
    played = db.Column(db.Boolean, default=False)
    events_json = db.Column(db.Text, default='[]')

    home_team = db.relationship('Team', foreign_keys=[home_team_id])
    away_team = db.relationship('Team', foreign_keys=[away_team_id])

    def __repr__(self):
        return f'<Match R{self.round_number}: {self.home_team_id} vs {self.away_team_id}>'


class GameState(db.Model):
    __tablename__ = 'game_state'

    id = db.Column(db.Integer, primary_key=True)
    current_round = db.Column(db.Integer, default=1)
    season = db.Column(db.Integer, default=1)
    player_team_id = db.Column(db.Integer, nullable=True)
    game_started = db.Column(db.Boolean, default=False)
    transfer_window_open = db.Column(db.Boolean, default=True)

    def __repr__(self):
        return f'<GameState round={self.current_round} season={self.season}>'


class Transfer(db.Model):
    __tablename__ = 'transfers'

    id = db.Column(db.Integer, primary_key=True)
    player_id = db.Column(db.Integer, db.ForeignKey('players.id'), nullable=False)
    from_team_id = db.Column(db.Integer, nullable=True)
    to_team_id = db.Column(db.Integer, nullable=True)
    fee = db.Column(db.Float, default=0)
    transfer_type = db.Column(db.String(20), default='transfer')  # transfer, loan, free
    date_str = db.Column(db.String(30), default='')

    player = db.relationship('Player', foreign_keys=[player_id])

    def __repr__(self):
        return f'<Transfer player={self.player_id} fee={self.fee}>'


def init_db(app):
    """Initialize the database with the app."""
    db.init_app(app)
    with app.app_context():
        db.create_all()
