// Prestige Limousine — Booking Form Logic

// ── Firebase init ──────────────────────────────────────────────
firebase.initializeApp(FIREBASE_CONFIG);
const db   = firebase.firestore();
const auth = firebase.auth();

// ── Quote panel update ─────────────────────────────────────────
const quotePanel   = document.getElementById('quote-panel');
const quoteContent = document.getElementById('quote-content');
const quoteEmpty   = document.getElementById('quote-empty');

function refreshQuote() {
  const service    = document.getElementById('service')?.value;
  const vehicle    = document.getElementById('vehicle')?.value;
  const hours      = document.getElementById('hours')?.value || 1;
  const passengers = document.getElementById('passengers')?.value || '1';

  if (!service || service === '') {
    quoteContent.classList.add('hidden');
    quoteEmpty.classList.remove('hidden');
    return;
  }

  const q = calculateQuote({ service, vehicle, hours, passengers });
  if (!q) return;

  quoteEmpty.classList.add('hidden');
  quoteContent.classList.remove('hidden');

  document.getElementById('q-service').textContent  = service;
  document.getElementById('q-base').textContent     = fmt(q.base);
  document.getElementById('q-hours-row').classList.toggle('hidden', q.hourlyTotal === 0);
  document.getElementById('q-hours').textContent    = fmt(q.hourlyTotal) + ` (${q.hoursUsed} hr)`;
  document.getElementById('q-vehicle-row').classList.toggle('hidden', q.vehicleAddon === 0);
  document.getElementById('q-vehicle').textContent  = fmt(q.vehicleAddon);
  document.getElementById('q-tax').textContent      = fmt(q.tax);
  document.getElementById('q-total').textContent    = fmt(q.total);
  document.getElementById('q-gratuity').textContent = fmt(q.gratuity);
  document.getElementById('q-note').textContent     = q.note;

  // Store computed quote for form submission
  document.getElementById('quote-hidden').value = fmt(q.total);
}

['service','vehicle','hours','passengers'].forEach(id => {
  const el = document.getElementById(id);
  if (el) el.addEventListener('change', refreshQuote);
});

// Show/hide hours field based on service
document.getElementById('service')?.addEventListener('change', function() {
  const svc = PRICING.services[this.value];
  const hoursGroup = document.getElementById('hours-group');
  if (hoursGroup) {
    hoursGroup.style.display = (svc && svc.perHour > 0) ? '' : 'none';
  }
});

// ── Form submission ────────────────────────────────────────────
const form = document.getElementById('booking-form');
if (form) {
  form.addEventListener('submit', async (e) => {
    e.preventDefault();

    const btn  = form.querySelector('[type="submit"]');
    const orig = btn.textContent;
    btn.textContent = 'Sending…';
    btn.disabled    = true;

    const data = {
      firstName:    form.fname.value.trim(),
      lastName:     form.lname.value.trim(),
      email:        form.email.value.trim(),
      phone:        form.phone.value.trim(),
      service:      form.service.value,
      vehicle:      form.vehicle.value,
      pickupDate:   form.date.value,
      pickupTime:   form.time.value,
      pickup:       form.pickup.value.trim(),
      dropoff:      form.dropoff?.value?.trim() || '',
      passengers:   form.passengers.value,
      flightNumber: form.flight?.value?.trim() || '',
      hours:        form.hours?.value || '',
      notes:        form.notes.value.trim(),
      quote:        form.querySelector('#quote-hidden')?.value || 'TBD',
      status:       'pending',
      adminEmail:   ADMIN_CONFIG.email,
      adminPhone:   ADMIN_CONFIG.phone,
      timestamp:    firebase.firestore.FieldValue.serverTimestamp(),
      readByAdmin:  false,
    };

    try {
      // 1. Save to Firestore
      await db.collection('bookings').add(data);

      // 2. Send email notification via EmailJS
      if (EMAILJS_CONFIG.publicKey && EMAILJS_CONFIG.publicKey !== 'PASTE_YOUR_PUBLIC_KEY') {
        emailjs.init(EMAILJS_CONFIG.publicKey);
        await emailjs.send(EMAILJS_CONFIG.serviceId, EMAILJS_CONFIG.templateId, {
          full_name:    `${data.firstName} ${data.lastName}`,
          client_email: data.email,
          phone:        data.phone,
          service:      data.service,
          vehicle:      data.vehicle,
          date:         data.pickupDate,
          time:         data.pickupTime,
          pickup:       data.pickup,
          dropoff:      data.dropoff,
          passengers:   data.passengers,
          quote:        data.quote,
          notes:        data.notes || 'None',
          to_email:     ADMIN_CONFIG.email,
        });
      }

      // 3. Show success
      document.getElementById('form-success').classList.remove('hidden');
      form.reset();
      refreshQuote();
      btn.textContent = orig;
      btn.disabled    = false;
      window.scrollTo({ top: form.closest('section').offsetTop - 80, behavior: 'smooth' });

    } catch (err) {
      console.error('Booking error:', err);
      btn.textContent = orig;
      btn.disabled    = false;
      alert('There was an error submitting your request. Please call us directly at ' + ADMIN_CONFIG.phone);
    }
  });
}

// init quote panel
refreshQuote();
