/* js/app.js — Shared utilities: auth, RBAC permissions, sidebar, toasts, modals */

/* ── Auth & Granular RBAC ──────────────────────────────────── */
const Auth = {
  getUser() { 
    return JSON.parse(sessionStorage.getItem('forensys_user') || localStorage.getItem('forensys_user') || 'null'); 
  },
  getToken() {
    return sessionStorage.getItem('forensys_token') || localStorage.getItem('forensys_token');
  },
  setUser(u, token) { 
    sessionStorage.setItem('forensys_user', JSON.stringify(u)); 
    if (token) sessionStorage.setItem('forensys_token', token);
  },
  clear() { 
    sessionStorage.clear(); 
    localStorage.clear();
  },
  hasPermission(code) {
    const u = this.getUser();
    if (!u) return false;
    if (u.role === 'Admin') return true; // Admin has view/manage permissions
    return Array.isArray(u.permissions) && u.permissions.includes(code);
  },
  require(requiredPerm = null) {
    const user = this.getUser();
    if (!user) { 
      window.location.href = '/index.html'; 
      return null; 
    }
    if (requiredPerm && !this.hasPermission(requiredPerm)) {
      window.location.href = '/403.html';
      return null;
    }
    return user;
  },
};

/* ── Toast Notifications ───────────────────────────────────── */
const Toast = {
  container: null,
  init() {
    this.container = document.createElement('div');
    this.container.className = 'toast-container';
    document.body.appendChild(this.container);
  },
  show(message, type = 'info', duration = 3500) {
    if (!this.container) this.init();
    const icons = { success: '✅', error: '❌', info: 'ℹ️', warning: '⚠️' };
    const t = document.createElement('div');
    t.className = `toast ${type}`;
    t.innerHTML = `<span class="toast-icon ${type}">${icons[type] || 'ℹ️'}</span><span>${message}</span>`;
    this.container.appendChild(t);
    setTimeout(() => { t.style.opacity = '0'; t.style.transform = 'translateX(20px)'; t.style.transition = 'all 0.3s'; setTimeout(() => t.remove(), 300); }, duration);
  },
  success(msg) { this.show(msg, 'success'); },
  error(msg)   { this.show(msg, 'error', 5000); },
  info(msg)    { this.show(msg, 'info'); },
};

/* ── Modal ─────────────────────────────────────────────────── */
const Modal = {
  open(id)  { document.getElementById(id)?.classList.add('open'); },
  close(id) { document.getElementById(id)?.classList.remove('open'); },
  closeAll(){ document.querySelectorAll('.modal-overlay').forEach(m => m.classList.remove('open')); },
};

/* Close modal on overlay click */
document.addEventListener('click', e => {
  if (e.target.classList.contains('modal-overlay')) Modal.closeAll();
});

/* ── Status Badge ──────────────────────────────────────────── */
function statusBadge(status) {
  if (!status) return '<span class="badge badge-gray">—</span>';
  const map = {
    'Open':             'blue',
    'UnderExamination': 'purple',
    'PendingCourt':     'amber',
    'Closed':           'gray',
    'Alive':            'green',
    'Deceased':         'red',
    'InStorage':        'blue',
    'InTransit':        'amber',
    'InCourt':          'purple',
    'Released':         'gray',
    'Draft':            'gray',
    'Issued':           'amber',
    'Dispatched':       'green',
    'Scheduled':        'blue',
    'Completed':        'green',
    'Finalized':        'teal',
    'Active':           'green',
    'Inactive':         'gray',
  };
  const cls = map[status] || 'gray';
  return `<span class="badge badge-${cls}">${status}</span>`;
}

/* ── Format helpers ────────────────────────────────────────── */
function fmtDate(d) {
  if (!d) return '—';
  return new Date(d).toLocaleDateString('en-GB', { day:'2-digit', month:'short', year:'numeric' });
}
function fmtDateTime(d) {
  if (!d) return '—';
  return new Date(d).toLocaleString('en-GB', { day:'2-digit', month:'short', year:'numeric', hour:'2-digit', minute:'2-digit' });
}
function fmtNull(v, fallback = '—') { return (v == null || v === '') ? fallback : v; }
function truncate(s, n = 60) { return s && s.length > n ? s.slice(0, n) + '…' : (s || '—'); }

