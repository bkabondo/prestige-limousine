// Prestige Limousine — Admin Dashboard Logic

firebase.initializeApp(FIREBASE_CONFIG);
const db   = firebase.firestore();
const auth = firebase.auth();

const loginScreen  = document.getElementById('login-screen');
const dashboard    = document.getElementById('dashboard');
const loginForm    = document.getElementById('login-form');
const loginError   = document.getElementById('login-error');
const signoutBtn   = document.getElementById('signout-btn');

let allBookings   = [];
let currentBookId = null;

// ── Auth ──────────────────────────────────────────────────────
auth.onAuthStateChanged(user => {
  if (user && user.email === ADMIN_CONFIG.email) {
    loginScreen.classList.add('hidden');
    dashboard.classList.remove('hidden');
    document.getElementById('admin-email-display').textContent = user.email;
    loadBookings();
  } else {
    loginScreen.classList.remove('hidden');
    dashboard.classList.add('hidden');
  }
});

loginForm?.addEventListener('submit', async e => {
  e.preventDefault();
  loginError.classList.add('hidden');
  const btn = loginForm.querySelector('[type="submit"]');
  btn.textContent = 'Signing in…';
  btn.disabled = true;
  try {
    await auth.signInWithEmailAndPassword(
      document.getElementById('login-email').value.trim(),
      document.getElementById('login-pass').value
    );
  } catch (err) {
    loginError.textContent = err.code === 'auth/wrong-password' || err.code === 'auth/user-not-found'
      ? 'Invalid email or password.'
      : err.message;
    loginError.classList.remove('hidden');
  }
  btn.textContent = 'Sign In to Dashboard';
  btn.disabled = false;
});

signoutBtn?.addEventListener('click', () => auth.signOut());

// ── Load bookings ─────────────────────────────────────────────
function loadBookings() {
  db.collection('bookings')
    .orderBy('timestamp', 'desc')
    .onSnapshot(snapshot => {
      allBookings = snapshot.docs.map(doc => ({ id: doc.id, ...doc.data() }));
      renderTable(allBookings);
      updateStats(allBookings);
    }, err => console.error('Firestore error:', err));
}

// ── Stats ─────────────────────────────────────────────────────
function updateStats(bookings) {
  document.getElementById('stat-total').textContent    = bookings.length;
  document.getElementById('stat-pending').textContent  = bookings.filter(b => b.status === 'pending').length;
  document.getElementById('stat-confirmed').textContent = bookings.filter(b => b.status === 'confirmed').length;

  const revenue = bookings.reduce((sum, b) => {
    const q = parseFloat((b.quote || '').replace(/[$,]/g, '')) || 0;
    return sum + q;
  }, 0);
  document.getElementById('stat-revenue').textContent =
    '$' + revenue.toLocaleString('en-US', { minimumFractionDigits: 0 });
}

// ── Render table ──────────────────────────────────────────────
function renderTable(bookings) {
  const tbody = document.getElementById('bookings-body');
  const none  = document.getElementById('no-bookings');

  if (!bookings.length) {
    tbody.innerHTML = '';
    none.classList.remove('hidden');
    return;
  }
  none.classList.add('hidden');

  tbody.innerHTML = bookings.map(b => {
    const ts   = b.timestamp?.toDate ? b.timestamp.toDate().toLocaleDateString('en-US', { month:'short', day:'numeric', year:'numeric' }) : '—';
    const unread = !b.readByAdmin ? '<span class="unread-dot"></span>' : '';
    return `
    <tr class="table-row" data-id="${b.id}">
      <td class="td"><div>${ts}</div><div class="text-gray-500 text-xs">${b.pickupDate || ''} ${b.pickupTime || ''}</div></td>
      <td class="td font-medium text-white">${unread}${b.firstName} ${b.lastName}</td>
      <td class="td"><div class="text-gold text-xs">${b.phone || ''}</div><div class="text-gray-500 text-xs truncate max-w-[140px]">${b.email || ''}</div></td>
      <td class="td text-gray-300">${b.service || '—'}</td>
      <td class="td text-gray-400 text-xs">${b.vehicle || '—'}</td>
      <td class="td text-gray-400 text-xs max-w-[140px] truncate">${b.pickup || '—'}</td>
      <td class="td text-gold font-semibold">${b.quote || 'TBD'}</td>
      <td class="td"><span class="status-badge status-${b.status || 'pending'}">${b.status || 'pending'}</span></td>
      <td class="td"><button class="view-btn text-gold text-xs hover:underline" data-id="${b.id}">View</button></td>
    </tr>`;
  }).join('');

  tbody.querySelectorAll('.view-btn').forEach(btn => {
    btn.addEventListener('click', () => openModal(btn.dataset.id));
  });
}

