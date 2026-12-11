# Checklist: page follows ?project=

Four small edits to `static/app.js`. Change nothing else.

- [ ] Directly below `const POLL_INTERVAL = 3000;` add:
```javascript
    const PROJECT = new URLSearchParams(window.location.search).get('project');

    function withProject(url) {
        if (!PROJECT) return url;
        return url + (url.includes('?') ? '&' : '?') + 'project=' + encodeURIComponent(PROJECT);
    }
```
- [ ] In `fetchJSON`, change `return fetch(url, opts)` to `return fetch(withProject(url), opts)`.
- [ ] In the attachment upload, change
  ``fetch(`/api/tickets/${ticketId}/attachments?filename=${filename}`,`` to
  ``fetch(withProject(`/api/tickets/${ticketId}/attachments?filename=${filename}`),``
- [ ] In `startStream`, change `new EventSource(url)` to `new EventSource(withProject(url))`.
- [ ] In `static/projects.js`, in `show`, directly below the line that appends the `Projects`
  heading add:
```javascript
        const home = el('a', null, 'Main board');
        home.href = '/';
        overlay.appendChild(home);
```
- [ ] Create `tests/test_project_switch_ui.py`: assert `app.js` contains `function withProject`,
  `fetch(withProject(url), opts)` and `new EventSource(withProject(url))`.
