with open("templates/index.html", "r", encoding="utf-8", errors="replace") as f:
    text = f.read()
# 1. Hide 'audit' item in sidebar navigation loop if present
nav_target = "{% for key, label in nav_items %}"
if nav_target in text and "{% if key != 'audit' %}" not in text:
    text = text.replace(
        nav_target,
        nav_target + "\n          {% if key != 'audit' %}",
        1,
    )
    # Close the if right after the nav link inside that loop
    idx = text.find(nav_target)
    end_for = text.find("{% endfor %}", idx)
    if end_for != -1:
        text = text[:end_for] + "          {% endif %}\n" + text[end_for:]
# 2. Restore missing elif/for blocks around comptes / audit if broken
if "{% elif page=='comptes' %}" in text and "{% for u in comptes %}" in text:
    u_loop = "{% for u in comptes %}"
    pos_u = text.find(u_loop)
    pos_endfor_u = text.find("{% endfor %}", pos_u)
    if pos_endfor_u != -1:
        after_u = pos_endfor_u + len("{% endfor %}")
        # Check if audit block is missing after comptes table closes
        next_block = text[after_u:after_u+400]
        if "{% elif page=='audit' %}" not in next_block:
            audit_block = """
      {% elif page=='audit' %}
      <div class="card border-0 shadow-sm">
        <div class="card-body">
          <h2 class="h6 fw-bold mb-3">Journal d'audit</h2>
          <div class="table-responsive">
            <table class="table table-sm align-middle mb-0">
              <thead>
                <tr>
                  <th>Date</th>
                  <th>Utilisateur</th>
                  <th>Action</th>
                  <th>Détails</th>
                </tr>
              </thead>
              <tbody>
                {% for r in audit %}
                <tr>
                  <td>{{ r.get('date_action') or r.get('created_at') or '' }}</td>
                  <td>{{ r.get('utilisateur') or r.get('user_email') or '' }}</td>
                  <td>{{ r.get('action') or '' }}</td>
                  <td>{{ r.get('details') or '' }}</td>
                </tr>
                {% endfor %}
              </tbody>
            </table>
          </div>
        </div>
      </div>"""
            # Find closing of comptes card/div before {% endif %}
            endif_pos = text.find("{% endif %}", after_u)
            if endif_pos != -1:
                text = text[:endif_pos] + audit_block + "\n      " + text[endif_pos:]
with open("templates/index.html", "w", encoding="utf-8") as f:
    f.write(text)
print("Patched templates/index.html successfully.")