// ── Filters ───────────────────────────────────────────────────
function applyFilters() {
  const status  = document.getElementById('filter-status').value;
  const service = document.getElementById('filter-service').value;
  const date    = document.getElementById('filter-date').value;

  const filtered = allBookings.filter(b => {
    if (status  && b.status  !== status)  return false;
    if (service && b.service !== service) return false;
    if (date    && b.pickupDate !== date) return false;
    return true;
  });
  renderTable(filtered);
}

['filter-status','filter-service','filter-date'].forEach(id => {
  document.getElementById(id)?.addEventListener('change', applyFilters);
});

document.getElementById('clear-filters')?.addEventListener('click', () => {
  document.getElementById('filter-status').value  = '';
  document.getElementById('filter-service').value = '';
  document.getElementById('filter-date').value    = '';
  renderTable(allBookings);
});

// ── Modal ─────────────────────────────────────────────────────
function openModal(id) {
  const b = allBookings.find(x => x.id === id);
  if (!b) return;
  currentBookId = id;

  const fields = [
    ['Client',       `${b.firstName} ${b.lastName}`],
    ['Phone',        b.phone],
    ['Email',        b.email],
    ['Service',      b.service],
    ['Vehicle',      b.vehicle],
    ['Pickup Date',  b.pickupDate + (b.pickupTime ? ' at ' + b.pickupTime : '')],
    ['Pickup',       b.pickup],
    ['Drop-off',     b.dropoff || '—'],
    ['Passengers',   b.passengers],
    ['Flight #',     b.flightNumber || '—'],
    ['Hours',        b.hours || '—'],
    ['Quote',        b.quote || 'TBD'],
    ['Notes',        b.notes || '—'],
    ['Status',       `<span class="status-badge status-${b.status}">${b.status}</span>`],
  ];

  document.getElementById('modal-content').innerHTML = fields.map(([k,v]) =>
    `<div class="flex gap-3"><span class="text-gold text-xs w-28 shrink-0 pt-0.5 uppercase tracking-wide">${k}</span><span class="text-gray-200">${v || '—'}</span></div>`
  ).join('');

  document.getElementById('detail-modal').classList.remove('hidden');

  // Mark as read
  if (!b.readByAdmin) {
    db.collection('bookings').doc(id).update({ readByAdmin: true });
  }
}

document.getElementById('modal-close')?.addEventListener('click', closeModal);
document.getElementById('modal-backdrop')?.addEventListener('click', closeModal);

function closeModal() {
  document.getElementById('detail-modal').classList.add('hidden');
  currentBookId = null;
}

document.querySelectorAll('.status-btn').forEach(btn => {
  btn.addEventListener('click', async () => {
    if (!currentBookId) return;
    await db.collection('bookings').doc(currentBookId).update({ status: btn.dataset.status });
    closeModal();
  });
});

// ── CSV Export ────────────────────────────────────────────────
document.getElementById('export-btn')?.addEventListener('click', () => {
  const headers = ['Date','First Name','Last Name','Phone','Email','Service','Vehicle','Pickup Date','Pickup Time','Pickup','Dropoff','Passengers','Flight','Quote','Status','Notes'];
  const rows = allBookings.map(b => [
    b.timestamp?.toDate ? b.timestamp.toDate().toLocaleDateString() : '',
    b.firstName, b.lastName, b.phone, b.email,
    b.service, b.vehicle, b.pickupDate, b.pickupTime,
    b.pickup, b.dropoff, b.passengers, b.flightNumber,
    b.quote, b.status, b.notes
  ].map(v => `"${(v||'').toString().replace(/"/g,'""')}"`));

  const csv  = [headers.join(','), ...rows.map(r => r.join(','))].join('\n');
  const blob = new Blob([csv], { type: 'text/csv' });
  const url  = URL.createObjectURL(blob);
  const a    = document.createElement('a');
  a.href     = url;
  a.download = `prestige-bookings-${new Date().toISOString().slice(0,10)}.csv`;
  a.click();
  URL.revokeObjectURL(url);
});
