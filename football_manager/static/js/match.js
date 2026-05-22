/**
 * Live match viewer with Canvas rendering and SSE streaming.
 */

class PitchRenderer {
    constructor(canvas) {
        this.canvas = canvas;
        this.ctx = canvas.getContext('2d');
        this.width = canvas.width;
        this.height = canvas.height;
        this.dpi = window.devicePixelRatio || 1;
    }

    drawPitch() {
        const ctx = this.ctx;
        const w = this.width;
        const h = this.height;

        // Field background
        ctx.fillStyle = '#1a4d2e';
        ctx.fillRect(0, 0, w, h);

        // Outer border
        ctx.strokeStyle = '#fff';
        ctx.lineWidth = 3;
        ctx.strokeRect(0, 0, w, h);

        // Center line
        ctx.beginPath();
        ctx.moveTo(w / 2, 0);
        ctx.lineTo(w / 2, h);
        ctx.stroke();

        // Center circle
        ctx.beginPath();
        ctx.arc(w / 2, h / 2, 60, 0, Math.PI * 2);
        ctx.stroke();

        // Center spot
        ctx.fillStyle = '#fff';
        ctx.beginPath();
        ctx.arc(w / 2, h / 2, 3, 0, Math.PI * 2);
        ctx.fill();

        // Penalty areas (home)
        ctx.strokeStyle = '#fff';
        ctx.lineWidth = 2;
        ctx.strokeRect(0, (h - 150) / 2, 165, 150);
        ctx.strokeRect(0, (h - 60) / 2, 90, 60);

        // Penalty areas (away)
        ctx.strokeRect(w - 165, (h - 150) / 2, 165, 150);
        ctx.strokeRect(w - 90, (h - 60) / 2, 90, 60);

        // Goal lines
        ctx.beginPath();
        ctx.moveTo(0, 0);
        ctx.lineTo(0, h);
        ctx.stroke();
        ctx.beginPath();
        ctx.moveTo(w, 0);
        ctx.lineTo(w, h);
        ctx.stroke();
    }

    drawPlayers(positions, homeColor, awayColor) {
        const ctx = this.ctx;

        for (const [playerId, pos] of Object.entries(positions)) {
            const x = (pos.x / 100) * this.width;
            const y = (pos.y / 100) * this.height;

            // Circle for player
            ctx.fillStyle = pos.team === 'home' ? homeColor : awayColor;
            ctx.beginPath();
            ctx.arc(x, y, 12, 0, Math.PI * 2);
            ctx.fill();

            // Border
            ctx.strokeStyle = '#fff';
            ctx.lineWidth = 2;
            ctx.stroke();

            // Number
            ctx.fillStyle = '#fff';
            ctx.font = 'bold 10px Arial';
            ctx.textAlign = 'center';
            ctx.textBaseline = 'middle';
            ctx.fillText(pos.number || '', x, y);
        }
    }

    drawBall(x, y) {
        const ctx = this.ctx;
        const canvasX = (x / 100) * this.width;
        const canvasY = (y / 100) * this.height;

        // Ball shadow
        ctx.fillStyle = 'rgba(0, 0, 0, 0.2)';
        ctx.beginPath();
        ctx.arc(canvasX + 2, canvasY + 2, 6, 0, Math.PI * 2);
        ctx.fill();

        // Ball
        ctx.fillStyle = '#fff';
        ctx.beginPath();
        ctx.arc(canvasX, canvasY, 6, 0, Math.PI * 2);
        ctx.fill();

        // Ball texture
        ctx.strokeStyle = '#000';
        ctx.lineWidth = 1;
        ctx.beginPath();
        ctx.arc(canvasX - 2, canvasY, 3, 0, Math.PI * 2);
        ctx.stroke();
    }

    render(state) {
        // Clear and redraw
        this.ctx.clearRect(0, 0, this.width, this.height);
        this.drawPitch();

        if (state.player_positions) {
            this.drawPlayers(
                state.player_positions,
                state.home_team.color,
                state.away_team.color
            );
        }

        if (state.ball) {
            this.drawBall(state.ball.x, state.ball.y);
        }
    }
}

class MatchViewer {
    constructor(matchId) {
        this.matchId = matchId;
        this.canvas = document.getElementById('pitchCanvas');
        this.renderer = new PitchRenderer(this.canvas);
        this.currentState = null;
        this.eventLog = document.getElementById('eventLog');
        this.lastEventCount = 0;
    }

    connect() {
        const streamUrl = `/match/stream/${this.matchId}`;
        const eventSource = new EventSource(streamUrl);

        eventSource.onmessage = (e) => {
            try {
                const state = JSON.parse(e.data);
                this.renderFrame(state);
                this.currentState = state;
            } catch (err) {
                console.error('Parse error:', err);
            }
        };

        eventSource.onerror = (err) => {
            console.error('SSE error:', err);
            if (this.currentState && this.currentState.match_status === 'finished') {
                eventSource.close();
            }
        };
    }

    renderFrame(state) {
        // Render pitch and players
        this.renderer.render(state);

        // Update scoreboard
        document.getElementById('homeScore').textContent = state.home_score;
        document.getElementById('awayScore').textContent = state.away_score;
        document.getElementById('matchMinute').textContent = `${state.current_minute}'`;

        // Update status
        if (state.match_status === 'halftime') {
            document.getElementById('matchStatus').textContent = 'Yarıyıl Arası';
        } else if (state.match_status === 'finished') {
            document.getElementById('matchStatus').textContent = 'Maç Sonu';
        } else {
            document.getElementById('matchStatus').textContent = 'Devam Ediyor...';
        }

        // Update statistics
        if (state.statistics) {
            document.getElementById('possession').textContent =
                `${state.statistics.possession_home}% - ${state.statistics.possession_away}%`;
            document.getElementById('shots').textContent =
                `${state.statistics.shots_home} - ${state.statistics.shots_away}`;
            document.getElementById('passes').textContent =
                `${state.statistics.passes_home} - ${state.statistics.passes_away}`;
        }

        // Log new events
        if (state.new_events && state.new_events.length > 0) {
            state.new_events.forEach((event) => {
                this.addEventToLog(event);
            });
        }
    }

    addEventToLog(event) {
        const eventDiv = document.createElement('div');
        eventDiv.className = `event-item ${event.type}`;

        let eventText = '';
        switch (event.type) {
            case 'goal':
                eventText = `⚽ <strong>${event.player}</strong> GÖL!`;
                break;
            case 'shot':
                eventText = `🎯 ${event.player} şut`;
                break;
            case 'pass':
                eventText = `↔️ ${event.player} → ${event.target_player}`;
                break;
            case 'yellow':
                eventText = `🟨 ${event.player} sarı kart`;
                break;
            case 'red':
                eventText = `🟥 ${event.player} kırmızı kart`;
                break;
            default:
                eventText = event.type;
        }

        eventDiv.innerHTML = `<span class="minute">${event.minute}'</span> ${eventText}`;
        this.eventLog.appendChild(eventDiv);
        this.eventLog.scrollTop = this.eventLog.scrollHeight;
    }

    clearEventLog() {
        this.eventLog.innerHTML = '';
    }
}

// Initialize viewer
document.addEventListener('DOMContentLoaded', () => {
    const viewer = new MatchViewer(matchId);
    viewer.connect();
});