/* ── Navigation Items & Granular RBAC Permissions Mapping ──── */
const NAV_ITEMS = [
  { label: 'Core', section: true },
  { href: '/dashboard.html',    icon: '📊', label: 'Dashboard',       perm: null },
  { href: '/cases.html',        icon: '🗂️',  label: 'Clinical Cases',  perm: 'case.read' },
  { href: '/patients.html',     icon: '🧑‍⚕️', label: 'Patients',        perm: 'patient.read' },
  { label: 'Clinical', section: true },
  { href: '/examinations.html', icon: '🔬', label: 'Examinations',    perm: 'examination.read' },
  { href: '/mlef.html',         icon: '📋', label: 'MLEF Records',    perm: 'mlef.read' },
  { href: '/laboratory.html',   icon: '🧪', label: 'Laboratory',      perm: 'laboratory.read' },
  { href: '/evidence.html',     icon: '🔒', label: 'Evidence',        perm: 'evidence.read' },
  { label: 'Forensic', section: true },
  { href: '/postmortem.html',   icon: '🏥', label: 'Postmortem',      perm: 'postmortem.read' },
  { href: '/reports.html',      icon: '⚖️',  label: 'Court Reports',   perm: 'report.read' },
  { label: 'System', section: true },
  { href: '/staff.html',        icon: '👥', label: 'Staff',           perm: 'staff.read' },
  { href: '/audit.html',        icon: '🔍', label: 'Audit & Backup',  perm: 'audit.read' },
];

function buildSidebar(activePage) {
  const user = Auth.getUser();
  const initials = user ? user.username.slice(0,2).toUpperCase() : '??';
  let navHtml = '';
  const currentPath = window.location.pathname;

  for (const item of NAV_ITEMS) {
    if (item.section) {
      navHtml += `<div class="nav-section-title">${item.label}</div>`;
    } else {
      // Filter menu items by user permissions
      if (item.perm && !Auth.hasPermission(item.perm)) {
        continue;
      }
      const isActive = activePage && (item.href.includes(activePage) || currentPath === item.href || (activePage === 'dashboard.html' && (currentPath.includes('/dashboard') || currentPath === '/dashboard.html')));
      navHtml += `<a href="${item.href}" class="nav-item ${isActive ? 'active' : ''}">
        <span class="nav-icon">${item.icon}</span>
        <span>${item.label}</span>
      </a>`;
    }
  }

  return `
    <aside class="sidebar" id="sidebar">
      <div class="sidebar-header">
        <div class="sidebar-logo">⚕️</div>
        <div>
          <div class="sidebar-brand">ForenSys<span>Forensic Medical DB</span></div>
        </div>
      </div>
      <nav class="sidebar-nav">${navHtml}</nav>
      <div class="sidebar-footer">
        <div class="user-pill" onclick="handleLogout()">
          <div class="user-avatar">${initials}</div>
          <div class="user-info">
            <div class="user-name">${user?.username || 'Guest'}</div>
            <div class="user-role">${user?.role || ''}</div>
          </div>
          <span style="color:var(--text-muted);font-size:0.8rem" title="Logout">⏻</span>
        </div>
      </div>
    </aside>`;
}

async function handleLogout() {
  try { await api.post('/auth/logout'); } catch(e) {}
  Auth.clear();
  window.location.href = '/index.html';
}

/* ── Pagination ────────────────────────────────────────────── */
function paginate(data, page, perPage = 15) {
  const total = data.length;
  const pages = Math.ceil(total / perPage);
  const start = (page - 1) * perPage;
  return {
    items: data.slice(start, start + perPage),
    total, pages, page,
  };
}

function paginationHtml(info, onPage) {
  if (info.pages <= 1) return '';
  let html = '<div class="d-flex align-center gap-1 mt-2" style="justify-content:flex-end">';
  html += `<span class="text-sm text-muted">${info.total} records</span>`;
  html += `<div class="d-flex gap-1" style="margin-left:auto">`;
  for (let p = 1; p <= info.pages; p++) {
    const active = p === info.page;
    html += `<button onclick="${onPage}(${p})" class="btn btn-sm ${active ? 'btn-primary' : 'btn-ghost'}" style="min-width:32px">${p}</button>`;
  }
  html += '</div></div>';
  return html;
}
