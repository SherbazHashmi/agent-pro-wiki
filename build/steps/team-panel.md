# Checklist: team panel (assign a machine or cloud agent to each seat)

The team API already exists.

- [ ] Create `static/team-panel.js`:
```javascript
(function() {
    function el(tag, className, text) {
        const node = document.createElement(tag);
        if (className) node.className = className;
        if (text !== undefined) node.textContent = text;
        return node;
    }

    function headers() {
        return {
            'Content-Type': 'application/json',
            'X-Board-Client': '1',
            'X-Board-As': localStorage.getItem('board_member') || ''
        };
    }

    function row(slug, seat, data) {
        const box = el('div', 'seat');
        box.style.cssText = 'border:1px solid #ccc;border-radius:8px;padding:12px;margin-bottom:10px';
        box.appendChild(el('strong', null, seat.label));
        const select = el('select');
        select.style.cssText = 'display:block;width:100%;font-size:16px;padding:8px;margin:8px 0';
        const choices = [['Not assigned', null]]
            .concat(data.machines.map(m => ['Machine: ' + m, { type: 'machine', machine: m }]))
            .concat(data.cloud_models.map(m => ['Cloud: Claude ' + m, { type: 'cloud', model: m }]));
        const current = JSON.stringify(seat.runs_on);
        choices.forEach(([label, value]) => {
            const option = el('option', null, label);
            option.value = JSON.stringify(value);
            option.selected = option.value === current;
            select.appendChild(option);
        });
        const note = el('small');
        select.addEventListener('change', () => {
            note.textContent = 'Saving…';
            fetch('/api/projects/' + encodeURIComponent(slug) + '/team/' + seat.id, {
                method: 'PATCH',
                headers: headers(),
                body: JSON.stringify({ runs_on: JSON.parse(select.value) })
            })
                .then(res => res.json().then(body => {
                    if (!res.ok) throw new Error(body.error || 'Could not save');
                    note.textContent = 'Saved';
                }))
                .catch(err => { note.textContent = err.message; });
        });
        box.appendChild(select);
        box.appendChild(note);
        return box;
    }

    window.openTeamPanel = function(slug, name) {
        fetch('/api/projects/' + encodeURIComponent(slug) + '/team')
            .then(res => res.json())
            .then(data => {
                const panel = el('div', 'team-panel');
                panel.style.cssText = 'position:fixed;inset:0;overflow:auto;background:#fff;color:#111;padding:16px;z-index:1200';
                const close = el('button', null, '← Back');
                close.addEventListener('click', () => panel.remove());
                panel.appendChild(close);
                panel.appendChild(el('h2', null, name + ' team'));
                data.seats.forEach(seat => panel.appendChild(row(slug, seat, data)));
                document.body.appendChild(panel);
            })
            .catch(() => alert('Could not load the team'));
    };
})();
```
- [ ] `static/index.html`: directly above `<script src="/static/projects.js"></script>` add:
```html
    <script src="/static/team-panel.js"></script>
```
- [ ] `static/projects.js`: replace the line
  `projects.forEach(p => overlay.appendChild(card(p)));` with:
```javascript
        projects.forEach(p => {
            overlay.appendChild(card(p));
            const teamButton = el('button', null, 'Team: ' + p.name);
            teamButton.addEventListener('click', () => window.openTeamPanel(p.slug, p.name));
            overlay.appendChild(teamButton);
        });
```
- [ ] Create `tests/test_team_panel_ui.py`: assert `team-panel.js` contains `window.openTeamPanel`
  and `method: 'PATCH'` and no `innerHTML`; `index.html` includes `/static/team-panel.js`.
