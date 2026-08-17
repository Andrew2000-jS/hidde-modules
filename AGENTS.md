# HOUSTHINK Module Visibility Control — Agent Skills Index

When working on this project, load the relevant skill(s) BEFORE writing any code.

## How to Use

1. Check the trigger column to find skills that match your current task.
2. Load the skill by reading the `SKILL.md` file at the listed path.
3. Follow ALL patterns, technical instructions, and business rules from the loaded skill.
4. Multiple skills can apply simultaneously.

## Skills

| Skill | Trigger | Path |
| --- | --- | --- |
| `odoo-18` | When implementing features, syntax, or UI components specific to Odoo v18 Enterprise (e.g., updated view architectures, OWL framework changes, or version-specific API methods). | `.agents/skills/odoo-18/SKILL.md` |
| `odoo-development` | Any general module creation task: defining models, inheriting views (`account.move`, `res.partner`), building QWeb reports, setting up crons, or configuring multi-company security rules. Enforces the rule of zero core modifications and avoiding Odoo Studio. | `.agents/skills/odoo-development/SKILL.md` |

---

# Project Overview — HOUSTHINK Module & Menu Visibility Control

## Description

**HOUSTHINK  Module Visibility Control** is a specialized Odoo 18 module designed to provide fine-grained, dynamic control over module and root menu visibility (`ir.ui.menu`) in the Odoo web backend. 

Instead of relying solely on default Odoo security groups or modifying core XML menus, this project introduces a centralized rule engine that restricts access to specific apps and submenus based on three distinct control dimensions: **User**, **Security Role / Group**, and **Multi-Company environment**.

---

## Business Requirements & Core Use Cases

### 1. User-Level Visibility Control
- **Goal:** Hide specific top-level modules or submenus from designated individual users.
- **Example:** Hide the **Accounting** (`account`) module from user *John Doe* while maintaining standard permissions for other team members with similar roles.

### 2. Group / Role-Level Visibility Control
- **Goal:** Prevent specific security groups from viewing applications/menus without revoking underlying model access rights if not desired, or as a secondary UI security layer.
- **Example:** Restrict users in the **Internal User / Basic User** group from seeing the **Inventory** (`stock`) module, while allowing higher-level groups full visibility.

### 3. Multi-Company Visibility Control
- **Goal:** Filter available apps dynamically based on the user's current active company or allowed companies context (`allowed_company_ids`).
- **Example:** In an enterprise setup with 5 operating entities, restrict Module X so it is accessible in 4 entities, but completely hidden when switching context to the 5th company.

---

## Architecture & Technical Strategy

### 1. Core Principles
- **Zero Core Modifications:** Clean extension using Odoo inheritance mechanisms without altering Odoo core source files.
- **No Odoo Studio:** Built entirely through standard Python/XML code structure.
- **Dynamic Session Invalidation / Filtering:** Menu filtering occurs dynamically during backend menu loading (`ir.ui.menu.load_menus` / `_filter_visible_menus`).

### 2. Key Data Models

#### `module.visibility.rule`
Central configuration rule model storing hiding conditions:
- `name` (Char): Rule description or name.
- `active` (Boolean): Enable/disable the rule.
- `menu_ids` (Many2many -> `ir.ui.menu`): Target root apps or menus to hide/restrict.
- `user_ids` (Many2many -> `res.users`): Target users affected by the rule.
- `group_ids` (Many2many -> `res.groups`): Target groups affected by the rule.
- `company_ids` (Many2many -> `res.company`): Companies where the rule applies (or excluded companies).
- `rule_type` (Selection): Rule enforcement type (`hide` / `show_only`).

### 3. Engine & Menu Filtering Logic
- **`ir.ui.menu` Inheritance:** Override `load_menus` or `_filter_visible_menus` in Python.
- Evaluate active user (`env.user`), security groups (`env.user.groups_id`), and active company (`env.company` / `env.companies`).
- Prune restricted menu IDs from the tree before delivering JSON response to the OWL frontend client.

---

## Directory & File Structure

```text
housthink_module_visibility/
├── __init__.py
├── __manifest__.py
├── models/
│   ├── __init__.py
│   ├── ir_ui_menu.py
│   └── module_visibility_rule.py
├── security/
│   ├── ir.model.access.csv
│   └── security_rules.xml
└── views/
    ├── module_visibility_rule_views.xml
    └── menu_items.xml
```

---

## Guidelines for Developers & Agents

1. **Check Version Standard:** Maintain strict compatibility with **Odoo 18 Enterprise / Community**.
2. **Performance Optimization:** Ensure menu filtering methods perform minimal SQL queries (use cached rule evaluation where possible) so navigation and initial backend page loads remain fast.
3. **Multi-Company Context Awareness:** Always consider `allowed_company_ids` in `env.context` when evaluating company-level visibility.