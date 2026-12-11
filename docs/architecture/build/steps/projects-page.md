# Checklist: Projects page

Do every box in order. Do **not** edit `static/app.js`.

- [ ] `static/index.html`: directly above `<button id="team-btn">Team</button>` add:
```html
                <button id="projects-btn">Projects</button>
```
- [ ] `static/index.html`: directly below `<script src="/static/app.js"></script>` add:
```html
    <script src="/static/projects.js"></script>
```
- [ ] Create `static/projects.js`:
```javascript
(function() {
    const button = document.getElementById('projects-btn');

    function el(tag, className, text) {
        const node = document.createElement(tag);
        if (className) node.className = className;
        if (text !== undefined) node.textContent = text;
        return node;
    }

    function card(p) {
        const c = p.counts || {};
        const link = el('a', 'project-card');
        link.href = '/?project=' + encodeURIComponent(p.slug);
        link.style.cssText = 'display:block;border:1px solid #ccc;border-radius:8px;padding:16px;margin:0 0 12px;color:inherit;text-decoration:none';
        link.appendChild(el('h3', null, p.name));
        link.appendChild(el('p', null, p.goal));
        link.appendChild(el('p', null, p.status + ' · ' + p.members + ' members'));
        link.appendChild(el('p', null,
            'In progress ' + ((c.build || 0) + (c.qa || 0)) +
            ' · Waiting for you ' + ((c.merge || 0) + (c.human_qa || 0)) +
            ' · Done ' + (c.done || 0)));
        return link;
    }

    function show(projects) {
        const overlay = el('div', 'projects-view');
        overlay.style.cssText = 'position:fixed;inset:0;overflow:auto;background:#fff;color:#111;padding:16px;z-index:1000';
        const close = el('button', null, '← Back');
        close.addEventListener('click', () => overlay.remove());
        overlay.appendChild(close);
        overlay.appendChild(el('h2', null, 'Projects'));
        if (!projects.length) overlay.appendChild(el('p', null, 'No projects yet.'));
        projects.forEach(p => overlay.appendChild(card(p)));
        document.body.appendChild(overlay);
    }

    button.addEventListener('click', () => {
        fetch('/api/projects')
            .then(res => res.json())
            .then(show)
            .catch(() => alert('Could not load projects'));
    });
})();
```
- [ ] Create `tests/test_projects_ui.py`: unittest that reads the files and asserts `index.html`
  contains `projects-btn` and `/static/projects.js`, and `projects.js` contains `/api/projects`
  and does not contain `innerHTML`.
