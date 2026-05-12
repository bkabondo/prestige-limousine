// Prestige Limousine — Pricing Engine

const PRICING = {
  services: {
    'Airport Transfer':        { base: 85,  perHour: 0,   minHours: 0, note: 'One-way, 0–30 mi included' },
    'Corporate Travel':        { base: 0,   perHour: 120, minHours: 2, note: '2-hour minimum' },
    'Wedding Transportation':  { base: 350, perHour: 65,  minHours: 2, note: 'Per vehicle, 2-hr min' },
    'Concert / Event':         { base: 180, perHour: 55,  minHours: 0, note: 'Up to 4 hours' },
    'Hourly Charter':          { base: 0,   perHour: 95,  minHours: 1, note: '1-hour minimum' },
    'Other':                   { base: 85,  perHour: 0,   minHours: 0, note: 'Custom quote' },
  },
  vehicles: {
    'Mercedes-Benz S-Class (Sedan)': 0,
    'BMW 7 Series (Sedan)':          0,
    'Cadillac Escalade ESV (SUV)':   45,
    'Lincoln Navigator L (SUV)':     45,
    'Mercedes Sprinter VIP (Van)':   95,
    'Lincoln Stretch Limousine':     145,
    'Help me choose':                0,
  },
  extras: {
    decorations: 75,        // wedding decoration package
    champagne:   45,        // champagne/beverage package
    redCarpet:   35,        // red carpet setup
  },
  taxRate: 0.08,            // 8% GA tax on transportation
  gratuityRate: 0.18,       // suggested 18% gratuity
};

function calculateQuote({ service, vehicle, hours, passengers, extras = [] }) {
  const svc = PRICING.services[service];
  if (!svc) return null;

  const hoursNum    = parseFloat(hours) || svc.minHours || 1;
  const effectiveHr = Math.max(hoursNum, svc.minHours || 0);

  let base        = svc.base;
  let hourlyTotal = svc.perHour > 0 ? effectiveHr * svc.perHour : 0;
  let vehicleAddon = PRICING.vehicles[vehicle] || 0;
  let extrasTotal  = extras.reduce((sum, e) => sum + (PRICING.extras[e] || 0), 0);

  // Extra vehicle for large weddings
  let extraVehicles = 0;
  if (service === 'Wedding Transportation') {
    const pax = parseInt(passengers) || 1;
    if (pax > 14) extraVehicles = Math.ceil((pax - 14) / 14);
    base = (1 + extraVehicles) * svc.base;
    hourlyTotal = (1 + extraVehicles) * svc.perHour * effectiveHr;
  }

  const subtotal   = base + hourlyTotal + vehicleAddon + extrasTotal;
  const tax        = subtotal * PRICING.taxRate;
  const gratuity   = subtotal * PRICING.gratuityRate;
  const total      = subtotal + tax;

  return {
    base:          base,
    hourlyTotal:   hourlyTotal,
    vehicleAddon:  vehicleAddon,
    extrasTotal:   extrasTotal,
    subtotal:      subtotal,
    tax:           tax,
    gratuity:      gratuity,           // suggestion only, not added to total
    total:         total,
    hoursUsed:     effectiveHr,
    extraVehicles: extraVehicles,
    note:          svc.note,
  };
}

function fmt(n) {
  return '$' + n.toFixed(2).replace(/\B(?=(\d{3})+(?!\d))/g, ',');
}
