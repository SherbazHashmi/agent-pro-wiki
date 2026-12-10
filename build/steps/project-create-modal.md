# Checklist: "New project" form on the Projects screen

`POST /api/projects` already exists. Edit only `static/projects.js`.

- [ ] Add this function above `function show(projects)`:
```javascript
    function newProjectForm(onDone) {
        const back = el('div', 'project-modal');
        back.style.cssText = 'position:fixed;inset:0;overflow:auto;background:rgba(0,0,0,0.5);padding:16px;z-index:1100';
        const form = el('form');
        form.style.cssText = 'background:#fff;color:#111;max-width:480px;margin:0 auto;padding:16px;border-radius:8px';
        form.appendChild(el('h2', null, 'New project'));

        function field(label, tag) {
            const wrap = el('label', null, label);
            wrap.style.cssText = 'display:block;margin-bottom:12px';
            const input = el(tag);
            input.style.cssText = 'display:block;width:100%;box-sizing:border-box;font-size:16px;padding:8px';
            wrap.appendChild(input);
            form.appendChild(wrap);
            return input;
        }
        const name = field('Name', 'input');
        const slug = field('Short name (used for the repos)', 'input');
        const goal = field('Goal, in one line', 'input');
        const context = field('What should agents know? (optional)', 'textarea');
        context.maxLength = 2000;
        name.required = slug.required = goal.required = true;
        slug.pattern = '[a-z][a-z0-9\\-]{1,30}';

        let slugEdited = false;
        slug.addEventListener('input', () => { slugEdited = true; });
        name.addEventListener('input', () => {
            if (!slugEdited) {
                slug.value = name.value.toLowerCase().replace(/[^a-z0-9]+/g, '-')
                    .replace(/^-+|-+$/g, '').slice(0, 31);
            }
        });

        form.appendChild(el('h3', null, 'Which agents do you expect?'));
        const counts = {};
        [['scrum-master', 'Scrum master', 1, 1, 1], ['architect', 'Architect', 0, 0, 1],
         ['builder', 'Builders', 1, 1, 5], ['qa', 'QA reviewer', 1, 0, 2],
         ['supervisor', 'Supervisor', 1, 0, 1]].forEach(([role, text, value, min, max]) => {
            const input = field(text, 'input');
            input.type = 'number';
            input.value = value;
            input.min = min;
            input.max = max;
            counts[role] = input;
        });

        const label = el('label');
        const github = el('input');
        github.type = 'checkbox';
        github.checked = true;
        label.appendChild(github);
        label.appendChild(document.createTextNode(' Create private GitHub repos (code and wiki)'));
        form.appendChild(label);

        const message = el('p');
        const create = el('button', null, 'Create project');
        create.type = 'submit';
        const cancel = el('button', null, 'Cancel');
        cancel.type = 'button';
        cancel.addEventListener('click', () => back.remove());
        form.appendChild(message);
        form.appendChild(create);
        form.appendChild(cancel);

        form.addEventListener('submit', e => {
            e.preventDefault();
            create.disabled = true;
            message.textContent = 'Creating… this can take a minute.';
            fetch('/api/projects', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                    'X-Board-Client': '1',
                    'X-Board-As': localStorage.getItem('board_member') || ''
                },
                body: JSON.stringify({
                    name: name.value, slug: slug.value, goal: goal.value,
                    context: context.value, github: github.checked,
                    team: Object.fromEntries(Object.entries(counts).map(([role, i]) => [role, Number(i.value)]))
                })
            })
                .then(res => res.json().then(data => ({ ok: res.ok, data })))
                .then(({ ok, data }) => {
                    if (!ok) throw new Error(data.error || 'Could not create the project');
                    if (data.warning) throw new Error(data.warning);
                    back.remove();
                    onDone();
                })
                .catch(err => {
                    message.textContent = err.message;
                    create.disabled = false;
                });
        });

        back.appendChild(form);
        document.body.appendChild(back);
    }
```
- [ ] In `show`, directly below the line that appends the `Projects` heading add:
```javascript
        const add = el('button', null, '+ New project');
        add.addEventListener('click', () => newProjectForm(() => {
            overlay.remove();
            button.click();
        }));
        overlay.appendChild(add);
```
- [ ] Create `tests/test_project_modal_ui.py`: assert `projects.js` contains `function newProjectForm`,
  `'+ New project'`, `method: 'POST'`,
  `Which agents do you expect?`, and does not contain `innerHTML`.
